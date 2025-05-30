#!/usr/bin/env python

import subprocess

import MDAnalysis
import os
from pathlib import Path
import numpy as np

import CS_util

large_box_size = [40, 40, 25]
small_box_size = [15, 15, 25]

# Check that mol fractions add up to 100%
for sim in CS_util.system_compositions:
    #initialize the mol fraction to 0
    v = 0
    #adds up the mol fractions of all lipids in the system
    #loops over each lipid and its corresponding mol fraction (chi) and the items gives both the lipid name and its molar fraction
    for lipid, chi in CS_util.system_compositions[sim].items():
        #add the mol fraction to variable v
        v += chi
    if v != 100:
        raise RuntimeError(f"Molfractions for system {sim} don't add up to 100")


sim_path = Path("/scratch/casakurai/cardiolipin-variants-project/cardiolipin-variants-data/systems/sims_new")
insane_path = os.path.expanduser("~./local/bin/insane")


cdl2_sims = [16,17,19,20,21,22,23,24]

#loops through each simulations and its composition in the dictionary util.system_compositions
for sim, composition in CS_util.system_compositions.items():

    if sim not in cdl2_sims:
        continue
    #for each simulations, create a large and small box
    for size in ["large", "small"]:
        if size == "large":
            box_size = large_box_size
            sim_dir = sim_path / f"{sim}_large"
        else:
            box_size = small_box_size
            sim_dir = sim_path / f"{sim}_small"

        topfile = sim_dir / "system.top"
        grofile = sim_dir / "initial.gro"

        sim_dir.mkdir(parents=True, exist_ok=True)

        #runs insane for both large and small boxes 
        if size == "small":
            args = (
                args
            ) = f"insane -salt 0.15 -sol W:90 -sol WF:10 -x {box_size[0]} -y {box_size[1]} -z {box_size[2]} -o {grofile} -p {topfile}  -pbc rectangular "
        else:
            args = f"insane -salt 0.15 -sol W:90 -sol WF:10 -x {box_size[0]} -y {box_size[1]} -z {box_size[2]} -o {grofile} -p {topfile}  -pbc rectangular "
        #loop through each lipid type and add the concentrations to the args function 
        for lipid, chi in composition.items():
            if chi == 0:
                continue
            # args += f"-l {lipid}:{chi} -u {lipid}:{chi} "
            args += f"-l M2.{lipid}:{chi} -u M2.{lipid}:{chi} "
        #execute the insane command constructed in the args string using a subprocess shell call 
        # print(args)
        try: 
            subprocess.run(args, shell=True, check=True)
        except subprocess.CalledProcessError as e:
            print(f"Failed to run insane for the system {sim} ({size} box): {e}")
            continue
        

        #defining the systems vs membrane in the .gro file
        #first load into MDAnalysis universe 
        u = MDAnalysis.Universe(topfile, grofile, topology_format="ITP")
        # print(u)
        #select lipids, and these will be part of the membrane 
        membrane = u.atoms.select_atoms(CS_util.membrane_sel)

        #creates an index group that defines all atoms in the system as system, and lipids as membrane
        with MDAnalysis.selections.gromacs.SelectionWriter(
            f"{sim_dir}/index.ndx", mode="w"
        ) as ndx:
            ndx.write(u.atoms, name="system")
            ndx.write(membrane, name="membrane")
    print("================\n\n")



""" # Compare the discretized composition to the target composition
for sim, composition in CS_util.system_compositions.items():
    for size in ["large", "small"]:
        if size == "large":
            box_size = large_box_size
            sim_dir = sim_path / f"{sim}"
        else:
            box_size = small_box_size
            sim_dir = sim_path / f"{sim}_small"

        topfile = sim_dir / "system.top"
        grofile = sim_dir / "initial.gro"

        u = MDAnalysis.Universe(topfile, grofile, topology_format="ITP")
        d = util.count_residues(u)
        c = u.atoms.charges

        total_lipids = 0
        for k in util.lipid_names:
            if k in d:
                total_lipids += d[k]

        normed_comp = {}
        discretized_composition_str = ""
        base_composition_str = ""
        for k in util.lipid_names:
            if k in d:
                discretized_composition_str += f"{k}: {100*d[k]/total_lipids:0.2f}; "
                base_composition_str += f"{k}: {composition[k]:0.2f}; "
                normed_comp[k] = d[k] / total_lipids
            else:
                discretized_composition_str += f"{k}: {0:0.2f}; "
                base_composition_str += f"{k}: {0:0.2f}; "
                normed_comp[k] = 0
        print(sim_dir)
        print(f"CHARGE: {np.sum(c)}")
        print(discretized_composition_str)
        print(base_composition_str)
        print("================\n\n")
 """
