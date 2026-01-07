import os
import MDAnalysis as mda
from MDAnalysis.transformations import (
    unwrap,
    center_in_box,
    wrap
)
import shutil

import util  # assumes util.scratch_path, util.analysis_path, util.membrane_sel exist


def find_topology(system_path):
    """Return the best available topology file."""
    candidates = [
        "production.tpr",
    ]
    for c in candidates:
        f = os.path.join(system_path, c)
        if os.path.isfile(f):
            return f
    raise FileNotFoundError(f"No topology file found in {system_path}")


def process_all_systems():
    base = util.scratch_path
    systems = [f"{i}_small" for i in range(1, 16)]

    for sysname in systems:
        print(f"\n--- Processing {sysname} ---")

        system_path = os.path.join(base, sysname)

        # Topology
        top = find_topology(system_path)

        # Trajectory
        xtc = os.path.join(system_path, "production_100.trr")
        if not os.path.isfile(xtc):
            print(f"  Skipping {sysname}: missing production_100.trr")
            continue

        # Output directory
        outdir = os.path.join(util.analysis_path, sysname)
        os.makedirs(outdir, exist_ok=True)

        outfile = os.path.join(outdir, "production_100_processed.trr")

        # Load universe
        u = mda.Universe(top, xtc)

        # Membrane selection from util
        membrane = u.select_atoms(util.membrane_sel)

        # ----------------------------------------------------
        # Transformations (no alignment):
        #   1. unwrap
        #   2. center_in_box
        #   3. wrap(compound='residues')
        # ----------------------------------------------------
        transforms = [
            unwrap(u.atoms),
            center_in_box(membrane, wrap=True),
            wrap(u.atoms, compound='residues')
        ]
        u.trajectory.add_transformations(*transforms)

        # Write final trajectory
        with mda.Writer(outfile, n_atoms=u.atoms.n_atoms) as W:
            for ts in u.trajectory:
                W.write(u.atoms)

        shutil.copy(os.path.join(system_path, "production.gro"),
                    os.path.join(outdir, "production.gro"))

        print(f"  Saved centered + wrapped trajectory and gro file → {outfile}")


if __name__ == "__main__":
    process_all_systems()
