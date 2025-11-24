import os
import re
import matplotlib.pyplot as plt

# Set the input and output directories
input_dir = '/home/gg24/pythia/Pythia/experiments/experiments_ucb_5000_0.01'
output_dir = '/home/gg24/pythia/Pythia/experiments/plots_ucb_5000_0.01'
my_color = 'red'
my_suffix = 'UCB'
# input_dir = '/home/gg24/pythia/Pythia/experiments/experiments_avg_rew_graph'
# output_dir = '/home/gg24/pythia/Pythia/experiments/experiments_avg_rew_plots'
# my_color = 'blue'
#my_suffix = 'Constant_Exp'
# Loop through all the files in the input directory
for filename in os.listdir(input_dir):
    if filename.endswith('.out'):
        # Open the file and read its contents
        with open(os.path.join(input_dir, filename), 'r') as f:
            lines = f.readlines()

        # Find the line that starts with "Vector of configurations in time:"
        start_line = None
        for i, line in enumerate(lines):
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

            # Plot the x,y values
            fig, ax = plt.subplots()
            ax.step([x[0] for x in xy_values], [x[1] for x in xy_values], color=my_color, linewidth=1.5)
            ax.set_xlabel('Time in cycles (10^8)', fontsize=14, color='black')
            ax.set_ylabel('Config', fontsize=14, color='black')
            ax.set_title(filename.replace("_power7_opt.out","") + " " + my_suffix, fontsize=18, color='black', pad=15)
            ax.grid(True, color='gray', linestyle='--', linewidth=0.5)
            fig.set_size_inches(8, 6)
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            # Save the plot to a file with the same name as the input file but with the suffix .png
            output_filename = os.path.splitext(filename)[0] + '.png'
            output_path = os.path.join(output_dir, output_filename)
            plt.savefig(output_path)
            plt.close()
