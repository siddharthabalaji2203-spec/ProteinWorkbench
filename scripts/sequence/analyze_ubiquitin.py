from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
from pathlib import Path
from collections import Counter

pdb_file = Path("data/raw/1UBQ.pdb")

parser = PDBParser(QUIET=True)
structure = parser.get_structure("1UBQ", pdb_file)

chain = structure[0]["A"]

residues = [
    residue for residue in chain
    if residue.id[0] == " "
]

sequence = "".join(
    seq1(residue.resname)
    for residue in residues
)

print("=== UBIQUITIN SEQUENCE ANALYSIS ===")
print("Sequence:", sequence)
print("Length:", len(sequence))
print("Amino acid composition:")

for amino_acid, count in sorted(Counter(sequence).items()):
    print(f"{amino_acid}: {count}")

print("Unique amino acids:", len(set(sequence)))
