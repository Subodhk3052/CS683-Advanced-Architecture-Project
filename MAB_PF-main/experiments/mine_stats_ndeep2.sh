#!/bin/bash

# Path to first folder
#folder1="/home/gg24/pythia/Pythia/experiments/experiments_default"
folder1="/home/gg24/pythia/Bandits_PF/experiments/exp_ndeep2_rollup/exp_ucb_$1_$2"
# Path to second folder
folder2="/home/gg24/pythia/Bandits_PF/experiments/exp_ucb_1000_0.1"
declare output="/home/gg24/pythia/Bandits_PF/experiments/exp_ndeep2_rollup/exp_ucb_$1_$2/000_total.txt"
echo "Benchmark, RAB, UCB" > $output
# Loop over files in folder1
for file1 in "$folder1"/*
do
    # Get the filename without the path
    filename=$(basename "$file1")

    # Construct the path to the corresponding file in folder2
    file2="$folder2/$filename"

    # Check if the file exists in folder2
    if [ -e "$file2" ]
    then
        # #echo "Found corresponding file for $file1: $file2"
        # # Do whatever you need to do with the two files
        # rab_val=$(grep -oP 'Core_0_IPC \K[0-9]+\.[0-9]+' $file2)
        # ucb_val=$(grep -oP 'Core_0_IPC \K[0-9]+\.[0-9]+' $file1)
        # transitions=$(grep -oP 'power7.mode.exploit_to_explore \K[0-9]+' $file1)
        # echo "$filename, $rab_val, $ucb_val, $transitions" >> $output
        # #echo "$rab_val" >> $output

        val=$(grep -oP 'Core_0_IPC \K[0-9]+\.[0-9]+' $file1)
        echo "$val" >> $output
        #echo -n "\"${filename%"_power7_opt.out"}\"," >> $output
        #echo "${filename%"_power7_opt.out"}" >> $output
    else
        #echo $file1
        val=$(grep -oP 'Core_0_IPC \K[0-9]+\.[0-9]+' $file1)
        echo "$val" >> $output
    fi
done
