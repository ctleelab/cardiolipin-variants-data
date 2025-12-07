#import required libraries 

from tqdm.contrib.concurrent import process_map
import os 
import subprocess
from pathlib import Path
from CS_util import base_path

#__file__ tells you the path to the script that is currently running 
#this is a string so Path() turns it into a path
#.resolve takes the relative path and sets it as an absolute path 
#.parent takes you one folder up so now you're in the scripts folder rather than the actual python script
script_dir = Path(__file__).resolve().parent
mdp_path = Path(script_dir.parent /"mdps") 

systems = [5]

for sys in systems:
    production_number = 1 
    #define system folder and path 
    system_folder = f"system{sys}"
    system_path = base_path / system_folder
    prod_path = system_path / "prod"
    prod_path.mkdir(parents = True, exist_ok = True)
    equil_path = system_path / f"equil"


    #files required for creating the .tpr 
    top_file = system_path / "system.top"
    mdp_file = mdp_path / "step7.2_production.mdp"
    equil_gro_file = equil_path/ "equilibration6.7.gro"
    equil_cpt_file = equil_path/ "equilibration6.7.cpt"
    tpr_file_prod1 = prod_path / f"production1.tpr"

    #string for subprocess.run
    production1_tpr = f" gmx grompp -p {top_file} -f {mdp_file} -c {equil_gro_file} -o {tpr_file_prod1} -t {equil_cpt_file}"
    #creating .tpr file
    subprocess.run(production1_tpr, shell=True, check=True)

    #output path for production run 
    output_file_prod1= prod_path / f"production{production_number}"

    #run mdrun 
    mdrun_prod1 = f"gmx mdrun -nt 120 -pin on -update gpu -gpu_id 0 -deffnm {output_file_prod1}"
    subprocess.run(mdrun_prod1, shell = True, check = True)


