
import numpy as np
import matplotlib.pyplot as plt
import os


class WingStructuralAnalysis:

    def __init__(self, total_lift):

        self.wing_span = 28.0
        self.total_lift = total_lift

        # Two identical rectangular spars (simplified model)
        self.number_of_spars = 2

        # Root dimensions (m)
        self.root_width = 0.15
        self.root_height = 0.57

        # Tip dimensions (m)
        self.tip_width = 0.08
        self.tip_height = 0.30

        # Aluminium alloy assumed properties
        self.youngs_modulus = 70e9
        self.yield_strength = 324e6
        self.material_density = 2700

    def calculate(self):

        os.makedirs("plots", exist_ok=True)

        semi_span = self.wing_span / 2
        lift_per_wing = self.total_lift / 2

        # Spanwise stations
        y = np.linspace(0, semi_span, 1001)

        # Elliptical lift distribution
        distributed_load = (
            4 * lift_per_wing / (np.pi * semi_span)
            * np.sqrt(1 - (y / semi_span)**2)
        )

        total_distributed_load = np.trapezoid(
            distributed_load, y
        )

        print("\n===== LOAD VERIFICATION =====")
        print("Total Lift:", self.total_lift, "N")
        print("Lift per Wing:", lift_per_wing, "N")
        print("Integrated Load:", total_distributed_load, "N")

        # Tapered spar geometry
        spar_width = np.linspace(
            self.root_width, self.tip_width, len(y)
        )

        spar_height = np.linspace(
            self.root_height, self.tip_height, len(y)
        )

        # Lift distribution plot
        plt.figure(figsize=(9, 5))
        plt.plot(y, distributed_load)
        plt.xlabel("Distance from Wing Root (m)")
        plt.ylabel("Distributed Lift Load (N/m)")
        plt.title("Elliptical Wing Lift Distribution")
        plt.grid(True)
        plt.tight_layout()
        plt.savefig("plots/wing_lift_distribution.png")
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

        # Simplified equal load sharing between two identical spars
        moment_per_spar = (
            section_moment / self.number_of_spars
        )

        # Bending stress in each spar
        spanwise_stress = (
            moment_per_spar / section_modulus
        )

        max_stress_index = int(np.argmax(spanwise_stress))

        bending_stress = float(
            spanwise_stress[max_stress_index]
        )

        max_stress_location = float(y[max_stress_index])

        # Stress distribution plot
        plt.figure(figsize=(9, 5))
        plt.plot(y, spanwise_stress / 1e6)
        plt.xlabel("Distance from Wing Root (m)")
        plt.ylabel("Bending Stress (MPa)")
        plt.title("Spanwise Wing Bending Stress Distribution")
        plt.grid(True)
        plt.tight_layout()
        plt.savefig("plots/wing_stress_distribution.png")
        plt.close()

        # Bending moment plot
        plt.figure(figsize=(9, 5))
        plt.plot(y, section_moment)
        plt.xlabel("Distance from Wing Root (m)")
        plt.ylabel("Bending Moment (N.m)")
        plt.title("Wing Bending Moment Distribution")
        plt.grid(True)
        plt.tight_layout()
        plt.savefig("plots/wing_bending_moment.png")
        plt.close()

        # Structural safety calculations
        factor_of_safety = (
            self.yield_strength / bending_stress
        )

        stress_margin = (
            self.yield_strength - bending_stress
        )

        # Total bending stiffness of two identical spars
        total_second_moment = (
            self.number_of_spars * second_moment
        )

        flexural_rigidity = (
            self.youngs_modulus * total_second_moment
        )

        curvature = (
            section_moment / flexural_rigidity
        )

        # Cantilever beam tip deflection
        tip_deflection = np.trapezoid(
            curvature * (semi_span - y), y
        )

        # Total mass of both spars
        total_spar_volume = np.trapezoid(
            self.number_of_spars * spar_area, y
        )

        spar_mass = (
            total_spar_volume * self.material_density
        )

        # Final results
        results = {
            "total_lift_N": float(self.total_lift),
            "lift_per_wing_N": float(lift_per_wing),
            "integrated_load_N": float(total_distributed_load),
            "root_bending_moment_Nm": root_bending_moment,
            "bending_stress_MPa": bending_stress / 1e6,
            "max_stress_location_m": max_stress_location,
            "factor_of_safety": float(factor_of_safety),
            "stress_margin_MPa": stress_margin / 1e6,
            "tip_deflection_m": float(tip_deflection),
            "spar_mass_kg": float(spar_mass)
        }

        print("\n===== FINAL STRUCTURAL RESULTS =====")
        for name, value in results.items():
            print(f"{name}: {value}")

        return results


if __name__ == "__main__":

    total_lift = 588600.0

    analysis = WingStructuralAnalysis(total_lift)

    results = analysis.calculate()

