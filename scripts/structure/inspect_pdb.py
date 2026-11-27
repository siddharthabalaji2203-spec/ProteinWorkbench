from Bio.PDB import PDBParser
from pathlib import Path

pdb_file = Path("data/raw/1UBQ.pdb")

parser = PDBParser(QUIET=True)
structure = parser.get_structure("1UBQ", pdb_file)

print("=== STRUCTURE REPORT ===")

for model in structure:
    print("Model ID:", model.id)

    for chain in model:
        residues = [
            residue for residue in chain
            if residue.id[0] == " "
        ]

        atoms = list(chain.get_atoms())

        print("Chain:", chain.id)
        print("Residues:", len(residues))
        print("Atoms:", len(atoms))
        print("First residue:", residues[0].resname, residues[0].id[1])
        print("Last residue:", residues[-1].resname, residues[-1].id[1])
