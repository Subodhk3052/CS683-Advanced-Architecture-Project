import os
import re

# Define the directory to search in
directory = "/home/gg24/pythia/Bandits_PF/runs/single_core/spec"

# Define the string to search for
search_string = "scooby_action_30_deg_dist"
search_pattern = r"scooby_action_\d+_deg_dist*"

skip_dirs = ["445.gobmk-30B","445.gobmk-36B","627.cam4_s-573B","623.xalancbmk_s-592B","605.mcf_s-994B","620.omnetpp_s-874B","620.omnetpp_s-141B"]
#Pythia and default same performance.
skip_dirs.append("481.wrf-1254B")
skip_dirs.append("602.gcc_s-1850B")
skip_dirs.append("602.gcc_s-734B")

# Define a dictionary to store the matrix values
matrix_dict = {}
all_top_1 = []
all_top_2 = []
# Traverse over all the files in the directory
for root, dirs, files in sorted(os.walk(directory)):
    for subdir in sorted(dirs):
        if subdir == "Pythia":
            found = False
            pythia_directory = os.path.join(root, subdir)
            for subroot, subdirs, subfiles in sorted(os.walk(pythia_directory)):
                for file in sorted(subfiles):
                    if file.endswith("log.out"):
                        # Open the file
                        with open(os.path.join(root,os.path.join(subdir, file)), "r") as f:
                            skip_it = False
                            for skip_dir in skip_dirs:
                                if skip_dir in f.name:
                                    skip_it = True
                                    break
                            if skip_it:
                                continue
                            # Loop over each line in the file
                            for line in f:
                                # If the line begins with the search string
                                if re.match(search_pattern, line) and not(found):
                                    found = True
                                    # Get the next 14 lines
                                    matrix_lines = [line.strip()]
                                    for i in range(14):
                                        matrix_lines.append(next(f).strip())
                                    # Parse the matrix values and store them in the dictionary
                                    for matrix_line in matrix_lines:
                                        matrix_values = matrix_line.split()[1:]
                                        matrix_values = matrix_values[0].split(",")
                                        matrix_values.pop()
                                        for i, value in enumerate(matrix_values):
                                            if i not in matrix_dict:
                                                matrix_dict[i] = []
                                            matrix_dict[i].append(float(value))
                                    # Normalize the matrix values and print the largest 2
                                    mtx_sum = 0
                                    for i in range(16):
                                        mtx_sum += sum(matrix_dict[i])
                                    for i in range(16):
                                        for j, value in enumerate(matrix_dict[i]):
                                            matrix_dict[i][j] = value / mtx_sum
                                    matrix = []
                                    for i in range(16):
                                        matrix.extend(matrix_dict[i])
                                    largest_values = sorted(matrix, reverse=True)[:2]
                                    string = file
                                    substring = ""
                                    #print("\""+string[:string.find(substring)] + string[string.find(substring)+len(substring):]+"\"",end=",")
                                    all_top_1.append(largest_values[0])
                                    all_top_2.append(largest_values[1])
                                    #+ "," + str(largest_values[1]))
                                    #print("Largest 2 normalized values in column {}: {}".format(i, largest_values))
# Now we need to print the average of the largest_values[0] and largest_values[1] for all benchmarks.
print("Average of top 1: {}".format(sum(all_top_1)/len(all_top_1)))
print("Average of top 2: {}".format(sum(all_top_2)/len(all_top_2)))
print("Printing all top 1:")
for value in all_top_1:
    print(value,end=",\n")
print("Printing all top 2:")
for value in all_top_2:
    print(value,end=",\n")