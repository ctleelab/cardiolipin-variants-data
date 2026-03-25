from tqdm.contrib.concurrent import process_map
import os
import subprocess
from pathlib import Path
import multiprocessing
import util

def _minimization(args):
    target_dir = args
    os.chdir(target_dir)

    p = subprocess.run(
        "/scratch/csarto/Repos/cardiolipin-variants-data/scripts/scripts_run/minimize.sh",
        shell=True,
        capture_output=True,
    )

    if p.returncode != 0:
        print("ERROR", target_dir, "returned (minimization)", p.returncode)
        with open("min.err", "wb") as fd:
            fd.write(p.stderr)


def _equilibrate(args):
    target_dir = args
    os.chdir(target_dir)
    pid = int(multiprocessing.current_process().name[-1]) % 7
    print(sim, pid)

    print(target_dir, pid)

    subprocess.run(
        f"/scratch/csarto/Repos/cardiolipin-variants-data/scripts/scripts_run/equilibrate.sh {pid}",
        shell=True,
        check=True,
        capture_output=True
    )

def _production_small(args):
    target_dir = args
    os.chdir(target_dir)
    pid = int(multiprocessing.current_process().name[-1]) % 7
    print(target_dir, pid)

    subprocess.run(
        f"/scratch/csarto/Repos/cardiolipin-variants-data/scripts/scripts_run/production_small.sh {pid}",
        shell=True,
        check=True,
        capture_output=True,
    )


if __name__ == "__main__":
    CLv_sims = util.system_compositions

    jobs = []

    for sim in CLv_sims:
        jobs.append((Path(f"/scratch/csarto/CLv/systems/{sim}_small")))
        

    r = process_map(_minimization, jobs, max_workers=7)
    r = process_map(_equilibrate, jobs, max_workers=7)
    r = process_map(_production_small, jobs, max_workers=7)
