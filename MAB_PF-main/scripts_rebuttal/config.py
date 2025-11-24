#TODO: Add check in number of active jobs.


from subprocess import PIPE, run, Popen
import pathlib

def out(command):
    result = run(command, stdout=PIPE, stderr=PIPE, universal_newlines=True, shell=True)
    return result.stdout


def nonblocking_out(command):
    result = Popen(command, stdout=PIPE, stderr=PIPE, universal_newlines=True, shell=True)
    return result.stdout



TRACE_HOME = "~/CS683-Project/MAB_PF-main/traces"
CHAMPSIM_BIN = "~/CS683-Project/MAB_PF-main/bin/champsim"
RUN_DIR = "~/CS683-Project/MAB_PF-main/runs_reb/single_core"
BASE_INIS_DIR = "~/CS683-Project/MAB_PF-main/config"

# TODO: COMMON_JOB_ARGS = 
COMMON_JOB_ARGS = ""



bench_spec_tune = [  
    dict(
        name = '403.gcc-16B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '403.gcc-16B.champsimtrace.xz',
    ),
    dict(
        name = '410.bwaves-1963B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '410.bwaves-1963B.champsimtrace.xz',
    ),

    dict(
        name = '445.gobmk-36B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '445.gobmk-36B.champsimtrace.xz',
    ),

    dict(
        name = '462.libquantum-714B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '462.libquantum-714B.champsimtrace.xz',
    ),

    dict(
        name = '473.astar-359B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '473.astar-359B.champsimtrace.xz',
    ),
    
    dict(
        name = '481.wrf-816B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '481.wrf-816B.champsimtrace.xz',
    ),

    dict(
        name = '483.xalancbmk-127B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '483.xalancbmk-127B.champsimtrace.xz',
    ),

    dict(
        name = '602.gcc_s-734B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '602.gcc_s-734B.champsimtrace.xz',
    ),

    dict(
        name = '605.mcf_s-994B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '605.mcf_s-994B.champsimtrace.xz',
    ),
    
    dict(
        name = '607.cactuBSSN_s-2421B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '607.cactuBSSN_s-2421B.champsimtrace.xz',
    ),

    dict(
        name = '620.omnetpp_s-141B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '620.omnetpp_s-141B.champsimtrace.xz',
    ),

    dict(
        name = '621.wrf_s-8065B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '621.wrf_s-8065B.champsimtrace.xz',
    ),

    dict(
        name = '623.xalancbmk_s-592B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '623.xalancbmk_s-592B.champsimtrace.xz',
    ),

    dict(
        name = '627.cam4_s-573B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '627.cam4_s-573B.champsimtrace.xz',
    ),

    dict(
        name = '628.pop2_s-17B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '628.pop2_s-17B.champsimtrace.xz',
    ),

    dict(
        name = '649.fotonik3d_s-10881B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '649.fotonik3d_s-10881B.champsimtrace.xz',
    ),

    dict(
        name = '654.roms_s-293B',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = '654.roms_s-293B.champsimtrace.xz',
    ),

]

bench_gap = [
    dict(
        name = 'bc-5',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = 'bc-5.trace.gz',
    ),

    dict(
        name = 'bfs-3',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = 'bfs-3.trace.gz',
    ),

    dict(
        name = 'bfs-8',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = 'bfs-8.trace.gz',
    ),

    dict(
        name = 'bfs-14',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = 'bfs-14.trace.gz',
    ),

    dict(
        name = 'cc-5',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = 'cc-5.trace.gz',
    ),

    dict(
        name = 'cc-6',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = 'cc-6.trace.gz',
    ),

    dict(
        name = 'pr-3',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = 'pr-3.trace.gz',
    ),

    dict(
        name = 'sssp-5',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = 'sssp-5.trace.gz',
    ),

    dict(
        name = 'sssp-14',
        bench_args = '--warmup_instructions=0 --simulation_instructions=25000000 ',
        trace_name = 'sssp-14.trace.gz',
    ),
]

all_benchmarks = [[bench_spec_tune,"spec"], [bench_gap,"gap"]]

jobs=[
    dict(
        name = 'D_UCB4C_LAT500',
        pf_type = 'power7_opt',
        ini_args = '',
        base_ini = BASE_INIS_DIR + '/d_ucb4C_lat.ini'
    ),
    dict(
        name = 'Pythia',
        pf_type = 'scooby',
        ini_args = '',
        base_ini = BASE_INIS_DIR + '/pythia.ini'
    ),

    dict(
        name = 'MLOP',
        pf_type = 'mlop',
        ini_args = '',
        base_ini = BASE_INIS_DIR + '/mlop.ini'
    ),

    dict(
        name = 'Bingo',
        pf_type = 'bingo',
        ini_args = '',
        base_ini = BASE_INIS_DIR + '/bingo.ini'
    ),

    dict(
        name = 'D_UCB',
        pf_type = 'power7_opt',
        ini_args = '',
        base_ini = BASE_INIS_DIR + '/d_ucb.ini'
    ),

    dict(
        name = 'UCB',
        pf_type = 'power7_opt',
        ini_args = '',
        base_ini = BASE_INIS_DIR + '/ucb.ini'
    ),

    dict(
        name = 'eGREEDY',
        pf_type = 'power7_opt',
        ini_args = '',
        base_ini = BASE_INIS_DIR + '/e_greedy.ini'
    ),

    dict(
        name = 'NoPref',
        pf_type = 'nopref',
        ini_args = '',
        base_ini = BASE_INIS_DIR + '/nopref.ini'
    ),
]