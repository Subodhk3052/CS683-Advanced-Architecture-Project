import csv

# Open the input file
with open('artifact_traces.csv') as f:
    reader = csv.reader(f)
    # Open the output file
    with open('../experiments/ALL_SPEC.tlist', 'w') as outfile:
        # Loop through each row in the input file
        for row in reader:
            # Extract the value from the row
            value = row[0]
            # Write the output to the file
            outfile.write(f'NAME={value}\nTRACE=$(TRACE_HOME)/{value}\nKNOBS=\n\n')
