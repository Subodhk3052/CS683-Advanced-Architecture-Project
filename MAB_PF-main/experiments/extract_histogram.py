import os

# Define the directory to search in
directory = "/home/gg24/pythia/Pythia/experiments/experiments_pythia1M"

# Define the string to search for
search_string = "scooby_action_0_deg_dist"


skip_files = ["445.gobmk-30B_scooby.out","445.gobmk-36B_scooby.out","627.cam4_s-573B_scooby.out","623.xalancbmk_s-592B_scooby.out","605.mcf_s-994B_scooby.out","620.omnetpp_s-874B_scooby.out","620.omnetpp_s-141B_scooby.out"]
#Pythia and default same performance.
skip_files.append("481.wrf-1254B_scooby.out")
skip_files.append("602.gcc_s-1850B_scooby.out")
skip_files.append("602.gcc_s-734B_scooby.out")

# Define a dictionary to store the matrix values
matrix_dict = {}

# Traverse over all the files in the directory
for root, dirs, files in sorted(os.walk(directory)):
    for file in sorted(files):
        if file.endswith(".out") and file not in skip_files:
            # Open the file
            with open(os.path.join(root, file), "r") as f:
                # Loop over each line in the file
                for line in f:
                    # If the line begins with the search string
                    if line.startswith(search_string):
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
                        substring = "_scooby.out"
                        #print("\""+string[:string.find(substring)] + string[string.find(substring)+len(substring):]+"\"",end=",")
                        print(str(largest_values[1]))
                        #+ "," + str(largest_values[1]))
                        #print("Largest 2 normalized values in column {}: {}".format(i, largest_values))
