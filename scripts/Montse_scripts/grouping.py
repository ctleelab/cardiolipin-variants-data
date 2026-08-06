# import subprocess 
# subprocess.run(f'echo -e "r W | r NA | r CL \n name 7 Solvent\\n r TCL1\n name 8 Bilayer\nq" | gmx make_ndx -f TCL1_solvated.gro -o index.ndx', shell=True, check=True)

# import subprocess 
# subprocess.run(f'echo -e "r W | r NA | r CL \n name 7 Solvent\\n r TCL2\n name 8 Bilayer\nq" | gmx make_ndx -f TCL2_solvated.gro -o TCL2index.ndx', shell=True, check=True)

import subprocess 
subprocess.run(f'echo -e "r W | r NA | r CL \n name 7 Solvent\\n r TLCL\n name 8 Bilayer\nq" | gmx make_ndx -f TLCL_solvated.gro -o TLCLindex.ndx', shell=True, check=True)