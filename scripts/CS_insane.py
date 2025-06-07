#load in the systems 
import CS_util as util

#create a folder
from pathlib import Path

#helps run bash commands within python 
import subprocess 

base_path = Path("/scratch/casakurai/cardiolipin-variants-project/cardiolipin-variants-data/systems-initial")


#goal loop through each system composition in CS_util 
#create a for loop takes the component system compositions and iterates through the dictionary 

# #stating completed systems
completed_systems = [5,6,7,8,9,10]

#items because system compositions are a dictionary
for sims, compositions in util.system_compositions.items():
    if sims not in completed_systems:
        continue 
    
    #create a folder for each system in the systems-auto folder
    folder_name = f"system-{sims}"
    #coverts the folder name which is a string to a Path object 
    folder_path = base_path/folder_name
    folder_path.mkdir(exist_ok=True)
    
    #turn the compositions into a string for insane to properly run TOCL:100 
    for k, v in compositions.items():
        compositions_str = f"{k}:{v}"
    
    #write gro and top files to the created folder with no neutralization
    output_gro = folder_path / f"system-{sims}-40nm.gro"
    output_top = folder_path / f"system.top"
    output_tpr = folder_path / f"system-{sims}-40nm.tpr"


    #write gro and top files to the created folder with neutralization
    #this naming need to match the CS_minimization.sh script
    neutral_gro = folder_path / f"inital.gro"

    #run insane function for large box 
    insane_run = f"insane -x 40 -y 40 -z 25 -sol W -o {output_gro} -l {compositions_str} -p {output_top}"

    #subprocess running, meaning takes the insane_run string and runs it as a bash command
    subprocess.run(insane_run ,shell = True, check = True )
    
    #current issue is doesn't know where to find martini.itp file in each of the top files


    #rewrite the phrase #include "martini.itp" with #include "/scratch/casakurai/cardiolipin-variants-project/cardiolipin-variants-data/toppar/martini_v3.0_openbeta/martini.itp"
    martini_itp_dir = "/scratch/casakurai/cardiolipin-variants-project/cardiolipin-variants-data/toppar/martini_v3.0_openbeta/"
    with open(output_top, 'r') as file:
        lines = file.readlines()
    new_lines = []
    for line in lines:
        if line.strip().startswith('#include "martini.itp"'):
            new_lines.append(f'#include "{martini_itp_dir}martini.itp"\n')
        else:
            new_lines.append(line)  # Keep all other lines unchanged


    # Write back the modified .top file
    with open(output_top, 'w') as f:
        f.writelines(new_lines)


    #create a tpr file with step6.0_minimization.mdp in order to neutralize the membrane 
    initial_run = f"gmx grompp -f ../mdps/step6.0_minimization.mdp -c {output_gro} -p {output_top} -o {output_tpr}" 

    
    subprocess.run(initial_run, shell=True, check=True)

    #neutralize the membrane with NaCl
    neutralize_run = f"gmx genion -s {output_tpr} -o {neutral_gro} -p {output_top} -neutral -conc .15"

    #input ensures that Waters is replaced by Na and Cl ions
    subprocess.run(neutralize_run, shell = True, check = True, input = 'W\n', text = True)


    


  



    
    
    


    





#first create initial large membrane with insane 






#insane function

#dimensions
#composition
#naming 