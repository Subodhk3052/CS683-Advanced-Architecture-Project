import argparse
import csv
from math import exp, log

def geomean(lst):
    # Calculate the geometric mean of a list of numbers
    return exp(sum(log(x) for x in lst) / len(lst))

# Parse command line arguments
parser = argparse.ArgumentParser(description='Compute geomean of columns in a CSV file')
parser.add_argument('input_file', type=str, help='path to input CSV file')
args = parser.parse_args()

# Read the CSV file into a list of lists
with open(args.input_file, 'r') as f:
    reader = csv.reader(f)
    data = [list(map(float, row)) for row in reader]

# Normalize all columns to the first column
for i in range(len(data)):
    norm_factor = data[i][0]
    for j in range(len(data[i])):
        data[i][j] /= norm_factor

# Compute the geomean of each column separately
num_cols = len(data[0])
geomeans = []
for j in range(1, num_cols):
    col_data = [row[j] for row in data]
    geomeans.append(geomean(col_data))

# Print the results
for j, geomean_value in enumerate(geomeans):
    print(f"The geomean of column {j+1} is {geomean_value}")
