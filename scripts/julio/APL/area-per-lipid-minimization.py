import MDAnalysis as mda
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')
# ---- PATHS ----
systems ="/scratch/local/julio/tutorial-martini/cardiolipin-variants-data/systems"

# ---- LOAD THE MINIMIZATION FILE ----
u = mda.Universe(f"{systems}/TCL1_2minimized.gro")

print(f"System loaded: {u}")
print(f"Number of frames: {len(u.trajectory)}")

# ---- NUMBER OF LIPIDS PER LEAFLET ----
lipids_per_leaflet = 2704  

# ---- CALCULATE AREA PER LIPID ----
# Get box dimensions from the structure
box = u.dimensions  # returns [x, y, z, alpha, beta, gamma]
x = box[0]          # box length in X (Angstroms)
y = box[1]          # box length in Y (Angstroms)

# Convert from Angstroms to nm (MDAnalysis uses Angstroms, GROMACS uses nm)
x_nm = x / 10
y_nm = y / 10

 # Area per lipid = (box_X × box_Y) / number of lipids per leaflet
area_per_lipid = (x_nm * y_nm) / lipids_per_leaflet

print(f"\n--- RESULTS ---")
print(f"Box X: {x_nm:.3f} nm")
print(f"Box Y: {y_nm:.3f} nm")
print(f"Box area (X×Y): {x_nm * y_nm:.3f} nm²")
print(f"Lipids per leaflet: {lipids_per_leaflet}")
print(f"Area per lipid: {area_per_lipid:.4f} nm²")