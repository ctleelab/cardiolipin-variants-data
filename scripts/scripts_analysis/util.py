
from pathlib import Path

simulations = [
    # 1,
    # 2,
    # 3,
    # 4,
    # 5,
    # 6,
    7,
    8,
    9,
    # 10,
    # 11,
    # 12,
    # 13,
    # 14,
    # 15
]

system_compositions = {
    1: {
        "CL10": 18,
        "CL11": 2,
        "TOCL": 79,
        "MLCL": 1
    },
    2: {
        "CL10": 23,
        "CL11": 20,
        "TOCL": 56,
        "MLCL": 1
    },
    3: {
        "CL10": 25,
        "CL11": 4,
        "TOCL": 51,
        "MLCL": 15,
        "MLC1": 5
    },
    4: {
        "CL10": 13,
        "CL11": 53,
        "TOCL": 4,
        "MLCL": 1,
        "MLC1": 20,
        "MLC2": 9
    },
    5: {
        "CL10": 100
    },
    6: {
        "CL11": 100
    },
    7: {
        "TOCL": 100
    },
    8: {
        "MLCL": 100
    },
    9: {
        "POCL": 100
    },
    10: {
        "MLC1": 100,
    },
    11: {
        "MLC2": 100,
    },
    12: {
        "CL10": 18,
        "POCL": 2,
        "TOCL": 79,
        "MLCL": 1
    },
    13: {
        "CL10": 23,
        "POCL": 20,
        "TOCL": 56,
        "MLCL": 1
    },
    14: {
        "CL10": 25,
        "POCL": 4,
        "TOCL": 51,
        "MLCL": 15,
        "MLC1": 5
    },
    15: {
        "CL10": 13,
        "POCL": 53,
        "TOCL": 4,
        "MLCL": 1,
        "MLC1": 20,
        "MLC2": 9
    }
}

scratch_path = Path("/home/csarto/scratch/CLv/systems/")
sim_path = Path("/home/casakurai/data/CDL-force-field-validation/systems/Martini3")
analysis_path = Path("/home/casakurai/data/CDL-force-field-validation/systems/JCB_2026_simulations")
mdp_path = Path("/home/csarto/scratch/Repos/cardiolipin-variants-data/mdps_310/")

membrane_sel = "resname  TOCL MLCL POCL MLC1"
lipid_names = { "TOCL", "MLCL", "POCL", "MLC1"}
phosphates_sel = "name PO41 PO42 GLC" # Consider calling this headgroups as it accounts for phosphates and GLC from Cardiolipin

def count_residues(u):
    count_dict = {}
    for residue in u.residues:
        if residue.resname == "ION":
            name = residue.atoms[0].name
            if name not in count_dict:
                count_dict[name] = 1
            else:
                count_dict[name] += 1
        else:
            if residue.resname not in count_dict:
                count_dict[residue.resname] = 1
            else:
                count_dict[residue.resname] += 1
    return count_dict

def system_report(u):
    count_dict = {}
    for residue in u.residues:
        if residue.resname not in count_dict:
            count_dict[residue.resname] = 1
        else:
            count_dict[residue.resname] += 1
    print(f"\tComposition: {count_dict}")
    assert u.atoms.total_charge() == 0
    print(f"\t     charge: {u.atoms.total_charge()}")
    print(f"\t  num atoms: {len(u.atoms)}")
    print(f"\t dimensions: {u.dimensions[0:3]/10} nm")
    print()
    return count_dict
