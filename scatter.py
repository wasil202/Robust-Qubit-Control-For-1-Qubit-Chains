import pandas as pd
import matplotlib.pyplot as plt

# Load datasets
df1 = pd.read_csv("results_18_noise_samples.csv")
df2 = pd.read_csv("results_54_noise_samples.csv")

# Create trial index
df1["trial"] = range(1, len(df1) + 1)
df2["trial"] = range(1, len(df2) + 1)

plt.figure()

# Plot dataset 1 (18 samples)
plt.scatter(
    df1["trial"],
    df1["final_infidelity"],
    marker='D',
    s=30,
    alpha=0.8,
    label="18 noise samples"
)

# Plot dataset 2 (54 samples)
plt.scatter(
    df2["trial"],
    df2["final_infidelity"],
    marker='D',
    s=30,
    alpha=0.8,
    label="54 noise samples"
)

# Log scale + invert
plt.yscale("log")
plt.gca().invert_yaxis()


# Labels and title
plt.xlabel("Trial")
plt.ylabel("Final Infidelity (log scale)")
plt.title("Variability in Optimisation Outcomes (3-Qubit System)")

# Legend
plt.legend()

# Optional: grid for readability
plt.grid(True, which="both", linestyle="--", alpha=0.3)

plt.show()