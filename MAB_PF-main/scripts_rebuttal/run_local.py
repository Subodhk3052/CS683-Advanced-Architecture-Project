import os
import sys
import re
import subprocess
from time import sleep
from pathlib import Path
import config


def get_job_name(job, benchmark):
    return f"{job['name']}---{benchmark['name']}"


def get_job_folder(job, benchmark, prefix):
    out_folder = f"{config.RUN_DIR}/{prefix}/{benchmark['name']}/{job['name']}"
    return os.path.expanduser(out_folder)


def reformat_trace_name(trace_name, trace_home):
    trace_home = os.path.expanduser(trace_home)
    subtraces = trace_name.split()
    return ' '.join([f"{trace_home}/{t}" for t in subtraces])


def make_champsim_command(job, benchmark, out_folder):
    out_folder = os.path.expanduser(out_folder)

    # Copy INI
    base_ini = os.path.expanduser(job["base_ini"])
    config_ini = f"{out_folder}/config.ini"

    os.system(f"cp {base_ini} {config_ini}")
    if job["ini_args"]:
        os.system(f"echo \"{job['ini_args']}\" >> {config_ini}")

    # Build ChampSim command
    cmd = ""

    cmd += f"{os.path.expanduser(config.CHAMPSIM_BIN)} "

    # Benchmark args
    cmd += benchmark["bench_args"]

    # Prefetcher
    if job["pf_type"] != "nopref":
        cmd += f"--l2c_prefetcher_types={job['pf_type']} "

    # INI file
    cmd += f"--config={config_ini} "

    # Common arguments
    cmd += f"{config.COMMON_JOB_ARGS} "

    # Trace file(s)
    trace = reformat_trace_name(benchmark["trace_name"], config.TRACE_HOME)
    cmd += f"-traces {trace} "

    return cmd


def run_local(cmd, out_folder):
    out_folder = os.path.expanduser(out_folder)

    log_file = f"{out_folder}/log.out"
    err_file = f"{out_folder}/log.err"

    with open(log_file, "w") as log, open(err_file, "w") as err:
        subprocess.run(cmd, shell=True, stdout=log, stderr=err)

    if os.path.getsize(err_file) > 0:
        print("\n!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        print(f"Errors logged to {err_file}!!!")
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!\n")

if __name__ == "__main__":
    num = 0

    for job in config.jobs:

        # Change as per your need
        if (job['name'] != 'UCB' and job['name'] != 'eGREEDY'):
            continue

        for bench_group in config.all_benchmarks:
            for benchmark in bench_group[0]:

                out_folder = get_job_folder(job, benchmark, bench_group[1])
                job_name = get_job_name(job, benchmark)

                # Skip if result already present
                log_path = f"{out_folder}/log.out"
                rerun = True

                if os.path.isfile(log_path):
                    with open(log_path, "r") as f:
                        for line in f:
                            if "Core_0_IPC" in line:
                                rerun = False
                                break

                if rerun:
                    Path(out_folder).mkdir(parents=True, exist_ok=True)

                    cmd = make_champsim_command(job, benchmark, out_folder)
                    print(f"Running: {job_name}")
                    print(f"CMD: {cmd}")

                    run_local(cmd, out_folder)
                    num += 1
                    sleep(0.1)

    print(f"Total local runs executed: {num}")
