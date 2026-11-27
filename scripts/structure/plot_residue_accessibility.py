import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

input_file = Path("results/structure/1UBQ_residue_features.csv")
output_file = Path("figures/1UBQ_relative_accessibility.png")

df = pd.read_csv(input_file)

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(
    df["residue_number"],
    df["relative_accessibility"],
    linewidth=1.5,
    marker="o",
    markersize=3
)

ax.axhline(0.10, linestyle="--", linewidth=1, label="Buried threshold (RSA ≤ 0.10)")
ax.axhline(0.50, linestyle="--", linewidth=1, label="Exposed threshold (RSA ≥ 0.50)")

ax.set(
    title="Ubiquitin (1UBQ): Residue-Level Relative Solvent Accessibility",
    xlabel="Residue Number",
    ylabel="Relative Solvent Accessibility"
)

ax.set_ylim(-0.05, 1.05)
ax.set_xlim(1, 76)

ax.set_xticks([10, 20, 30, 40, 50, 60, 70])
ax.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])

ax.grid(alpha=0.25)
ax.legend()
fig.tight_layout()

output_file.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(output_file, dpi=300)
plt.show()

print("Figure saved to:", output_file)
