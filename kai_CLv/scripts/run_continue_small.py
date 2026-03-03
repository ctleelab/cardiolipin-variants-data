from tqdm.contrib.concurrent import process_map
import os
import subprocess
from pathlib import Path
import multiprocessing

def _production(args):
    target_dir = args
    os.chdir(target_dir)
    pid = int(multiprocessing.current_process().name[-1]) % 4
    print(target_dir, pid)

    subprocess.run(
        f"/scratch/csarto/Repos/cardiolipin-variants-data/kai_CLv/scripts/production_small_continue.sh {pid}",
        shell=True,
        check=True,
        capture_output=True,
    )

if __name__ == "__main__":
   
    CLv_sims = [9, 10, 11, 12, 13, 14, 15]

    jobs = []

    for sim in CLv_sims:
        jobs.append((Path(f"/scratch/csarto/kai_CLv/systems/{sim}_small")))

    r = process_map(_production, jobs, max_workers=4)
