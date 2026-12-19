import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from src.aircraft_inputs import WING_SPAN

class WingStructuralAnalysis:

    def __init__(self, total_lift):

        if total_lift <= 0:
            raise ValueError("Total lift must be positive.")

        self.wing_span = WING_SPAN
        self.total_lift = float(total_lift)

        # Simplified structural assumptions
        self.number_of_spars = 2
        self.number_of_wings = 2

        # Root dimensions (m)
        self.root_width = 0.15
        self.root_height = 0.57

        # Tip dimensions (m)
        self.tip_width = 0.08
        self.tip_height = 0.30

        # Assumed aluminium alloy properties
        self.youngs_modulus = 70e9
        self.yield_strength = 324e6
        self.material_density = 2700

        # Project directories
        self.project_dir = Path(__file__).resolve().parent.parent
        self.plot_dir = self.project_dir / "plots"
        self.plot_dir.mkdir(parents=True, exist_ok=True)

    def calculate(self):

        semi_span = self.wing_span / 2

        # Total lift shared by two wings
        lift_per_wing = self.total_lift / self.number_of_wings

        # Spanwise stations
        y = np.linspace(0, semi_span, 1001)

        # Elliptical lift distribution
        distributed_load = (
            4 * lift_per_wing / (np.pi * semi_span)
            * np.sqrt(1 - (y / semi_span) ** 2)
        )

        # Verify integrated lift
        integrated_load = np.trapezoid(
            distributed_load, y
        )

        load_error = (
            (integrated_load - lift_per_wing)
            / lift_per_wing
        ) * 100

        print("\n===== LOAD VERIFICATION =====")
        print(f"Total Aircraft Lift: {self.total_lift:.3f} N")
        print(f"Lift per Wing: {lift_per_wing:.3f} N")
        print(f"Integrated Load: {integrated_load:.3f} N")
        print(f"Load Integration Error: {load_error:.6f} %")

        # Tapered spar geometry
        spar_width = np.linspace(
            self.root_width,
            self.tip_width,
            len(y)
        )

        spar_height = np.linspace(
            self.root_height,
            self.tip_height,
            len(y)
        )

        # Lift distribution plot
        plt.figure(figsize=(9, 5))
        plt.plot(y, distributed_load)
        plt.xlabel("Distance from Wing Root (m)")
        plt.ylabel("Distributed Lift Load (N/m)")
        plt.title("Elliptical Wing Lift Distribution")
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(self.plot_dir / "wing_lift_distribution.png")
        plt.close()

        # Spanwise bending moment
        section_moment = np.array([
            np.trapezoid(
                distributed_load[i:] * (y[i:] - y[i]),
                y[i:]
            )
            for i in range(len(y))
        ])

        root_bending_moment = float(section_moment[0])

        # Individual spar cross-section properties
        spar_area = spar_width * spar_height

        second_moment = (
            spar_width * spar_height**3 / 12
        )

        section_modulus = (
            spar_width * spar_height**2 / 6
        )

        # Assumption: bending moment shared equally
        # between two identical spars
        moment_per_spar = (
            section_moment / self.number_of_spars
        )

        # Bending stress
        spanwise_stress = (
            moment_per_spar / section_modulus
        )

        max_stress_index = int(
            np.argmax(spanwise_stress)
        )

        bending_stress = float(
            spanwise_stress[max_stress_index]
        )

        max_stress_location = float(
            y[max_stress_index]
        )

        # Stress distribution plot
        plt.figure(figsize=(9, 5))
        plt.plot(y, spanwise_stress / 1e6)
        plt.xlabel("Distance from Wing Root (m)")
        plt.ylabel("Bending Stress (MPa)")
        plt.title("Spanwise Wing Bending Stress")
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(self.plot_dir / "wing_stress_distribution.png")
        plt.close()

        # Bending moment plot
        plt.figure(figsize=(9, 5))
        plt.plot(y, section_moment)
        plt.xlabel("Distance from Wing Root (m)")
        plt.ylabel("Bending Moment (N.m)")
        plt.title("Wing Bending Moment Distribution")
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(self.plot_dir / "wing_bending_moment.png")
        plt.close()

        # Bending yield calculations
        factor_of_safety = (
            self.yield_strength / bending_stress
        )

        stress_margin = (
            self.yield_strength - bending_stress
        )

        # Total bending stiffness of two spars
        total_second_moment = (
            self.number_of_spars * second_moment
        )

        flexural_rigidity = (
            self.youngs_modulus * total_second_moment
        )

        curvature = (
            section_moment / flexural_rigidity
        )


        # Euler-Bernoulli cantilever beam approximation
        # Root slope = 0
        # Root deflection = 0

        slope = np.zeros_like(y)
        deflection = np.zeros_like(y)

        for i in range(1, len(y)):
            dy = y[i] - y[i - 1]

            slope[i] = (
                slope[i - 1]
                + 0.5 * (curvature[i - 1] + curvature[i]) * dy
            )

            deflection[i] = (
                deflection[i - 1]
                + 0.5 * (slope[i - 1] + slope[i]) * dy
            )

        tip_deflection = float(deflection[-1])


        # Spar volume for BOTH spars on ONE wing
        spar_volume_per_wing = np.trapezoid(
            self.number_of_spars * spar_area, y
        )

        spar_mass_per_wing = (
            spar_volume_per_wing * self.material_density
        )

        # Spar mass for BOTH wings
        total_aircraft_spar_mass = (
            spar_mass_per_wing * self.number_of_wings
        )

        # Final results
        results = {
            "total_lift_N": float(self.total_lift),
            "lift_per_wing_N": float(lift_per_wing),
            "integrated_load_N": float(integrated_load),
            "load_error_percent": float(load_error),
            "root_bending_moment_Nm": root_bending_moment,
            "bending_stress_MPa": bending_stress / 1e6,
            "max_stress_location_m": max_stress_location,
            "factor_of_safety": float(factor_of_safety),
            "stress_margin_MPa": stress_margin / 1e6,
            "tip_deflection_m": float(tip_deflection),

            # Both spars on one wing
            "spar_mass_kg": float(spar_mass_per_wing),

            # Both spars on both wings
            "total_aircraft_spar_mass_kg": float(
                total_aircraft_spar_mass
            )
        }

        print("\n===== FINAL STRUCTURAL RESULTS =====")

        for name, value in results.items():
            print(f"{name}: {value}")

        print("\n===== MASS ACCOUNTING =====")
        print(
            "Spar mass per wing:",
            spar_mass_per_wing, "kg"
        )
        print(
            "Total spar mass for both wings:",
            total_aircraft_spar_mass, "kg"
        )

        return results


if __name__ == "__main__":

    total_lift = 588600.0

    analysis = WingStructuralAnalysis(total_lift)

    results = analysis.calculate()
