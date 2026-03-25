#!/usr/bin/env python

import subprocess
import MDAnalysis
import os
from pathlib import Path
import numpy as np
import util

large_box_size = [40, 40, 25]
small_box_size = [15, 15, 25]

# Check that mol fractions add up to 100%
for sim in util.system_compositions:
    v = 0
    for lipid, chi in util.system_compositions[sim].items():
        v += chi
    if v != 100:
        raise RuntimeError(f"Molfractions for system {sim} don't add up to 100")

CLv_sims = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

for sim, composition in util.system_compositions.items():

    if sim not in CLv_sims:
        continue

    for size in ["small"]: #"large", "small"]:
        # if size == "large":
        #     box_size = large_box_size
        #     sim_dir = util.scratch_path / f"{sim}"
        # else:
        if size == "small":
            box_size = small_box_size
            sim_dir = util.scratch_path / f"{sim}_small"

        topfile = sim_dir / "system.top"
        grofile = sim_dir / "initial.gro"

        sim_dir.mkdir(parents=True, exist_ok=True)

        u = MDAnalysis.Universe(topfile, grofile, topology_format="ITP")

        membrane = u.atoms.select_atoms(util.membrane_sel)
        solvent = u.atoms.select_atoms("resname W NA CL ION")
        headgroups = u.atoms.select_atoms("name PO41 PO42 GLC")

        with MDAnalysis.selections.gromacs.SelectionWriter(
            f"{sim_dir}/index.ndx", mode="w"
        ) as ndx:
            ndx.write(u.atoms, name="system")
            ndx.write(membrane, name="membrane")
            ndx.write(solvent, name="Solvent")
            ndx.write(headgroups, name="Headgroups")
    print(f"========{sim}========\n\n")

