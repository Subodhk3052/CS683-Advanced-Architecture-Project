import os
import re

# Set the input and output directories
input_dirs = os.listdir("/home/gg24/pythia/Bandits_PF/experiments/exp_ndeep_rollup")
input_dirs_temp1 = [os.path.join("/home/gg24/pythia/Bandits_PF/experiments/exp_ndeep_rollup", filename) for filename in input_dirs]
input_dirs = os.listdir("/home/gg24/pythia/Bandits_PF/experiments/exp_ndeep2_rollup")
input_dirs_temp2 = [os.path.join("/home/gg24/pythia/Bandits_PF/experiments/exp_ndeep2_rollup", filename) for filename in input_dirs]
input_dirs = input_dirs_temp1 + input_dirs_temp2
output_dir = '/home/gg24/pythia/Pythia/experiments/plots_ucb_5000_0.01'
my_color = 'red'
my_suffix = 'UCB'
# input_dir = '/home/gg24/pythia/Pythia/experiments/experiments_avg_rew_graph'
# output_dir = '/home/gg24/pythia/Pythia/experiments/experiments_avg_rew_plots'
# my_color = 'blue'
#my_suffix = 'Constant_Exp'
# Loop through all the files in the input directory
# config_histogram = [0 for i in range(17)]
configs_and_ipc = [[] for i in range(len(input_dirs))]
input_cnt = 0
for input_dir in input_dirs:
    
    for filename in os.listdir(input_dir):
        if filename.endswith('.out'):
            ipc = 0 
            # Open the file and read its contents
            with open(os.path.join(input_dir, filename), 'r') as f:
                lines = f.readlines()

            # Find the line that starts with "Vector of configurations in time:"
            start_line = None
            for i, line in enumerate(lines):
                if line.startswith("Core_0_IPC"):
                    ipc = line.split()[1]

                if line.startswith('Vector of configurations in time:'):
                    start_line = i
                    break

            # If the start line was found, extract the x,y values and plot them
            if start_line is not None:
                # Extract the x,y values from the lines after the start line
                xy_values = []
                for line in lines[start_line+1:]:
                    if line.startswith('Channel_0_RQ_row_buffer_hit'):
                        break
                    xy_values.append([int(x) for x in line.strip().split(',')])
            configs_and_ipc[input_cnt].append([ipc,xy_values[-1][1]])
    input_cnt += 1
#print(configs_and_ipc)
config_names = ["Default","Off","Next_Line","Shallowest","S_Shallowest","Shallow","S_Shallow","S_Medium","Deep","S_Deep","Deeper","S_Deeper","N_Deeper","Deepest","S_Deepest","Deepest_most","S_Deepest_most"]
config_histogram = [0 for i in range(17)]
for benchmark_index in range(len(configs_and_ipc[0])):
    best_config = configs_and_ipc[0][benchmark_index][1]
    best_ipc = configs_and_ipc[0][benchmark_index][0]
    best_bandit = 0
    for bandit_config in range(len(input_dirs)):
        cur_config = configs_and_ipc[bandit_config][benchmark_index][1]
        cur_ipc = configs_and_ipc[bandit_config][benchmark_index][0]
        cur_bandit = bandit_config
        if cur_ipc >= best_ipc:
            best_ipc = cur_ipc
            best_config = cur_config
            best_bandit = cur_bandit

    config_histogram[best_config] += 1
    # print(best_bandit)
for i in range(len(config_histogram)):
    print(config_names[i],config_histogram[i])
#             config_histogram[xy_values[-1][1]] += 1
# print(config_histogram)
