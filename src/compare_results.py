
# Aircraft MDAO - Baseline vs Optimized Comparison

import pandas as pd

# Baseline aircraft values
baseline = {
    "CL": 0.6,
    "Lift (N)": 603726.54,
    "CD": 0.03680871,
    "Drag (N)": 37037.33
}

# Optimized aircraft values
optimized = {
    "CL": 0.58496683,
    "Lift (N)": 588600.00,
    "CD": 0.03597697,
    "Drag (N)": 36200.42
}

# Comparison table
comparison = pd.DataFrame({
    "Parameter": baseline.keys(),
    "Baseline": baseline.values(),
    "Optimized": optimized.values()
})

print("\nAIRCRAFT MDAO PERFORMANCE COMPARISON")
print("=" * 55)
print(comparison.to_string(index=False))

# Drag reduction
drag_reduction = baseline["Drag (N)"] - optimized["Drag (N)"]

percentage = (
    drag_reduction / baseline["Drag (N)"]
) * 100

print("\nDRAG REDUCTION")
print("=" * 55)
print(f"Drag Reduced: {drag_reduction:.2f} N")
print(f"Percentage Reduction: {percentage:.2f}%")

# Save comparison
comparison.to_csv("results/aircraft_comparison.csv", index=False)

print("\nComparison CSV saved successfully!")