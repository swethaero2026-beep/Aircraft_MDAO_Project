import openmdao.api as om
import numpy as np
from structural_analysis import WingStructuralAnalysis

class AircraftAerodynamics(om.ExplicitComponent):

    def setup(self):
        self.add_input('velocity', val=230.0, units='m/s')
        self.add_input('density', val=0.4135, units='kg/m**3')
        self.add_input('wing_area', val=92.0, units='m**2')
        self.add_input('wing_span', val=28.0, units='m')
        self.add_input('cl', val=0.6)
        self.add_input('cd0', val=0.02)
        self.add_input('oswald_efficiency', val=0.8)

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
        cd = cd0 + cl**2 / (np.pi * e * aspect_ratio)

        outputs['lift'] = q * area * cl
        outputs['drag'] = q * area * cd
        outputs['ld_ratio'] = outputs['lift'] / outputs['drag']
        outputs['cd'] = cd


problem = om.Problem()

problem.model.add_subsystem(
    'aerodynamics',
    AircraftAerodynamics(),
    promotes=['*']
)

problem.model.add_subsystem(
    'weight',
    om.ExecComp(
        'aircraft_weight = mass * 9.81',
        mass={'units': 'kg'},
        aircraft_weight={'units': 'N'}
    ),
    promotes=['mass', 'aircraft_weight']
)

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
problem.model.add_objective('drag', ref=37000.0)
problem.model.set_input_defaults(
    'mass', val=60000.0, units='kg'
)

problem.model.add_design_var('cl', lower=0.5, upper=1.2)
problem.model.add_constraint('lift_margin', lower=0.0, ref=588600.0)
problem.driver = om.ScipyOptimizeDriver()
problem.driver.options['optimizer'] = 'SLSQP'
problem.driver.options['maxiter'] = 100
problem.driver.options['tol'] = 1e-6
problem.driver.options['disp'] = True
problem.setup()

problem.set_val('cl', 0.6)

problem.run_model()
# Store baseline aircraft results
baseline_cl = float(problem.get_val('cl')[0])
baseline_lift = float(problem.get_val('lift')[0])
baseline_drag = float(problem.get_val('drag')[0])
baseline_cd = float(problem.get_val('cd')[0])

print("\n--- DERIVATIVE CHECK ---")
problem.check_totals(of=['drag', 'lift'], wrt=['cl'])
print("Design variable:", problem.get_val('cl'))
print("\n--- OPTIMIZER DEBUG ---")
print("Design variables:", problem.model.get_design_vars())
print("Constraints:", problem.model.get_constraints())
print("Objectives:", problem.model.get_objectives())

problem.run_driver()

print("\n====================================")
print(" AIRCRAFT MDAO OPTIMIZATION RESULTS")
print("====================================")

print("Optimized CL:", problem.get_val('cl')[0])
print("Lift:", problem.get_val('lift')[0], "N")
print("Weight:", problem.get_val('aircraft_weight')[0], "N")
print("Drag Coefficient:", problem.get_val('cd')[0])
print("Drag:", problem.get_val('drag')[0], "N")
optimized_lift = float(problem.get_val('lift')[0])
structural_analysis = WingStructuralAnalysis(total_lift=optimized_lift)
structural_results = structural_analysis.calculate()
print("\nOptimization completed.")
import pandas as pd
import os

# Store optimized results
optimized_data = {
        "Parameter": ["CL", "Lift (N)", "Drag (N)", "CD", "L/D Ratio"],
        "Baseline": [
        baseline_cl,
        baseline_lift,
        baseline_drag,
        baseline_cd,
        baseline_lift / baseline_drag   
    ],
    "Optimized": [
        float(problem.get_val('cl')[0]),
        float(problem.get_val('lift')[0]),
        float(problem.get_val('drag')[0]),
        float(problem.get_val('cd')[0]),
        float(problem.get_val('ld_ratio')[0])
    ]
}

df = pd.DataFrame(optimized_data)

os.makedirs("results", exist_ok=True)
df.to_csv("results/aircraft_mdao_results.csv", index=False)

print("\nResults saved to results/aircraft_mdao_results.csv")
pd.DataFrame([structural_results]).to_csv(
    "results/structural_analysis_results.csv", index=False
)
print("Structural results saved to results/structural_analysis_results.csv")
print("\nStructural analysis completed.")
