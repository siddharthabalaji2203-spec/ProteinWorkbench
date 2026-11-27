import csv
from pathlib import Path

from Bio.PDB import PDBParser, DSSP

# Input and output paths
pdb_file = Path("data/raw/1UBQ.pdb")
output_file = Path("results/structure/1UBQ_residue_features.csv")

# Parse structure
parser = PDBParser(QUIET=True)
structure = parser.get_structure("1UBQ", pdb_file)
model = structure[0]

# Run DSSP
dssp = DSSP(model, str(pdb_file), dssp="mkdssp")

# Define output columns
fields = [
    "chain",
    "residue_number",
    "insertion_code",
    "amino_acid",
    "secondary_structure",
    "relative_accessibility",
    "phi",
    "psi",
]

rows = []

for key in dssp.keys():
    chain_id, residue_id = key
    data = dssp[key]

    rows.append({
        "chain": chain_id,
        "residue_number": residue_id[1],
        "insertion_code": residue_id[2].strip(),
        "amino_acid": data[1],
        "secondary_structure": data[2],
        "relative_accessibility": data[3],
        "phi": data[4],
        "psi": data[5],
    })

# Export CSV
output_file.parent.mkdir(parents=True, exist_ok=True)

with output_file.open("w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("=== RESIDUE FEATURE EXPORT ===")
print("Rows exported:", len(rows))
print("Columns:", len(fields))
print("Output:", output_file)
