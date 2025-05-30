import MDAnalysis as mda
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import griddata

#for each frame I will have to calculate the bilayer thickness
#I will need to load in the .xtc and .gro file 

#I will need to iterate over each frame
#then at the end calculate the average thickneess per frame


# Load the universe
xtc_file = input("Please input your .xtc file: ")
gro_file = input("Please input your .gro file: ")
u = mda.Universe(xtc_file, gro_file)

# Using the phosphate beads to calculate the bilayer thickness
headgroups = u.select_atoms('name PO4')  

# Check if the selection is empty
for atom in u.atoms[:10]:
    print(atom.name)

# Ensure the box dimensions are valid
if not np.all(u.dimensions[:3] > 0):
    raise ValueError("Box dimensions are invalid or missing in the input file.")

# Estimate midplane to separate leaflets
#extract the z-coordinates of headgroups
#2 is extracting the third column of the position array, which is the z-position
z_coords = headgroups.positions[:, 2]
#calculates the median of the z-coordinates
z_mid = np.median(z_coords)

# Split into leaflets, based upon the previously calculated z_mid
#I need the seperation of the upper and lower leaflets to calculate the bilayer thickness
upper = headgroups.select_atoms(f"prop z > {z_mid}")
lower = headgroups.select_atoms(f"prop z < {z_mid}")

#sanity check to see the number of atoms in each leaflet and the total number of headgroup atoms
print(f"Total headgroup atoms: {len(headgroups)}")
print(f"Upper leaflet atoms: {len(upper)}")
print(f"Lower leaflet atoms: {len(lower)}")

# Define the number of bins and edges
#divide the x and y dimensions into 50 bins
nbins = 50

#defining the edges of the bins
x_edges = np.linspace(0, u.dimensions[0], nbins + 1)
y_edges = np.linspace(0, u.dimensions[1], nbins + 1)

# Bin centers for plotting
#used to determine the center of each bin
x_centers = 0.5 * (x_edges[:-1] + x_edges[1:])
y_centers = 0.5 * (y_edges[:-1] + y_edges[1:])

# Initialize thickness map
thickness_map = np.full((nbins, nbins), np.nan)

# Loop over bins
for i in range(nbins - 1):  # Loop over x bins
    for j in range(nbins - 1):  # Loop over y bins
        x_lo, x_hi = x_edges[i], x_edges[i + 1]
        y_lo, y_hi = y_edges[j], y_edges[j + 1]

        # Select atoms in the current bin for upper and lower leaflets
        upper_bin = upper.select_atoms(f"prop x >= {x_lo} and prop x < {x_hi} and prop y >= {y_lo} and prop y < {y_hi}")
        lower_bin = lower.select_atoms(f"prop x >= {x_lo} and prop x < {x_hi} and prop y >= {y_lo} and prop y < {y_hi}")

        # Calculate mean z-coordinates if atoms are found in the bin
        if len(upper_bin) > 0 and len(lower_bin) > 0:
            upper_mean_z = np.mean(upper_bin.positions[:, 2])
            lower_mean_z = np.mean(lower_bin.positions[:, 2])
            thickness_map[j, i] = upper_mean_z - lower_mean_z  # Calculate thickness
        else:
            thickness_map[j, i] = np.nan  # Explicitly set NaN if no atoms are found in either leaflet

# Flatten the arrays for input to griddata
x_flat, y_flat = np.meshgrid(x_centers, y_centers)
x_flat = x_flat.flatten()
y_flat = y_flat.flatten()
z_flat = thickness_map.flatten()

# Mask out NaN values
valid_mask = ~np.isnan(z_flat)
x_valid = x_flat[valid_mask]
y_valid = y_flat[valid_mask]
z_valid = z_flat[valid_mask]

# Only interpolate if there are enough valid points

if len(z_valid) > 3:  # Minimum needed for triangulation
    thickness_interp = griddata(
        points=(x_valid, y_valid),
        values=z_valid,
        xi=(x_flat.reshape(nbins, nbins), y_flat.reshape(nbins, nbins)),
        method='linear',
        fill_value=np.nan)

    # Plot the interpolated data
        #set color bar limits 
        plt.figure(figsize=(6, 5))
        cmap = plt.cm.viridis.copy()
        cmap.set_bad(color='gray')

        plt.imshow(thickness_interp, map extent=[x_edges[0], x_edges[-1], y_edges[0], y_edges[-1]],origin='lower', cmap=cmap, vmin = 0, vmax = 70 )
        plt.colorbar(label='Bilayer Thickness (nm)')
        plt.xlabel('X (nm)')
        plt.ylabel('Y (nm)')
        plt.title('Interpolated Bilayer Thickness Map')
        plt.tight_layout()
        plt.savefig("bilayer_thickness_interp_t1_5us.png", dpi=300)
        plt.show()
#else:
    #print("Not enough valid data points to interpolate.")