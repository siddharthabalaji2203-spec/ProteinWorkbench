from Bio.SeqUtils.ProtParam import ProteinAnalysis

sequence = (
    "MQIFVKTLTGKTITLEVEPSDTIENVKAKIQDKEGIPPDQQRLIFAGKQLEDGRTLSDYNIQKESTLHLVLRLRGG"
)

protein = ProteinAnalysis(sequence)

print("=== UBIQUITIN PHYSICOCHEMICAL PROFILE ===")

print(f"Length: {len(sequence)}")
print(f"Molecular weight: {protein.molecular_weight():.2f} Da")
print(f"Theoretical pI: {protein.isoelectric_point():.2f}")
print(f"Instability index: {protein.instability_index():.2f}")
print(f"GRAVY: {protein.gravy():.4f}")
print(f"Aromaticity: {protein.aromaticity():.4f}")

print(
    "Extinction coefficient:",
    protein.molar_extinction_coefficient()
)
