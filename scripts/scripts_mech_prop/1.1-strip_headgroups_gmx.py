"""Center and extract trajectories of headgroup beads using gmx trajconv.
"""
from tqdm.auto import tqdm
from tqdm.contrib.concurrent import process_map
from pathlib import Path
import os
import subprocess

import util 

path= Path('/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts')
analysis= Path('/scratch/local/montsecampa/cardiolipin-variants-data/.pixi/analysis-ENLACE')
prod=Path("/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/mdps_310")

def _strip_trajectory(sim: str) -> None: 
    # Defines a helper function named _strip_trajectory.
    # sim must be a string, such as "1", "2", or "15".
    # -> None means that the function does not return a useful value.
    # Instead, it creates output files.

    """Helper function to run trajconv to center and produce stripped trajectories 

    Args:
        sim (str): Name of the system
    """
    
    # Build the path to the folder containing the original simulation files.
    source_dir = (path/ sim) 
    
    # Build the path to the folder where analysis files will be stored
    staging_dir =  (analysis/sim) 

    # Create the analysis folder.
    staging_dir.mkdir(
     parents=True,  # Also create any missing parent folders.
     exist_ok=True  # Do not raise an error if the folder already exists.
     )               

    # Change the current working directory to the analysis folder.
    # Files written with relative output names will be saved in this folder.
    os.chdir(staging_dir)  

    # Print a visual separator in the terminal.
    print("--------------\n\n\n\n\n")
    
    # echo 3 means select group 3, in this case is Phosphates
    # Build the first gmx trjconv command.
    # echo '3' automatically selects index group 3.
    # According to this script, group 3 corresponds to the phosphate beads.
    # production.gro is a single structure, usually the final simulation frame.
    # headgroups.gro will contain only the selected phosphate group.
    trjconv_cmd = f"echo '9' | gmx trjconv -f {source_dir}/TLCL_prod1.gro -o headgroups.gro -n {source_dir}/index_po4.ndx -s {staging_dir}/analysis.tpr"
    
    # Print another visual separator.
    print("--------------\n\n\n\n\n") 

    # Display the complete GROMACS command before executing it.
    print(trjconv_cmd)     

    # Execute the command in the shell.
    # shell=True is needed because the command uses the pipe symbol |.
    # check=True stops the script if the command returns an error.
    subprocess.run(trjconv_cmd, shell=True, check=True) 

    # echo 0 3 means center regarding the group 0 (system) and select group 3, in this case is Phosphates 
    # -e 5000000 means to only process the first 5 microseconds of the trajectory, which is the length of the shortest one
    
    # Build the second gmx trjconv command.
    #
    # echo '0 3' provides two selections:
    #   0 -> group used for centering, assumed here to be System.
    #   3 -> group written to the output, assumed here to be Phosphates.
    # -f production.xtc reads the full compressed trajectory.
    # -center centers every trajectory frame using group 0.
    # -o headgroups.xtc writes the processed phosphate trajectory.
    # -n index.ndx provides the custom index groups.
    # -s analysis.tpr provides system and topology information.
    # -e 5000000 stops processing at 5,000,000 ps, which is 5 microseconds.
    trjconv_cmd = f"echo '0 9' | gmx trjconv -f {source_dir}/TLCL_prod1.xtc -center -o headgroups.xtc -n {source_dir}/index_po4.ndx -s {staging_dir}/analysis.tpr -e 5000000"
    
     # Display the second command before executing it.
    print(trjconv_cmd)
    
    # Execute the trajectory-processing command.
    # capture_output=True stores stdout and stderr instead of printing them.
    subprocess.run(trjconv_cmd, shell=True, check=True, capture_output=True)


# Process trajectories in parallel

# Create an empty list that will store the simulation names or numbers
jobs = []


# This block runs only when the script is executed directly.
# It does not run when the file is imported as a module.
# This protection is especially important for multiprocessing.
if __name__ == "__main__":    
    
    # Loop over simulation folders numbered from 1 to 15.
    for sim in [1 ]: 
        
        # Print which simulation is currently being prepared.
        print(f"Preparing simulation {sim}...")

        # Convert the simulation number from an integer to a string.
        # For example, 4 becomes "4".    
        sim = str(sim)

        # Build the path to the original simulation folder.
        source_dir = (path/sim) 
        
        # Build the path to the analysis folder for this simulation.
        staging_dir = (analysis/sim) 
        
        # Create the analysis folder if it does not already exist.    
        staging_dir.mkdir(parents=True, exist_ok=True)
        
        # Build the gmx grompp command used to create analysis.tpr.
        #
        # -p system.top provides the system topology.
        # -f step3.8_production.mdp provides simulation parameters.
        # -n index.ndx provides custom index groups.
        # -c production.gro provides the coordinate structure.
        # -o analysis.tpr defines the output TPR file.
        cmd = f"gmx grompp -p {source_dir}/TLCL.top -f {prod}/step3.8_production.mdp -n {source_dir}/index_po4.ndx -c {source_dir}/TLCL_prod1.gro -o {staging_dir}/analysis.tpr"
        
        # Execute the gmx grompp command.
        # shell=True runs it through the shell.
        # check=True stops the script if grompp fails.
        subprocess.run(cmd, shell=True, check=True) 
        
        # Add the simulation name to the jobs list.
        # This simulation will later be processed by _strip_trajectory.
        jobs.append(sim)

    # _strip_trajectory(jobs[0])

     # Optional test line.
    # If uncommented, it would process only the first simulation in jobs.
    # _strip_trajectory(jobs[0])

    # Run _strip_trajectory for every simulation in jobs.
    # Up to 8 separate processes can run simultaneously.
    # process_map also displays a progress bar.
    #
    # Since _strip_trajectory returns None, r will contain one None value
    # for each completed simulation.
    r = process_map(_strip_trajectory, jobs, max_workers=8) 

