#goal: to create a new .ndx that contains the PO4 group

#read in the production.gro file 
#create a new .ndx 
#have all your old groups(so look at your original scripts)
#but in addition add the new group "phosphates"
#in this group you will select PO4 beads
#cardiolipin has 2 PO4 beads. Check the exact name of these

#then once the new index file is created name it index_po4.ndx 


#then you should be able to run the 1.1 script 

from pathlib import Path
import subprocess


base = Path(
    "/scratch/local/montsecampa/cardiolipin-variants-data/"
    "cardiolipin-variants-data/scripts"
)


systems = {
    "1": ("TLCL_prod1.gro", "TLCLindex.ndx"),
    "2": ("TCL1_prod1.gro", "TCL1index.ndx"),
    "3": ("TCL2_prod1.gro", "TCL2index.ndx"),
}


for folder, files in systems.items():

    gro_file, old_index = files
    system_path = base / folder

    print(f"Creando index_po4.ndx para la simulación {folder}...")

    command = [
        "gmx",
        "make_ndx",
        "-f", str(system_path / gro_file),
        "-n", str(system_path / old_index),
        "-o", str(system_path / "index_po4.ndx"),
    ]

    selections = (
        "a PO41 | a PO42\n"
        "name 9 Phosphates\n"
        "q\n"
    )

    subprocess.run(
        command,
        input=selections,
        text=True,
        check=True,
    )


print("Los tres archivos index_po4.ndx fueron creados.")