import pandas as pd
from src.structural_analysis import WingStructuralAnalysis

# Preliminary illustrative load factors
LOAD_FACTORS = [1.0, 1.5, 2.0]

BASELINE_LIFT = 588600.0

results = []

print("\n===== LOAD FACTOR SENSITIVITY STUDY =====")

for factor in LOAD_FACTORS:

    applied_lift = BASELINE_LIFT * factor

    print(f"\n--- Load Factor: {factor} ---")

    analysis = WingStructuralAnalysis(applied_lift)
    output = analysis.calculate()

    results.append({
        "load_factor": factor,
        "total_lift_N": applied_lift,
        "bending_stress_MPa": output["bending_stress_MPa"],
        "factor_of_safety": output["factor_of_safety"],
        "tip_deflection_m": output["tip_deflection_m"],
        "spar_mass_kg": output["spar_mass_kg"]
    })

df = pd.DataFrame(results)

df.to_csv(
    "results/load_factor_study.csv",
    index=False
)

print("\n===== SENSITIVITY STUDY SUMMARY =====")
print(df.to_string(index=False))

print("\nResults saved to results/load_factor_study.csv")
import matplotlib.pyplot as plt

plt.figure(figsize=(9, 5))

plt.plot(
    df["load_factor"],
    df["bending_stress_MPa"],
    marker="o"
)

plt.axhline(
    y=324,
    linestyle="--",
    label="Assumed Yield Strength"
)

plt.xlabel("Load Factor")
plt.ylabel("Bending Stress (MPa)")
plt.title("Wing Structural Load Factor Sensitivity")

plt.grid(True)
plt.legend()

plt.savefig("plots/load_factor_stress.png")
plt.close()

print("Stress comparison graph saved.")
# Factor of Safety comparison plot
plt.figure(figsize=(9, 5))

plt.plot(
    df["load_factor"],
    df["factor_of_safety"],
    marker="o"
)

plt.axhline(
    y=1.0,
    linestyle="--",
    label="Yield Limit (FOS = 1)"
)

plt.xlabel("Load Factor")
plt.ylabel("Factor of Safety")
plt.title("Wing Structural Factor of Safety")

plt.grid(True)
plt.legend()

plt.savefig("plots/load_factor_fos.png")
plt.close()

print("Factor of Safety graph saved.")