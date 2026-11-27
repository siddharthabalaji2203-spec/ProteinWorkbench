from Bio.PDB import PDBParser, DSSP
from pathlib import Path

pdb_file = Path("data/raw/1UBQ.pdb")

parser = PDBParser(QUIET=True)
structure = parser.get_structure("1UBQ", pdb_file)

model = structure[0]
dssp = DSSP(model, str(pdb_file), dssp="mkdssp")

residue_data = []

for key in dssp.keys():
    residue = key[1]

    data = dssp[key]

    amino_acid = data[1]
    secondary_structure = data[2]
    relative_accessibility = data[3]

    residue_data.append({
        "position": residue[1],
        "amino_acid": amino_acid,
        "secondary_structure": secondary_structure,
        "rsa": relative_accessibility,
    })

exposed = [
    r for r in residue_data
    if r["rsa"] >= 0.50
]

buried = [
    r for r in residue_data
    if r["rsa"] <= 0.10
]

print("=== RESIDUE ACCESSIBILITY ANALYSIS ===")

print("\nHighly exposed residues (RSA >= 0.50):")

for residue in exposed:
    print(
        residue["position"],
        residue["amino_acid"],
        residue["secondary_structure"],
        f"RSA={residue['rsa']:.3f}"
    )

print("\nHighly buried residues (RSA <= 0.10):")

for residue in buried:
    print(
        residue["position"],
        residue["amino_acid"],
        residue["secondary_structure"],
        f"RSA={residue['rsa']:.3f}"
    )

print("\nSummary:")
print("Highly exposed:", len(exposed))
print("Highly buried:", len(buried))
