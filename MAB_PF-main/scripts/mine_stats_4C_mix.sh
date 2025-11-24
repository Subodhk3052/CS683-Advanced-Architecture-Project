#!/bin/bash
declare exp_dir=/home/gg24/pythia/Bandits_PF/runs/4_core


#declare -a job_names=("NoPref" "Pythia" "D_UCB" "D_UCB_1000_0.1_0.99" "D_UCB_1000_0.5_0.99" "D_UCB_1000_0.2_0.999" "D_UCB_1000_0.5_0.999")
#declare -a job_names=("Bingo")
# declare -a job_names=("Pythia" "D_UCB" "D_UCB_5000_0.04_0.999" "D_UCB_5000_0.1_0.999" "D_UCB_5000_0.2_0.999" "D_UCB_10000_0.04_0.999" "D_UCB_10000_0.1_0.999")
#declare -a job_names=("Pythia" "D_UCB" "D_UCB_1000_0.02_0.999_TC2000000" "D_UCB_1000_0.04_0.999_TC1000000" "D_UCB_1000_0.01_0.999_TC1000000" "D_UCB_1000_0.04_0.999_TC500000" "D_UCB_1000_0.02_0.999_TC500000" "D_UCB_TC_1000_0.01_0.999_TC500000" "D_UCB_1000_0.02_0.999_TC250000" "D_UCB_1000_0.04_0.999_TC100000" "D_UCB_TC_1000_0.01_0.999_TC100000")
# declare -a job_names=("Pythia" "D_UCB" "D_UCB_1000_0.04_0.999_TC100000" "D_UCB_1000_0.04_0.999_TC100000_1E" "D_UCB_1000_0.01_0.999_TC100000_1E" "D_UCB_1000_0.04_0.999_TC200000_1E" "D_UCB_1000_0.01_0.999_TC200000_1E" "D_UCB_1000_0.04_0.999_12E" "D_UCB_1000_0.04_0.999_12E_2R" "D_UCB_1000_0.04_0.999_12E_6R")
#declare -a job_names=("Pythia" "D_UCB" "D_UCB_1000_0.04_0.999_TC1000000" "D_UCB_1000_0.04_0.999_TC500000" "D_UCB_1000_0.02_0.999_TC500000")
# declare -a job_names=("Pythia" "D_UCB" "D_UCB_1000_0.04_0.999_12E" "D_UCB_1000_0.04_0.999_12E_2R" "D_UCB_1000_0.04_0.999_12E_6R")
declare -a job_names=("Pythia" "D_UCB" "D_UCB_1000_0.04_0.999_RandomRR_0.05" "D_UCB_1000_0.04_0.999_RandomRR_0.02" "D_UCB_1000_0.04_0.999_RandomRR_0.01" "D_UCB_1000_0.04_0.999_RandomRR_0.005" "D_UCB_1000_0.04_0.999_RandomRR_0.002" "D_UCB_1000_0.04_0.999_RandomRR_0.001" "D_UCB_1000_0.04_0.999_RandomRR_0.0002" "D_UCB_1000_0.04_0.999_RandomRR_0.0005" "D_UCB_1000_0.01_0.999_RandomRR_0.002")
declare -a benchmark_groups=("bench_mix")



for benchmark_group in ${benchmark_groups[@]}; do
    declare out=mined_stats/$benchmark_group/out.txt
    declare csv_out=mined_stats/$benchmark_group/all_ipc.csv
    mkdir -p mined_stats/$benchmark_group
    echo -n "Benchmark" > $out
    for job_name in ${job_names[@]}; do
        echo -n " $job_name" >> $out
    done
    echo "" >> $out
    echo -n "" > $csv_out
    for dir in $(find $exp_dir/$benchmark_group -mindepth 1 -maxdepth 1 -type d); do
        benchmark=$(basename "$dir")
        echo -n "$benchmark " >> $out
        # for subdir in $(find $dir -mindepth 1 -maxdepth 1 -type d | sort); do
        for job_name in ${job_names[@]}; do
            subdir=$dir/$job_name

            # Look for the stats.txt file
            stats_file="$subdir/log.out"
            if [ -f "$stats_file" ]; then

                cp "$stats_file" "$stats_file.bak"

                # Remove non-ASCII characters using the tr command and save the result to a new file
                tr -cd '\11\12\15\40-\176' < "$stats_file.bak" > "$stats_file"

                # Remove the backup file
                rm "$stats_file.bak"
                
                # Find the floating point number after "system.switch_cpus.ipc_total"
                ipc_total0=$(grep "Core_0_IPC" $stats_file | awk '{print $2}')
                ipc_total1=$(grep "Core_1_IPC" $stats_file | awk '{print $2}')
                ipc_total2=$(grep "Core_2_IPC" $stats_file | awk '{print $2}')
                ipc_total3=$(grep "Core_3_IPC" $stats_file | awk '{print $2}')

                ipc_total=$(echo "$ipc_total0 + $ipc_total1 + $ipc_total2 + $ipc_total3" | bc)
    
                if [ -z "$ipc_total" ]; then
                    #echo "ERROR: could not find ipc_total in file $stats_file"
                    echo -n "0.0 " >> $out
                    echo -n "0.0," >> $csv_out
                else
                    #echo "$ipc_total"
                    policy=$(basename "$subdir")
                    #echo -n "$policy:$ipc_total " >> $out
                    echo -n "$ipc_total " >> $out
                    echo -n "$ipc_total," >> $csv_out
                fi
            else
                #echo "ERROR: could not find file $stats_file"
                echo -n "0.0 " >> $out
                echo -n "0.0," >> $csv_out
            fi
        done
        truncate -s -1 $csv_out
        echo "" >> $csv_out
        echo "" >> $out

    done

    # Read the input file and store each column in a separate array
    num_cols=$(head -n 1 $out | awk '{print NF}')
    for (( i=1; i<=num_cols; i++ )); do
        arr_col[$i]={$(awk -v col=$i '{print $col}' $out)}
    done

    # Write each column to a separate output file
    for (( i=1; i<=num_cols; i++ )); do
        printf "%s\n" "${arr_col[$i]}" > "mined_stats/$benchmark_group/out$i.txt"
    done
done






