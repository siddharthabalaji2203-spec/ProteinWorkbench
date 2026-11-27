import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

input_file = Path("results/structure/1UBQ_residue_features.csv")
output_file = Path("figures/1UBQ_secondary_structure.png")

df = pd.read_csv(input_file)

# DSSP secondary-structure assignments
labels = {
    "H": "Alpha helix",
    "E": "Extended beta strand",
    "G": "3₁₀ helix",
    "B": "Beta bridge",
    "T": "Turn",
    "S": "Bend",
    "P": "Polyproline II helix",
    "-": "Unassigned / loop",
}

counts = df["secondary_structure"].value_counts()

# Preserve a consistent order
order = ["H", "E", "G", "B", "T", "S", "P", "-"]
counts = counts.reindex(order, fill_value=0)

plot_labels = [labels[code] for code in order]

fig, ax = plt.subplots(figsize=(10, 5))

bars = ax.bar(plot_labels, counts.values)

ax.set_title("Ubiquitin (1UBQ): Secondary-Structure Composition")
ax.set_xlabel("Secondary-Structure Assignment")
ax.set_ylabel("Number of Residues")

ax.bar_label(bars, padding=3)
ax.set_ylim(0, max(counts.values) + 5)
ax.tick_params(axis="x", rotation=30)
ax.grid(axis="y", alpha=0.25)

fig.tight_layout()

output_file.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(output_file, dpi=300)
plt.show()

print("\nSecondary-structure counts:")
for code in order:
    print(f"{labels[code]} ({code}): {counts[code]}")

print("\nTotal residues:", counts.sum())
print("Figure saved to:", output_file)
