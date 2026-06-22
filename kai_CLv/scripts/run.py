from tqdm.contrib.concurrent import process_map
import os
import subprocess
from pathlib import Path
import multiprocessing

def _minimization(args):
    target_dir = args
    os.chdir(target_dir)

    p = subprocess.run(
        "/scratch/csarto/work/cardiolipin-variants-data/kai_CLv/scripts/minimize.sh",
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
    sim = target_dir.stem
    simnum = sim.removesuffix('_small')
    print(sim, simnum)
    pid = int(multiprocessing.current_process().name[-1]) % 7

    print(target_dir, pid)

    subprocess.run(
        f"/scratch/csarto/work/cardiolipin-variants-data/kai_CLv/scripts/equilibrate.sh {pid}",
        shell=True,
        check=True,
        capture_output=True,
    )

def _production(args):
    target_dir = args
    os.chdir(target_dir)
    sim = target_dir.stem
    simnum = sim.removesuffix('_small')
    print(sim, simnum)
    pid = int(multiprocessing.current_process().name[-1]) % 7

    print(target_dir, pid)

    subprocess.run(
        f"/scratch/csarto/work/cardiolipin-variants-data/kai_CLv/scripts/production.sh {pid}",
        shell=True,
        check=True,
        capture_output=True,
    )

if __name__ == "__main__":
    CLv_sims = [1,2,3,4,5,6,7,8]

    jobs = []

    for sim in CLv_sims:
        # print(sim)
        jobs.append((Path(f"/scratch/csarto/kai_CLv/systems/{sim}_small")))
        jobs.append((Path(f"/scratch/csarto/kai_CLv/systems/{sim}")))

#    r = process_map(_minimization, jobs, max_workers=2)
#    r = process_map(_equilibrate, jobs, max_workers=8)
#    r = process_map(_production, jobs, max_workers=8)
