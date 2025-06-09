#goal run the equlibration for each system 1-10

#goal loop through each system folder
#take the minimization6.1 files 

#import libraries
import subprocess
from pathlib import Path 


#setting path
base_path = Path("/scratch/casakurai/cardiolipin-variants-project/cardiolipin-variants-data/systems-initial")
minimization_path = Path("/scratch/casakurai/cardiolipin-variants-project/cardiolipin-variants-data/mdps")


#set system_number to 1 outside of the loop
system_number = 2

while system_number <= 9:
    system_folder = f"system-{system_number}"
    system_path = base_path / system_folder
        
    #create folder and path for equilibration
    equilibration_folder = system_path / f"equil"
    equilibration_folder.mkdir(exist_ok = True)
    equilibration_path = system_path / equilibration_folder
    equilibration_number = 6.2
    gro = system_path/ f"minimization6.1.gro"

    while equilibration_number <= 6.7:
        # Define files 
        system_top = system_path/ f"system.top"
        equil_mdp = minimization_path / f"step{equilibration_number}_equilibration.mdp"
        tpr_file = equilibration_path / f"equilibration{equilibration_number}.tpr"
        output_file_equil = equilibration_path / f"equilibration{equilibration_number}"
        if equilibration_number == 6.2: 
            #create .tpr
            equil_tpr = f" gmx grompp -p {system_top} -f {equil_mdp} -c {gro} -r {gro} -o {tpr_file} -maxwarn 1"
            subprocess.run(equil_tpr, shell = True, check = True)

            #run equilibration
            equil_mdrun = f" gmx mdrun -nt 64 -update gpu -gpu_id 0  -pin on -v -pinstride 1 -nstlist 100 -deffnm {output_file_equil}"
            subprocess.run(equil_mdrun, shell = True, check = True)

            #input the equilibration gro file as new gro
            gro = equilibration_path / f"equilibration{equilibration_number}"

            equilibration_number += .1
        #runs 6.3 and above equilibration step 
        if equilibration_number < 6.7: 
            #re-define files 
            equil_mdp = minimization_path / f"step{equilibration_number}_equilibration.mdp"
            tpr_file = equilibration_path / f"equilibration{equilibration_number}.tpr"
            output_file_equil = equilibration_path / f"equilibration{equilibration_number}"
            previous_equilibration_number = round(equilibration_number - 0.1,1) 
            cpt_file = equilibration_path / f"equilibration{previous_equilibration_number}.cpt"

            #create .tpr
            equil_tpr = f" gmx grompp -p {system_top} -f {equil_mdp} -c {gro} -r {gro} -o {tpr_file} -t {cpt_file} -maxwarn 1"
            subprocess.run(equil_tpr, shell = True, check = True)

            #run equilibration
            equil_mdrun = f" gmx mdrun -nt 64 -update gpu -gpu_id 0  -pin on -v -pinstride 1 -nstlist 100 -deffnm {output_file_equil}"
            subprocess.run(equil_mdrun, shell = True, check = True)

            #update gro file 
            gro = equilibration_path/ f"equilibration{equilibration_number}"

            equilibration_number = round(equilibration_number + 0.1,1) 

        if equilibration_number == 6.7: 
            #re-define files 
            equil_mdp = minimization_path / f"step{equilibration_number}_equilibration.mdp"
            tpr_file = equilibration_path / f"equilibration{equilibration_number}.tpr"
            output_file_equil = equilibration_path / f"equilibration{equilibration_number}"
            previous_equilibration_number = round(equilibration_number - 0.1,1) 
            cpt_file = equilibration_path / f"equilibration{previous_equilibration_number}.cpt"

            #create .tpr
            equil_tpr = f" gmx grompp -p {system_top} -f {equil_mdp} -c {gro} -r {gro} -o {tpr_file} -t {cpt_file} -maxwarn 1"
            subprocess.run(equil_tpr, shell = True, check = True)

            #run equilibration
            equil_mdrun = f" gmx mdrun -nt 64 -update gpu -gpu_id 0  -pin on -v -pinstride 1 -nstlist 100 -deffnm {output_file_equil}"
            subprocess.run(equil_mdrun, shell = True, check = True)

            #update gro file 
            gro = equilibration_path/ f"equilibration{equilibration_number}"

            equilibration_number = round(equilibration_number + 0.1,1) 

            system_number += 1
            
    
        







