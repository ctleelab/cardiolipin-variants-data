"""
Create a new index file (index_po4.ndx) that contains all original groups
plus a new 'Phosphates' group with PO41 and PO42 beads from cardiolipin.
"""

import subprocess
from pathlib import Path

# ---- PATHS ----
# Change sim number as needed
sims = [1]

path = Path("/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts")

for sim in sims:
    sim = str(sim)
    source_dir = path / sim

    gro = source_dir / "TLCL_prod1.gro"
    ndx_out = source_dir / "index_po4.ndx"

    print(f"\nProcessing simulation {sim}...")
    print(f"  Input:  {gro}")
    print(f"  Output: {ndx_out}")

    # ---- Create index file with all original groups + Phosphates ----
    # Commands sent to make_ndx:
    #   a PO41 PO42  → select all PO41 and PO42 atoms (cardiolipin has 2 PO4 beads)
    #   name 5 Phosphates → name the new group "Phosphates" (group number may vary)
    #   q → save and quit
    cmd = f'printf "a PO41 PO42\\nname 5 Phosphates\\nq\\n" | gmx make_ndx -f {gro} -o {ndx_out}'
    subprocess.run(cmd, shell=True, check=True)

    print(f"  index_po4.ndx created!")

    # ---- Verify the groups inside the new index file ----
    verify_cmd = f"grep '\\[' {ndx_out}"
    result = subprocess.run(verify_cmd, shell=True, capture_output=True, text=True)
    print(f"\n  Groups in index_po4.ndx:")
    print(result.stdout)

print("\nDone! All index files created.")