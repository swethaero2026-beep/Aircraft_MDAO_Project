
import numpy as np
import matplotlib.pyplot as plt
import os


class WingStructuralAnalysis:

    def __init__(self, total_lift):

        self.wing_span = 28.0
        self.total_lift = total_lift

        # Simplified rectangular spar
        # Tapered spar dimensions (assumed study values)
        self.root_width = 0.15
        self.root_height = 0.57

        self.tip_width = 0.08
        self.tip_height = 0.30

        # Aluminium alloy assumption
        self.youngs_modulus = 70e9
        self.yield_strength = 324e6

    def calculate(self):

        semi_span = self.wing_span / 2
        lift_per_wing = self.total_lift / 2
        
        # Elliptical lift distribution
        y = np.linspace(0, semi_span, 1001)

        # Tapered spar geometry
        spar_width = np.linspace(
            self.root_width, self.tip_width, len(y)
        )

        spar_height = np.linspace(
           self.root_height, self.tip_height, len(y)
        )
        distributed_load = (
            4 * lift_per_wing / (np.pi * semi_span)
            * np.sqrt(1 - (y / semi_span)**2)
        )

        total_distributed_load = np.trapezoid(
            distributed_load, y
        )

        print("Load verification:", total_distributed_load, "N")
        print("Lift per wing:", lift_per_wing, "N")

        # Plot lift distribution


        plt.figure(figsize=(9, 5))
        plt.plot(y, distributed_load)

        plt.xlabel("Distance from Wing Root (m)")
        plt.ylabel("Distributed Lift Load (N/m)")
        plt.title("Elliptical Wing Lift Distribution")

        plt.grid(True)
        plt.savefig("plots/wing_lift_distribution.png")
        plt.close()

        # Root bending moment
        bending_moment = np.trapezoid(
            distributed_load * y, y
        )

        # Tapered spar cross-section properties
        spar_area = spar_width * spar_height

        spar_volume = np.trapezoid(
            2 * spar_area, y
        )

        spar_mass = spar_volume * 2700

        second_moment = (
           spar_width * spar_height**3 / 12
        )

        section_modulus = (
             spar_width * spar_height**2 / 6
        )

        # Bending moment distribution
        section_moment = np.array([
            np.trapezoid(
                distributed_load[i:] * (y[i:] - y[i]),
                y[i:]
            )
            for i in range(len(y))
        ])
        # Spanwise bending stress check
        spanwise_stress = section_moment / section_modulus
        max_stress_index = np.argmax(spanwise_stress)
        bending_stress = float(spanwise_stress[max_stress_index])
        max_stress_location = float(y[max_stress_index])
        print("Maximum Spanwise Stress:", bending_stress / 1e6, "MPa")
        print("Maximum Stress Location:", max_stress_location, "m")
        # Spanwise Stress Distribution Plot
        plt.figure(figsize=(9, 5))
        plt.plot(y, spanwise_stress / 1e6)

        plt.xlabel("Distance from Wing Root (m)")
        plt.ylabel("Bending Stress (MPa)")
        plt.title("Spanwise Wing Bending Stress Distribution")

        plt.grid(True)
        plt.savefig("plots/wing_stress_distribution.png")
        plt.close()

        # Structural safety calculations
        factor_of_safety = self.yield_strength / bending_stress
        stress_margin = self.yield_strength - bending_stress
        print("Maximum Spanwise Stress:", bending_stress / 1e6, "MPa")
        print("Maximum Stress Location:", max_stress_location, "m")
        # Bending Moment Distribution Plot

        plt.figure(figsize=(9, 5))
        plt.plot(y, section_moment)

        plt.xlabel("Distance from Wing Root (m)")
        plt.ylabel("Bending Moment (N.m)")
        plt.title("Wing Bending Moment Distribution")

        plt.grid(True)
        plt.savefig("plots/wing_bending_moment.png")
        plt.close()

        print("\n===== BENDING MOMENT DISTRIBUTION =====")
        print("Root Bending Moment:", section_moment[0], "N.m")
        print("Tip Bending Moment:", section_moment[-1], "N.m")

        # Variable-stiffness beam approximation
        curvature = section_moment / (
            self.youngs_modulus * second_moment
        )

        tip_deflection = np.trapezoid(
            curvature * (semi_span - y), y
        )
        print("\n===== FINAL STRUCTURAL RESULTS =====")
        print("Tip Deflection:", tip_deflection, "m")
        print("Factor of Safety:", factor_of_safety)
        print("Stress Margin:", stress_margin / 1e6, "MPa")
        print("Bending Stress:", bending_stress / 1e6, "MPa")
        print("Spar Mass:", spar_mass, "kg")

        return {
            "tip_deflection_m": tip_deflection,
            "factor_of_safety": factor_of_safety,
            "stress_margin_MPa": stress_margin / 1e6,
            "bending_stress_MPa": bending_stress / 1e6,
            "spar_mass_kg": spar_mass
        }
if __name__ == "__main__":


    total_lift = 588600.0

    analysis = WingStructuralAnalysis(total_lift)

    results = analysis.calculate()
