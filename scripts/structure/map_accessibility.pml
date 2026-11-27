load data/raw/1UBQ.pdb, ubiquitin

hide everything
show cartoon, ubiquitin
color gray70, ubiquitin

# Highly exposed residues (RSA >= 0.50)
color red, ubiquitin and chain A and resi 6+8+9+10+16+18+20+24+32+33+35+39+46+47+49+51+53+54+58+60+62+63+64+73+74+75+76

# Highly buried residues (RSA <= 0.10)
color marine, ubiquitin and chain A and resi 3+5+13+15+17+23+26+27+30+41+43+50+56+61+67+69

# Mark terminal alpha carbons
show spheres, ubiquitin and resi 1+76 and name CA
color yellow, ubiquitin and resi 1 and name CA
color magenta, ubiquitin and resi 76 and name CA

bg_color white
orient ubiquitin
zoom ubiquitin, 5
