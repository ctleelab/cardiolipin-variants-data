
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
        "CDL": 100,
    },
    2: {
        "MCL": 100,
    },
    3: {
        "SCLc1": 100,
    },
    4: {
        "SCLc3": 100,
    },
    5: {
        "SCLc13": 100,
    },
    6: {
        "SCLc123": 100,
    },
    7: {
        "SCLc1234": 100,
    },
}

sim_path = Path("/scratch/casakurai/cardiolipin-variants-project/cardiolipin-variants-data/systems")
membrane_sel = "resname CDL MCL SCLc1 SCLc3 SCLc13 SCL123 SCLc1234"