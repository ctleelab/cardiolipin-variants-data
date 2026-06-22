
from pathlib import Path

simulations = [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8
]

system_compositions = {
    1: {
        "CL10": 18,
        "CL11": 2,
        "TOCL": 79,
        "MLCL": 1,
    },
    2: {
        "CL10": 23,
        "CL11": 20,
        "TOCL": 56,
        "MLCL": 1,
    },
    3: {
        "CL10": 25,
        "CL11": 4,
        "TOCL": 51,
        "MLCL": 20,
    },
    4: {
        "CL10": 13,
        "CL11": 53,
        "TOCL": 4,
        "MLCL": 30,
    },
    5: {
        "CL10": 100,
    },
    6: {
        "CL11": 100,
    },
    7: {
        "TOCL": 100,
    },
    8: {
        "MLCL": 100,
    },
}

scratch_path = Path("/scratch/csarto/kai_CLv/systems/")
sim_path = Path("/data/csarto/kai_CLv/systems")

membrane_sel = "resname CL10 CL11 TOCL MLCL"
lipid_names = {"CL10", "CL11", "TOCL", "MLCL"}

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

