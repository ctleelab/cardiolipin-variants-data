#!/usr/bin/env python

"""Center and extract trajectories of headgroup beads.
"""
import MDAnalysis
#library for showing a progress bar for runs
from tqdm.auto import tqdm
#library that does parallel processing
from tqdm.contrib.concurrent import process_map
from pathlib import Path
#allows you to interact with the operating system
import os
import subprocess

import CS_util as util # Local utilities and definitions


def _strip_trajectory(sim: str) -> None:
    """Helper function to run trajconv to center and produce stripped trajectories

    Args:
        sim (str): Name of the system
    """

    source_dir = util.sim_path / sim
    staging_dir = util.analysis_path / sim
    staging_dir.mkdir(parents=True, exist_ok=True)

    os.chdir(staging_dir)

    #create trajectory file with only PO4
    trjconv_cmd = f"echo '2' | gmx trjconv -f {source_dir}/production1.gro -o po4_only.gro -n po4_membrane.ndx -s analysis.tpr"
    subprocess.run(trjconv_cmd, shell=True, check=True)

    #center the trajectory which is important b/c membrane can move through the simulation box during the simulation
    trjconv_cmd = f"echo '1 2' | gmx trjconv -f {source_dir}/production1.trr -center -o po4_all.xtc -n {staging_dir}/po4_membrane.ndx -s {staging_dir}/analysis.tpr"
    
    # print(trjconv_cmd)
    subprocess.run(trjconv_cmd, shell=True, check=True)


    # for i in range(1, 6):
    #     trjconv_cmd = f"echo '0 1' | {util.gmxls_bin} trjconv -f {source_dir}/production{i}.trr -center -o po4_{i}.xtc -n {staging_dir}/po4_membrane.ndx -s {staging_dir}/analysis.tpr"
    #     # print(trjconv_cmd)
    #     subprocess.run(trjconv_cmd, shell=True, check=True)


# Generate index files and process trajectories in parallel
jobs = []
# job_fragments = [16, 17, 19, 20, 21, 22, 23, 24]

# for sim in tqdm(util.simulations, desc=f"Generating ndx and analysis.tpr"):
    # if not sim in job_fragments:
    #     continue
for sim in ['system10-CL22']:
    sim = str(sim)
    source_dir = util.sim_path / sim 
    staging_dir = util.analysis_path / sim
    staging_dir.mkdir(parents=True, exist_ok=True)

    u = MDAnalysis.Universe(
        f"{source_dir}/system.top",
        f"{source_dir}/production1.gro",
        topology_format="ITP",
    )
    membrane = u.atoms.select_atoms(util.membrane_sel)
    po4 = u.atoms.select_atoms(util.po4_sel)
    all_atoms = u.atoms 

    with MDAnalysis.selections.gromacs.SelectionWriter(
        f"{staging_dir}/po4_membrane.ndx", mode="w"
    ) as ndx:
        ndx.write(all_atoms, name = "system")
        ndx.write(membrane, name="membrane")
        ndx.write(po4, name="po4")

    # Generate analysis.tpr
    cmd = f"gmx grompp -p {source_dir}/system.top -f {util.mdp_path}/step7.2_production.mdp -n {staging_dir}/po4_membrane.ndx -c {source_dir}/production1.gro -o {staging_dir}/analysis.tpr"
    subprocess.run(cmd, shell=True, check=True)

    mdout_mdp = Path.cwd() / "mdout.mdp"
    if mdout_mdp.exists():
        mdout_mdp.unlink()

    jobs.append(sim)

#running 
r = process_map(_strip_trajectory, jobs, max_workers=12)
