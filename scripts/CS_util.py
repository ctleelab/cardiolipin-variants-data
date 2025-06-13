
from pathlib import Path

#list
simulations = [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
]

#dictionary
system_compositions = {
    1: {
        "TOCL": 100,
    },
    2: {
        "MLCL": 100,
    },
    3: {
        "CL10": 100,
    },
    4: {
        "CL01": 100,
    },
    5: {
        "POCL": 100,
    },
    6: {
        "CL02": 100,
    },
    7: {
        "CL11": 100,
    },
    8: {
        "CL12": 100,
    },
    9: {
        "CL21": 100,
    },
    10: {
        "CL22": 100,
    }
}

#Paths
base_path = Path("/scratch/casakurai/cardiolipin-variants-project/cardiolipin-variants-data/systems-initial")

analysis_path = Path("/scratch/casakurai/cardiolipin-variants-project/cardiolipin-variants-data/analysis")

sim_path = Path("/scratch/casakurai/cardiolipin-variants-project/cardiolipin-variants-data/systems")
 
mdp_path = ("/scratch/casakurai/cardiolipin-variants-project/cardiolipin-variants-data/mdps")

membrane_sel = "resname POCL TOCL MLCL CL10 CL01 POCL CL02 CL11 CL12 CL21 CL22"
po4_sel = " name PO41 PO42 GLC "