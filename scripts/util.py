
from pathlib import Path


simulations = [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
]

system_compositions = {
    1: {
        "CDL2": 100,
    },
    2: {
        "MLCL4": 100,
    },
    3: {
        "SCL1": 100,
    },
    4: {
        "SCL2": 100,
    },
    5: {
        "SCL3": 100,
    },
    6: {
        "SCL4": 100,
    },
    7: {
        "SCL12": 100,
    },
}

sim_path = Path("/scratch/kvenkatr/")
membrane_sel = "resname CDL2 MLCL4 SCL1 SCL2 SCL3 SCL4 SCL12"