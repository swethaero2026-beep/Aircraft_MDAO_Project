# Aircraft MDAO - Performance Analysis

# Baseline values
baseline_lift = 603726.54
baseline_drag = 37037.33

# Optimized values
optimized_lift = 588600.00
optimized_drag = 36200.42

# Lift-to-Drag Ratio
baseline_ld = baseline_lift / baseline_drag
optimized_ld = optimized_lift / optimized_drag

# Display results
print("\nAIRCRAFT PERFORMANCE ANALYSIS")
print("=" * 45)

print(f"Baseline L/D Ratio  : {baseline_ld:.3f}")
print(f"Optimized L/D Ratio : {optimized_ld:.3f}")

improvement = (
    (optimized_ld - baseline_ld) / baseline_ld
) * 100

print(f"L/D Change          : {improvement:.2f}%")

print("\nPerformance analysis completed!")