#!/bin/bash


declare -a job_names=("NoPref" "Pythia" "MLOP" "Bingo" "eGREEDY" "UCB" "D_UCB")
#declare -a job_names=("Bingo")
declare -a benchmark_groups=("cloud_rep" "cloud_alt" "parsec_rep" "parsec_alt" "ligra_rep" "ligra_alt" "spec")
declare -a bandwidth_array=("150" "600" "9600")

for bw in ${bandwidth_array[@]}; do
    declare exp_dir=/home/gg24/pythia/Bandits_PF/runs/single_core_bw_sweep/$bw
    for benchmark_group in ${benchmark_groups[@]}; do
        declare out=mined_stats/$bw/$benchmark_group/out.txt
        declare csv_out=mined_stats/$bw/$benchmark_group/all_ipc.csv
        declare config_out=mined_stats/$bw/$benchmark_group/all_config.txt
        mkdir -p mined_stats/$bw/$benchmark_group
        echo -n "Benchmark" > $out
        echo -n "Benchmark" > $config_out
        for job_name in ${job_names[@]}; do
            echo -n " $job_name" >> $out
            echo -n " $job_name" >> $config_out
        done
        echo "" >> $out
        echo "" >> $config_out
        echo -n "" > $csv_out
        for dir in $(find $exp_dir/$benchmark_group -mindepth 1 -maxdepth 1 -type d); do
            benchmark=$(basename "$dir")
            echo -n "$benchmark " >> $out
            echo -n "$benchmark " >> $config_out
            # for subdir in $(find $dir -mindepth 1 -maxdepth 1 -type d | sort); do
            for job_name in ${job_names[@]}; do
                subdir=$dir/$job_name

                # Look for the stats.txt file
                stats_file="$subdir/log.out"
                if [ -f "$stats_file" ]; then

                    # Find the floating point number after "system.switch_cpus.ipc_total"
                    ipc_total=$(grep "Core_0_IPC" $stats_file | awk '{print $2}')
                    num_bandit_intervals=$(grep "power7.called" $stats_file | awk '{print $2}')
    
                    # Print the subdirectory name and the floating point number
                    if [ -z "$num_bandit_intervals" ]; then
                        echo -n "0 " >> $config_out
                    else
                        python3 get_best_config.py $stats_file >> $config_out
                        num_bandit_intervals=$(echo $num_bandit_intervals | awk '{printf "%.0f", $1/1000}')
                        echo -n ",$num_bandit_intervals" >> $config_out
                        echo -n " " >> $config_out
                    fi
                    
                    if [ -z "$ipc_total" ]; then
                        echo "ERROR: could not find ipc_total in file $stats_file"
                        echo -n "0.0 " >> $out
                        echo -n "0.0," >> $csv_out
                    else
                        policy=$(basename "$subdir")
                        #echo -n "$policy:$ipc_total " >> $out
                        echo -n "$ipc_total " >> $out
                        echo -n "$ipc_total," >> $csv_out
                    fi
                fi
            done
            truncate -s -1 $csv_out
            echo "" >> $csv_out
            echo "" >> $config_out
            echo "" >> $out

        done

        # Read the input file and store each column in a separate array
        num_cols=$(head -n 1 $out | awk '{print NF}')
        for (( i=1; i<=num_cols; i++ )); do
            arr_col[$i]={$(awk -v col=$i '{print $col}' $out)}
            config_col[$i]={$(awk -v col=$i '{print $col}' $config_out)}
        done

        # Write each column to a separate output file
        for (( i=1; i<=num_cols; i++ )); do
            printf "%s\n" "${arr_col[$i]}" > "mined_stats/$bw/$benchmark_group/out$i.txt"
            printf "%s\n" "${config_col[$i]}" > "mined_stats/$bw/$benchmark_group/cfg$i.txt"
        done

        echo "Done with $bandwidth $benchmark_group"
        python3 calculate_geomean.py $csv_out
    done
done






