import os
import MDAnalysis as mda
from MDAnalysis.coordinates.DCD import DCDWriter
import util

analysis_root = util.analysis_path
data_root = util.sim_path

# Loop through 1_small to 15_small
for i in range(1, 16):
    folder = f"{i}_small"
    analysis_dir = os.path.join(analysis_root, folder)
    frames_dir = os.path.join(analysis_dir, "frames")
    data_dir = os.path.join(data_root, folder)

    print(f"Processing {folder}...")

    # Collect all frame*.trr files sorted numerically
    trr_files = sorted(
        [os.path.join(frames_dir, f) for f in os.listdir(frames_dir) if f.startswith("frame") and f.endswith(".trr")],
        key=lambda x: int(os.path.basename(x).replace("frame", "").replace(".trr", ""))
    )

    if not trr_files:
        print(f"No TRR files found in {frames_dir}")
        continue

    # Load topology
    tpr_file = os.path.join(data_dir, "production_100.tpr")
    if not os.path.exists(tpr_file):
        print(f"Missing topology: {tpr_file}")
        continue

    # Load universe with multiple TRR files
    u = mda.Universe(tpr_file, trr_files)

    # Select atoms excluding W, CL, NA
    sel = u.select_atoms("not name W and not name CL and not name NA")

    # Output files
    dcd_out = os.path.join(analysis_dir, "traj_reduced.dcd")
    pdb_out = os.path.join(analysis_dir, "reduced.pdb")

    # Write reduced trajectory
    with DCDWriter(dcd_out, n_atoms=sel.n_atoms) as w:
        for ts in u.trajectory:
            w.write(sel)

    # Write reduced PDB
    sel.write(pdb_out)

    print(f"Saved reduced trajectory and PDB for {folder}")
