from aircraft_mdao import problem

optimized_lift = float(problem.get_val('lift')[0])

print("\n===== INTEGRATED AIRCRAFT ANALYSIS =====")
print("Aerodynamic Lift:", optimized_lift, "N")
