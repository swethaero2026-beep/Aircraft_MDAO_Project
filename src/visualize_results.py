import matplotlib.pyplot as plt

# Aircraft performance data
parameters = ["Lift (N)", "Drag (N)", "L/D Ratio"]

baseline = [603726.54, 37037.33, 16.300]
optimized = [588600.00, 36200.42, 16.259]

# Create 3 comparison graphs
fig, axes = plt.subplots(1, 3, figsize=(14, 5))

for i in range(3):
    axes[i].bar(
        ["Baseline", "Optimized"],
        [baseline[i], optimized[i]]
    )
    axes[i].set_title(parameters[i])
    axes[i].set_ylabel("Value")
    axes[i].grid(axis="y", alpha=0.3)

plt.suptitle("Aircraft MDAO Performance Comparison")
plt.tight_layout()

# Save graph
plt.savefig("plots/performance_comparison.png", dpi=300)

plt.show()

print("Performance graphs generated successfully!")