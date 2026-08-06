"""Center and extract trajectories of headgroup beads using gmx trajconv.
"""
from tqdm.auto import tqdm
from tqdm.contrib.concurrent import process_map
from pathlib import Path
import os
import subprocess

import util 

path= Path("/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts")
analysis = Path("/scratch/local/montsecampa/cardiolipin-variants-data/.pixi/analysis-ENLACE")
mdppath = Path("/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/mdps_310")


def _strip_trajectory(sim: str) -> None:
    """Helper function to run trajconv to center and produce stripped trajectories

    Args:
        sim (str): Name of the system
    """

    source_dir = (path/ sim)
    staging_dir = (analysis/sim)
    staging_dir.mkdir(parents=True, exist_ok=True)

    os.chdir(staging_dir)
    print("--------------\n\n\n\n\n")
    
    # echo 3 means select group 3, in this case is Phosphates
    trjconv_cmd = f"echo '5' | gmx trjconv -f {source_dir}/TLCL_prod1.gro -o headgroups.gro -n {source_dir}/index_po4.ndx -s {staging_dir}/analysis.tpr"
    print("--------------\n\n\n\n\n")
    print(trjconv_cmd)

    subprocess.run(trjconv_cmd, shell=True, check=True)

    # echo 0 3 means center regarding the group 0 (system) and select group 3, in this case is Phosphates 
    # -e 5000000 means to only process the first 5 microseconds of the trajectory, which is the length of the shortest one
    trjconv_cmd = f"echo '0 5' | gmx trjconv -f {source_dir}/TLCL_prod1.xtc -center -o headgroups.xtc -n {source_dir}/index_po4.ndx -s {staging_dir}/analysis.tpr -e 5000000"
    print(trjconv_cmd)
    subprocess.run(trjconv_cmd, shell=True, check=True, capture_output=True)


# Process trajectories in parallel
jobs = []

if __name__ == "__main__":    
    for sim in [1]: 
        print(f"Preparing simulation {sim}...")
            
        sim = str(sim)
        source_dir = (path/sim)
        staging_dir = (analysis/sim)
        staging_dir.mkdir(parents=True, exist_ok=True)

        print("creating analysis.tpr file")
        cmd = f"gmx grompp -p {source_dir}/TLCL.top -f {util.mdp_path}/step3.8_production.mdp -n {source_dir}/index_po4.ndx -c {source_dir}/TLCL_prod1.gro -o {staging_dir}/analysis.tpr"
        subprocess.run(cmd, shell=True, check=True) 
        
        jobs.append(sim)

    # _strip_trajectory(jobs[0])
    r = process_map(_strip_trajectory, jobs, max_workers=8) 