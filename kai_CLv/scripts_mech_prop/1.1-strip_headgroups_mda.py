"""Center and extract trajectories of headgroup beads.
"""
import MDAnalysis
from tqdm.auto import tqdm
from tqdm.contrib.concurrent import process_map
from pathlib import Path
import os
import subprocess

import util 

def _strip_trajectory(sim: str) -> None:
    """Helper function to run trajconv to center and produce stripped trajectories

    Args:
        sim (str): Name of the system
    """

    source_dir = util.sim_path / sim
    staging_dir = util.analysis_path / sim
    staging_dir.mkdir(parents=True, exist_ok=True)

    os.chdir(staging_dir)
    print("--------------\n\n\n\n\n")
    
    # echo 3 means select group 3, in this case is Phosphates
    trjconv_cmd = f"echo '3' | gmx trjconv -f {source_dir}/production.gro -o headgroups.gro -n {source_dir}/index.ndx -s {staging_dir}/analysis.tpr"
    print("--------------\n\n\n\n\n")
    print(trjconv_cmd)

    subprocess.run(trjconv_cmd, shell=True, check=True)

    # echo 0 3 means center regarding the group 0, system (why not only bilayer?), and select group 3, in this case is Phosphates
    trjconv_cmd = f"echo '0 3' | gmx trjconv -f {source_dir}/production.trr -center -o headgroups.xtc -n {source_dir}/index.ndx -s {staging_dir}/analysis.tpr"
    print(trjconv_cmd)
    subprocess.run(trjconv_cmd, shell=True, check=True, capture_output=True)


# Process trajectories in parallel
jobs = []
# job_fragments = [16, 17, 19, 20, 21, 22, 23, 24]

# for sim in tqdm(util.simulations, desc=f"Generating analysis.tpr"):
    # if not sim in job_fragments:
    #     continue
# for sim in ['1']:

    # Generate analysis.tpr, this is only needed when you changed the index file with respect to production.tpr
    # In this case, I changed it (with update_index.py) but one could set this correct from the beginning and that would be better
    # If you don't change the index file, you can just call production.tpr in the trjconv commands

    # cmd = f"gmx grompp -p {source_dir}/system.top -f {util.mdp_path}/step3.8_production.mdp -n {source_dir}/index.ndx -c {source_dir}/production.gro -o {staging_dir}/analysis.tpr"
    # subprocess.run(cmd, shell=True, check=True)

if __name__ == "__main__":    
    for sim in ['1','1_small','2','2_small','3','3_small','4','4_small','5','5_small','6','6_small','7','7_small','8','8_small']:
        print(f"Preparing simulation {sim}...")
            
        sim = str(sim)
        source_dir = util.sim_path / sim
        staging_dir = util.analysis_path / sim
        staging_dir.mkdir(parents=True, exist_ok=True)
        
        cmd = f"gmx grompp -p {source_dir}/system.top -f {util.mdp_path}/step3.8_production.mdp -n {source_dir}/index.ndx -c {source_dir}/production.gro -o {staging_dir}/analysis.tpr"
        subprocess.run(cmd, shell=True, check=True) 
        
        jobs.append(sim)

    # _strip_trajectory(jobs[0])
    r = process_map(_strip_trajectory, jobs, max_workers=8) 
