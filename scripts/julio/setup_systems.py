#CREATE A NEW SYSTEM WITH TLCL, TCL1, AND TCL2
#PURE SYSTEMS 
#UISNG INSANE 
path="/scratch/local/julio/tutorial-martini/cardiolipin-variants-data/Insane/insane"
systems =  "/scratch/local/julio/tutorial-martini/cardiolipin-variants-data/systems"

import subprocess
# import os 
# if os.path.exists(f"{systems}/TCL1_100.gro") and os.path.exists(f"{systems}/TCL2_100.gro") and os.path.exists(f"{systems}/TLCL_100.gro"):
#     os.remove(f"{systems}/TCL1_100.gro")
#     os.remove(f"{systems}/TCL2_100.gro")
#     os.remove(f"{systems}/TLCL_100.gro")

subprocess.run(f"insane -dat {path}/lipid_variants.dat -pbc rectangular  -x 40 -y 40 -z 25 -sol W -o {systems}/TCL1_100.gro -l M3.TCL1 -p {systems}/TCL1-100.top", shell=True, check=True)
with open(f"{systems}/TCL1-100.top", "r") as f:
    lines = f.readlines()
lines[0] = '#include "/scratch/local/julio/tutorial-martini/cardiolipin-variants-data/toppar/martini_v3.0_v2/martini.itp'
with open(f"{systems}/TCL1-100.top", "w") as f:
    f.writelines(lines)

subprocess.run(f"insane -dat {path}/lipid_variants.dat -pbc rectangular -x 40 -y 40 -z 25 -sol W -o {systems}/TCL2_100.gro -l M3.TCL2 -p {systems}/TCL2-100.top", shell=True, check=True)
with open(f"{systems}/TCL2-100.top", "r") as f:
    lines = f.readlines()
lines[0] = '#include "/scratch/local/julio/tutorial-martini/cardiolipin-variants-data/toppar/martini_v3.0_v2/martini.itp'    
with open(f"{systems}/TCL2-100.top", "w") as f:
    f.writelines(lines)


subprocess.run(f"insane -dat {path}/lipid_variants.dat -pbc rectangular -x 40 -y 40 -z 25 -sol W -o {systems}/TLCL_100.gro -l M3.TLCL -p {systems}/TLCL-100.top", shell=True, check=True)
with open(f"{systems}/TLCL-100.top", "r") as f:
    lines = f.readlines()
lines[0] = '#include "/scratch/local/julio/tutorial-martini/cardiolipin-variants-data/toppar/martini_v3.0_v2/martini.itp'
with open(f"{systems}/TLCL-100.top", "w") as f:    
    f.writelines(lines)
 