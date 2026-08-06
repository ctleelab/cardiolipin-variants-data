# import subprocess 
# subprocess.run("insane -dat lipids.dat -pbc rectangular -x 40 -y 40 -z 25 -sol W -o TCL1.gro -l M3.TCL1 -p TCL1.top", shell=True, check=True)

# #open top file as r
# with open("TCL1.top", "r") as f:
#     lines = f.readlines()

# #edit top file
# lines [0] = '#include "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/toppar/martini_v3.0_v2/martini.itp"'

# #save top file 
# with open ("TCL1.top", "w") as f:
#     f.writelines(lines)

# subprocess.run("insane -dat lipids.dat -pbc rectangular -x 40 -y 40 -z 25 -sol W -o TCL2.gro -l M3.TCL2 -p TCL2.top", shell=True, check=True)
# #open top file as r
# with open("TCL2.top", "r") as f:
#     lines = f.readlines()

# #edit top file
# lines [0] = '#include "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/toppar/martini_v3.0_v2/martini.itp"'

# #save top file 
# with open ("TCL2.top", "w") as f:
#     f.writelines(lines)


import subprocess
subprocess.run("insane -dat lipids.dat -pbc rectangular -x 40 -y 40 -z 25 -sol W -o TLCL.gro -l M3.TLCL -p TLCL.top", shell=True, check=True)
#open top file as r
with open("TLCL.top", "r") as f:
     lines = f.readlines()

#edit top file
lines [0] = '#include "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/toppar/martini_v3.0_v2/martini.itp"'

#save top file 
with open ("TLCL.top", "w") as f:
     f.writelines(lines)