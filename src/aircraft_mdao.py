import openmdao.api as om
import numpy as np
import pandas as pd

from pathlib import Path
from src.structural_analysis import WingStructuralAnalysis

from src.aircraft_inputs import (
    AIRCRAFT_NAME,
    AIRCRAFT_MASS,
    GRAVITY,
    CRUISE_VELOCITY,
    AIR_DENSITY,
    WING_AREA,
    WING_SPAN,
    LIFT_COEFFICIENT,
    ZERO_LIFT_DRAG_COEFFICIENT,
    OSWALD_EFFICIENCY
)


# ==========================================
# PROJECT DIRECTORIES
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_DIR / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# AERODYNAMIC ANALYSIS COMPONENT
# ==========================================

class AircraftAerodynamics(om.ExplicitComponent):

    def setup(self):

        self.add_input(
            'velocity', val=CRUISE_VELOCITY, units='m/s'
        )

        self.add_input(
            'density', val=AIR_DENSITY, units='kg/m**3'
        )

        self.add_input(
            'wing_area', val=WING_AREA, units='m**2'
        )

        self.add_input(
            'wing_span', val=WING_SPAN, units='m'
        )

        self.add_input('cl', val=LIFT_COEFFICIENT)

        self.add_input(
            'cd0', val=ZERO_LIFT_DRAG_COEFFICIENT
        )

        self.add_input(
            'oswald_efficiency', val=OSWALD_EFFICIENCY
        )

        self.add_output('lift', val=0.0, units='N')
        self.add_output('drag', val=0.0, units='N')
        self.add_output('cd', val=0.0)
        self.add_output('ld_ratio', val=0.0)

        self.declare_partials('*', '*', method='fd')

    def compute(self, inputs, outputs):

        velocity = inputs['velocity']
        density = inputs['density']
        area = inputs['wing_area']
        span = inputs['wing_span']
        cl = inputs['cl']
        cd0 = inputs['cd0']
        e = inputs['oswald_efficiency']

        q = 0.5 * density * velocity**2

        aspect_ratio = span**2 / area

        cd = cd0 + cl**2 / (
            np.pi * e * aspect_ratio
        )

        outputs['lift'] = q * area * cl
        outputs['drag'] = q * area * cd
        outputs['cd'] = cd
        outputs['ld_ratio'] = outputs['lift'] / outputs['drag']


# ==========================================
# MDAO PROBLEM SETUP
# ==========================================

problem = om.Problem()

problem.model.add_subsystem(
    'aerodynamics',
    AircraftAerodynamics(),
    promotes=['*']
)

# Weight calculation

problem.model.add_subsystem(
    'weight',
    om.ExecComp(
        'aircraft_weight = mass * gravity',
        mass={'units': 'kg'},
        gravity={'units': 'm/s**2'},
        aircraft_weight={'units': 'N'}
    ),
    promotes=['mass', 'gravity', 'aircraft_weight']
)

# Lift balance calculation

problem.model.add_subsystem(
    'lift_balance',
    om.ExecComp(
        'lift_margin = lift - aircraft_weight',
        lift={'units': 'N'},
        aircraft_weight={'units': 'N'},
        lift_margin={'units': 'N'}
    ),
    promotes=['*']
)


# ==========================================
# OPTIMIZATION SETTINGS
# ==========================================

problem.model.add_objective('drag', ref=37000.0)

problem.model.add_design_var(
    'cl', lower=0.5, upper=1.2
)

problem.model.add_constraint(
    'lift_margin',
    lower=0.0,
    ref=AIRCRAFT_MASS * GRAVITY
)

# Aircraft mass remains a conceptual assumption.
# Its actual mass basis is NOT VERIFIED.

problem.model.set_input_defaults(
    'mass', val=AIRCRAFT_MASS, units='kg'
)

problem.model.set_input_defaults(
    'gravity', val=GRAVITY, units='m/s**2'
)


# Optimization driver

problem.driver = om.ScipyOptimizeDriver()

problem.driver.options['optimizer'] = 'SLSQP'
problem.driver.options['maxiter'] = 100
problem.driver.options['tol'] = 1e-6
problem.driver.options['disp'] = True

problem.setup()

problem.set_val('cl', LIFT_COEFFICIENT)


# ==========================================
# BASELINE ANALYSIS
# ==========================================

print("\n====================================")
print(" AIRCRAFT:", AIRCRAFT_NAME)
print(" BASELINE ANALYSIS")
print("====================================")

problem.run_model()

baseline_cl = float(problem.get_val('cl')[0])
baseline_lift = float(problem.get_val('lift')[0])
baseline_drag = float(problem.get_val('drag')[0])
baseline_cd = float(problem.get_val('cd')[0])
baseline_ld = float(problem.get_val('ld_ratio')[0])

print("Baseline CL:", baseline_cl)
print("Baseline Lift:", baseline_lift, "N")
print("Baseline Drag:", baseline_drag, "N")
print("Baseline CD:", baseline_cd)
print("Baseline L/D:", baseline_ld)


# ==========================================
# DERIVATIVE CHECK
# ==========================================

print("\n--- DERIVATIVE CHECK ---")

problem.check_totals(
    of=['drag', 'lift'],
    wrt=['cl']
)


# ==========================================
# OPTIMIZATION
# ==========================================

print("\n====================================")
print(" STARTING AIRCRAFT OPTIMIZATION")
print("====================================")

problem.run_driver()

optimized_cl = float(problem.get_val('cl')[0])
optimized_lift = float(problem.get_val('lift')[0])
optimized_drag = float(problem.get_val('drag')[0])
optimized_cd = float(problem.get_val('cd')[0])
optimized_ld = float(problem.get_val('ld_ratio')[0])

aircraft_weight = float(
    problem.get_val('aircraft_weight')[0]
)

print("\n====================================")
print(" OPTIMIZATION RESULTS")
print("====================================")

print("Optimized CL:", optimized_cl)
print("Optimized Lift:", optimized_lift, "N")
print("Aircraft Weight:", aircraft_weight, "N")
print("Optimized CD:", optimized_cd)
print("Optimized Drag:", optimized_drag, "N")
print("Optimized L/D:", optimized_ld)


# ==========================================
# STRUCTURAL POST-ANALYSIS
# ==========================================

print("\n====================================")
print(" WING STRUCTURAL ANALYSIS")
print("====================================")

structural_analysis = WingStructuralAnalysis(
    total_lift=optimized_lift
)

structural_results = structural_analysis.calculate()


# ==========================================
# SAVE RESULTS
# ==========================================

optimized_data = {
    "Parameter": [
        "CL",
        "Lift (N)",
        "Drag (N)",
        "CD",
        "L/D Ratio"
    ],

    "Baseline": [
        baseline_cl,
        baseline_lift,
        baseline_drag,
        baseline_cd,
        baseline_ld
    ],

    "Optimized": [
        optimized_cl,
        optimized_lift,
        optimized_drag,
        optimized_cd,
        optimized_ld
    ]
}

df = pd.DataFrame(optimized_data)

df.to_csv(
    RESULTS_DIR / "aircraft_mdao_results.csv",
    index=False
)

pd.DataFrame([structural_results]).to_csv(
    RESULTS_DIR / "structural_analysis_results.csv",
    index=False
)


# ==========================================
# COMPLETION MESSAGE
# ==========================================

print("\nResults saved successfully:")

print(
    RESULTS_DIR / "aircraft_mdao_results.csv"
)

print(
    RESULTS_DIR / "structural_analysis_results.csv"
)

print("\nAircraft MDAO analysis completed.")
