import os
import re
import sys
# Set the input and output directories
#Take the input directory from the command line
input_bench = sys.argv[1]
benchmark = input_bench
input_policy = sys.argv[2]
policy = input_policy
if(input_policy == "Single"):
    input_dir = f"/home/gg24/pythia/Bandits_PF/runs/tune_run/{benchmark}/Explore_Once"
elif(input_policy == "Periodic"):
    input_dir = f"/home/gg24/pythia/Bandits_PF/runs/tune_run/{benchmark}/Explore_Always"
elif(input_policy == "UCB"):
    input_dir = f"/home/gg24/pythia/Bandits_PF/runs/single_core/spec/{benchmark}/UCB"
elif(input_policy == "DUCB"):
    input_dir = f"/home/gg24/pythia/Bandits_PF/runs/single_core/spec/{benchmark}/D_UCB"
else:
    assert False, "Invalid policy name"

output_dir = "/home/gg24/pythia/Bandits_PF/scripts/mined_stats/time_csvs"
os.makedirs(output_dir, exist_ok=True)

# Loop through all the files in the input directory
for filename in os.listdir(input_dir):
    if filename.endswith('.out'):
        # Open the file and read its contents
        with open(os.path.join(input_dir, filename), 'r') as f:
            lines = f.readlines()

        # Find the line that starts with "Vector of configurations in time:"
        start_line = None
        total_cycles = 0
        for i, line in enumerate(lines):
            if line.startswith('Core_0_cycles'):
                total_cycles = int(line.strip().split(' ')[1])
            if line.startswith('Vector of configurations in time:'):
                start_line = i
                break
        
        # If the start line was found, extract the x,y values and plot them
        if start_line is not None:
            # Extract the x,y values from the lines after the start line
            xy_values = []
            xy_values.append([0,0])
            for line in lines[start_line+1:]:
                if line.startswith('Channel_0_RQ_row_buffer_hit'):
                    break
                xy_values.append([int(x) for x in line.strip().split(',')])
            
            xy_values.append([total_cycles,xy_values[-1][1]])

            #Save the values to a csv file.
            with open(os.path.join(output_dir, f'{input_bench}_{input_policy}.csv'), 'w') as f:

                for x, y in xy_values:
                    f.write('{},{}\n'.format(x, y))
