import config
from pathlib import Path
from itertools import combinations
from itertools import combinations_with_replacement
import logging
from time import sleep
import sys,os,re

def get_job_name (job,benchmark):
    return  f"{job['name']}---{benchmark['name']}"

def get_job_folder (job,benchmark,prefix):
    out_folder = f"{config.RUN_DIR_BW}/{prefix}/{benchmark['name']}/{job['name']}"
    return out_folder

def reformat_trace_name(trace_name, trace_home):
    subtraces = trace_name.split()
    reformatted_subtraces = [f'{trace_home}/{subtrace}' for subtrace in subtraces]
    return ' '.join(reformatted_subtraces)

def make_champsim_command (job,benchmark,out_folder,bandwidth):

    os.system(f"cp {job['base_ini']} {out_folder}/config.ini")
    os.system(f"echo \"{job['ini_args']}\" >> {out_folder}/config.ini")

    cmd  = f"{config.CHAMPSIM_BIN} "
    #Simulation instructions
    cmd += benchmark['bench_args']
    if(job['pf_type'] != "nopref"):
        cmd += f"--l2c_prefetcher_types={job['pf_type']} "
    cmd += f"--config={out_folder}/config.ini "
    cmd += f"--dram_io_freq={bandwidth} "
    cmd += f"{config.COMMON_JOB_ARGS} "
    cmd += f"-traces {reformat_trace_name(benchmark['trace_name'],config.TRACE_HOME)} "
    return cmd


def run_condor(cmd, job_name, out_folder):
    
    Path(os.path.dirname(out_folder)).mkdir(parents=True, exist_ok=True)
    os.system(f"echo \"#!/usr/bin/bash\" > {out_folder}/exec.sh")
    os.system(f"echo \"{cmd} > {out_folder}/log.out 2>&1\" >> {out_folder}/exec.sh")
    os.system(f"chmod +x {out_folder}/exec.sh")
    os.system(f"cp /home/gg24/condor_job_template.submit {out_folder}/condor_job.submit")
    os.system(f"echo \"Request_memory = 1GB\" >> {out_folder}/condor_job.submit")
    os.system(f"echo \"Executable = {out_folder}/exec.sh\" >> {out_folder}/condor_job.submit")
    os.system(f"echo \"Output = {out_folder}/condor.out\" >> {out_folder}/condor_job.submit")
    os.system(f"echo \"Log = {out_folder}/condor.log\" >> {out_folder}/condor_job.submit")
    os.system(f"echo \"Log = {out_folder}/condor.err\" >> {out_folder}/condor_job.submit")
    os.system(f"echo \"Queue\" >> {out_folder}/condor_job.submit")
    os.system(f"condor_submit {out_folder}/condor_job.submit")
    os.system(f"echo \"Submitted {job_name} for condor execution.\"")


num=0
bandwidth_array = ["150","600","9600"]
for bandwidth in bandwidth_array:
    print("Now submitting experiments for bandwidth: " + bandwidth)
    for job in config.jobs:
        for bench_group in config.all_benchmarks:
            for benchmark in bench_group[0]:

                out_folder = get_job_folder(job, benchmark,bandwidth+"/"+bench_group[1])
                job_name = get_job_name(job,benchmark)
                
                err_file_path = out_folder + "/log.out"
                rerun = True
                if os.path.isfile(err_file_path):
                    err_file = open(err_file_path, "r")
                    for line in err_file:
                        if re.search("Core_0_IPC", line):
                            rerun = False

                num_jobs = config.out("condor_q | awk -F 'Total for gg24: ' '/Total for gg24: / {print $2+0; exit}'")

                while int(num_jobs) > 10000:
                    sleep(60)
                    num_jobs = config.out("condor_q | awk -F 'Total for gg24: ' '/Total for gg24: / {print $2+0; exit}'")

                if rerun:
                    # if (num % 90 == 0) and (num != 0):
                    #     sleep(240)
                    os.system(f"mkdir -p {out_folder}")
                    champsim_cmd = make_champsim_command(job,benchmark,out_folder,bandwidth)
                    run_condor(champsim_cmd,job_name,out_folder)
                    num = num+1
                    sleep(0.2)
                    print (job_name)
print(num)
