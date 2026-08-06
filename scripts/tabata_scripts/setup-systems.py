systems = "/scratch/local/ttorres/cardiolipin-variants-data/systems"
mdp="/scratch/local/ttorres/cardiolipin-variants-data/mdps_310"

import subprocess

#-------------------- SETUP SYSTEM--------------------- 

# subprocess.run(f"insane -dat lipids.dat -pbc rectangular -x 40 -y 40 -z 25  -sol W -o {systems}/TLCL.gro -l M3.TLCL -p {systems}/TLCL.top", shell=True, check=True)

# #open top file as r
# with open(f"{systems}/TLCL.top", "r") as f:
#     lines = f.readlines()

# #edit top file
# lines[0] = '#include "/scratch/local/ttorres/cardiolipin-variants-data/toppar/martini_v3.0_v2/martini.itp"'

# #save top file
# with open(f"{systems}/TLCL.top", "w") as f: 
#     f.writelines(lines)

# subprocess.run(f"insane -dat lipids.dat -pbc rectangular -x 40 -y 40 -z 25  -sol W -o {systems}/TCL1.gro -l M3.TLC1 -p {systems}/TCL1.top", shell=True, check=True)
# with open(f"{systems}/TCL1.top", "r") as f:
#     lines=f.readlines()
#     lines[0]=' #include "/scratch/local/ttorres/cardiolipin-variants-data/toppar/martini_v3.0_v2/martini.itp"'

# with open(f"{systems}/TLC1.top", "w") as f:
#     f.writelines(lines)

# subprocess.run(f"insane -dat lipids.dat -pbc rectangular -x 40 -y 40 -z 25  -sol W -o {systems}/TCL2.gro -l M3.TLC2 -p {systems}/TCL2.top", shell=True, check=True)
# with open(f"{systems}/TCL2.top", "r") as f:
#     lines=f.readlines()
#     lines[0]=' #include "/scratch/local/ttorres/cardiolipin-variants-data/toppar/martini_v3.0_v2/martini.itp"'

# with open(f"{systems}/TLC2.top", "w") as f:
#     f.writelines(lines)

#------------------------------------- GENION---------------------------

#first create .tpr file for gmx genion 

#subprocess.run(f"gmx grompp -f {mdp}/step1.1_minimization.mdp -p {systems}/TLC1.top -c {systems}/TCL1.gro -o {systems}/TCL1.tpr",shell=True,check=True)

#then gmx genion function 
#subprocess.run(f"gmx genion -s {systems}/TCL1.tpr -o {systems}/TCL1-neutral.gro -p {systems}/TLC1.top -neutral -conc 0.15", shell=True, check=True) # se elige W 

#subprocess.run(f"gmx grompp -f {mdp}/step1.1_minimization.mdp -p {systems}/TLC2.top -c {systems}/TCL2.gro -o {systems}/TCL2.tpr",shell=True,check=True)
#subprocess.run(f" echo 'W' | gmx genion -s {systems}/TCL2.tpr -o {systems}/TCL2-neutral.gro -p {systems}/TLC2.top -neutral -conc 0.15", shell=True, check=True) # se elige W 

#subprocess.run(f"gmx grompp -f {mdp}/step1.1_minimization.mdp -p {systems}/TLCL.top -c {systems}/TLCL.gro -o {systems}/TLCL.tpr",shell=True,check=True)
#subprocess.run(f" echo 'W' | gmx genion -s {systems}/TLCL.tpr -o {systems}/TLCL-neutral.gro -p {systems}/TLCL.top -neutral -conc 0.15", shell=True, check=True) # se elige W 

# #final file 
# #top neutral membrane
# #gro neutral membrane 

#-------------------------------GROUPING-------------------------------------
 
# subprocess.run(f'echo -e "r W | r NA | r CL \n name 7  Solvent \\n r TCL1 \n name 8 Bilayer \nq" | gmx make_ndx -f {systems}/TCL1-neutral.gro -o {systems}/index-TCL1.ndx', shell=True, check=True)
# subprocess.run(f'echo -e "r W | r NA | r CL \n name 7  Solvent \\n r TCL2 \n name 8 Bilayer \nq" | gmx make_ndx -f {systems}/TCL2-neutral.gro -o {systems}/index-TCL2.ndx', shell=True, check=True)
# subprocess.run(f'echo -e "r W | r NA | r CL \n name 7  Solvent \\n r TLCL \n name 8 Bilayer \nq" | gmx make_ndx -f {systems}/TLCL-neutral.gro -o {systems}/index-TLCL.ndx', shell=True, check=True)

#-------------------------------MINIMIZATION 1------------------------------

# subprocess.run(f'gmx grompp -f {mdp}/step1.1_minimization.mdp -c {systems}/TCL1-neutral.gro -p {systems}/TLC1.top -o {systems}/TCL1-min1.tpr', shell=True, check=True)
# subprocess.run(f'gmx mdrun -s {systems}/TCL1-min1.tpr -v -c {systems}/TCL1-min1.gro', shell=True, check=True)

# subprocess.run(f'gmx grompp -f {mdp}/step1.1_minimization.mdp -c {systems}/TCL2-neutral.gro -p {systems}/TLC2.top -o {systems}/TCL2-min1.tpr', shell=True, check=True)
# subprocess.run(f'gmx mdrun -s {systems}/TCL2-min1.tpr -v -c {systems}/TCL2-min1.gro', shell=True, check=True)

# subprocess.run(f'gmx grompp -f {mdp}/step1.1_minimization.mdp -c {systems}/TLCL-neutral.gro -p {systems}/TLCL.top -o {systems}/TLCL-min1.tpr', shell=True, check=True)
# subprocess.run(f'gmx mdrun -s {systems}/TLCL-min1.tpr -v -c {systems}/TLCL-min1.gro', shell=True, check=True)

#-------------------------------MINIMIZATION 2------------------------------

subprocess.run(f'gmx grompp -f {mdp}/step1.2_minimization.mdp -c {systems}/TCL1-neutral.gro -p {systems}/TLC1.top -o {systems}/TCL1-min2.tpr', shell=True, check=True)
subprocess.run(f'gmx mdrun -s {systems}/TCL1-min1.tpr -v -c {systems}/TCL1-min2.gro', shell=True, check=True)

subprocess.run(f'gmx grompp -f {mdp}/step1.2_minimization.mdp -c {systems}/TCL2-neutral.gro -p {systems}/TLC2.top -o {systems}/TCL2-min2.tpr', shell=True, check=True)
subprocess.run(f'gmx mdrun -s {systems}/TCL2-min2.tpr -v -c {systems}/TCL2-min2.gro', shell=True, check=True)

subprocess.run(f'gmx grompp -f {mdp}/step1.2_minimization.mdp -c {systems}/TLCL-neutral.gro -p {systems}/TLCL.top -o {systems}/TLCL-min2.tpr', shell=True, check=True)
subprocess.run(f'gmx mdrun -s {systems}/TLCL-min2.tpr -v -c {systems}/TLCL-min2.gro', shell=True, check=True)