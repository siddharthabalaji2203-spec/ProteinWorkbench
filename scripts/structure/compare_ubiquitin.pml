reinitialize

load data/raw/1UBQ.pdb, ubq_1ubq
load data/raw/3ONS.pdb, ubq_3ons

remove solvent

# Superimpose 1UBQ onto 3ONS
align ubq_1ubq and chain A and name CA, ubq_3ons and chain A and name CA

# Display both structures
hide everything
show cartoon, ubq_1ubq or ubq_3ons

color cyan, ubq_1ubq
color orange, ubq_3ons

# Highlight the additional C-terminal segment in 1UBQ
color magenta, ubq_1ubq and chain A and resi 73-76
show sticks, ubq_1ubq and chain A and resi 73-76

bg_color white
orient ubq_3ons
zoom ubq_3ons, 5

# Save visualization
save results/structure/1UBQ_3ONS_superposition.pse
