from src.aircraft_mdao import problem
from src.structural_analysis import WingStructuralAnalysis

# Aerodynamic results
optimized_lift = float(problem.get_val('lift')[0])
optimized_drag = float(problem.get_val('drag')[0])
optimized_cl = float(problem.get_val('cl')[0])

# Structural analysis
structure = WingStructuralAnalysis(optimized_lift)
results = structure.calculate()

print("\n===== INTEGRATED AIRCRAFT ANALYSIS =====")

print("\n--- AERODYNAMIC RESULTS ---")
print("Optimized Lift:", optimized_lift, "N")
print("Optimized Drag:", optimized_drag, "N")
print("Optimized CL:", optimized_cl)

print("\n--- STRUCTURAL RESULTS ---")

for parameter, value in results.items():
    print(parameter, ":", value)