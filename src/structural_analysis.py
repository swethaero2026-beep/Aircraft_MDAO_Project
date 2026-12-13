import numpy as np
class WingStructuralAnalysis:

    def __init__(self, total_lift):
        self.wing_span = 28.0
        self.total_lift = total_lift

        # Simplified rectangular spar
        self.width = 0.15
        self.height = 0.57

        # Aluminium alloy assumption
        self.youngs_modulus = 70e9
        self.yield_strength = 324e6
    
        
    def calculate(self):
        semi_span = self.wing_span / 2
        lift_per_wing = self.total_lift / 2

        y = np.linspace(0, semi_span, 1001)
        distributed_load = (
            4 * lift_per_wing / (np.pi * semi_span)
            * np.sqrt(1 - (y / semi_span)**2)
        )
        total_distributed_load = np.trapezoid(distributed_load, y)

        print("Load verification:", total_distributed_load, "N")
        print("Lift per wing:", lift_per_wing, "N")

        bending_moment = np.trapezoid(distributed_load * y, y)
        spar_area = self.width * self.height
        spar_volume = spar_area * self.wing_span
        spar_mass = spar_volume * 2700

        second_moment = self.width * self.height**3 / 12
        section_modulus = self.width * self.height**2 / 6
        bending_stress = bending_moment / section_modulus

        print("\n===== SECTION PROPERTY CHECK =====")
        print("Second Moment of Area:", second_moment, "m^4")
        print("Section Modulus:", section_modulus, "m^3")

        factor_of_safety = self.yield_strength / bending_stress
        stress_margin = self.yield_strength - bending_stress

        section_moment = np.array([
            np.trapezoid(
                distributed_load[i:] * (y[i:] - y[i]),
                y[i:]
            )
            for i in range(len(y))
        ])

        tip_deflection = np.trapezoid(
            section_moment * (semi_span - y),
            y
        ) / (self.youngs_modulus * second_moment)

        print("\n===== WING STRUCTURAL ANALYSIS =====")
        print("Lift per wing:", lift_per_wing, "N")
        print("Distributed load:", distributed_load, "N/m")
        print("Root bending moment:", bending_moment, "N.m")
        print("Bending stress:", bending_stress / 1e6, "MPa")
        print("Spar Cross-sectional Area:", spar_area, "m^2")
        print("Spar Volume:", spar_volume, "m^3")
        print("Estimated Spar Mass:", spar_mass, "kg")
        print("Yield Strength:", self.yield_strength / 1e6, "MPa")
        print("Factor of Safety:", factor_of_safety)
        print("Stress Margin:", stress_margin / 1e6, "MPa")
        print("Tip deflection:", tip_deflection, "m")

        return {
            "total_lift_N": self.total_lift,
            "lift_per_wing_N": lift_per_wing,
            "root_bending_moment_Nm": bending_moment,
            "bending_stress_MPa": bending_stress / 1e6,
            "spar_area_m2": spar_area,
            "spar_volume_m3": spar_volume,
            "spar_mass_kg": spar_mass,
            "yield_strength_MPa": self.yield_strength / 1e6,
            "factor_of_safety": factor_of_safety,
            "stress_margin_MPa": stress_margin / 1e6,
            "tip_deflection_m": tip_deflection,
        }
if __name__ == "__main__":
    print("Run aircraft_mdao.py to obtain aerodynamic lift.")

