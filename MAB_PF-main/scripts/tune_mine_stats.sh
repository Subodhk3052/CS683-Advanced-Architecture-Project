#!/bin/bash
declare exp_dir=/home/gg24/pythia/Bandits_PF/runs/tune_run
mkdir -p mined_stats/tune
declare out=mined_stats/tune/out.txt
declare csv_out=mined_stats/tune/all_ipc.csv
declare config_out=mined_stats/tune/all_config.txt
# echo "benchmark Branch_0000 Branch_0001 Branch_0010 Branch_0011 Branch_0100 Branch_0101 Branch_0110 Branch_0111 Branch_1000 Branch_1001 Branch_1010 Branch_1011 Branch_1100 Branch_1101 Branch_1110 Branch_1111 IQCount_0000 IQCount_0001 IQCount_0010 IQCount_0011 IQCount_0100 IQCount_0101 IQCount_0110 IQCount_0111 IQCount_1000 IQCount_1001 IQCount_1010 IQCount_1011 IQCount_1100 IQCount_1101 IQCount_1110 IQCount_1111 LSQCount_0000 LSQCount_0001 LSQCount_0010 LSQCount_0011 LSQCount_0100 LSQCount_0101 LSQCount_0110 LSQCount_0111 LSQCount_1000 LSQCount_1001 LSQCount_1010 LSQCount_1011 LSQCount_1100 LSQCount_1101 LSQCount_1110 LSQCount_1111 RoundRobin_0000 RoundRobin_0001 RoundRobin_0010 RoundRobin_0011 RoundRobin_0100 RoundRobin_0101 RoundRobin_0110 RoundRobin_0111 RoundRobin_1000 RoundRobin_1001 RoundRobin_1010 RoundRobin_1011 RoundRobin_1100 RoundRobin_1101 RoundRobin_1110 RoundRobin_1111" > $out

#declare -a job_names=("Explore_Always" "Explore_Once" "UCB_2500_0.1" "UCB_2500_0.005" "UCB_5000_0.02" "UCB_5000_0.03" "UCB_5000_0.01" "UCB_5000_0.1" "UCB_5000_0.05" "UCB_10000_0.02" "UCB_10000_0.04" "UCB_10000_0.08")
#declare -a job_names=("Static_0" "Static_1" "Static_2" "Static_3" "Static_4" "Static_5" "Static_6" "Static_7" "Static_8" "Static_9" "Static_10")

# declare -a job_names=("UCB_5000_0.1" "UCB_5000_0.2" "UCB_5000_0.5" "UCB_10000_0.5" "UCB_10000_0.2" "UCB_10000_0.4" "UCB_25000_0.1" "UCB_25000_0.2" "UCB_25000_0.4")
#declare -a job_names=("UCB_5000_1.0" "UCB_5000_5.0" "UCB_1000_0.1" "UCB_1000_0.5" "UCB_1000_1.0" "UCB_1000_2.0" "UCB_1000_10.0" "UCB_1000_0.2" "UCB_1000_0.3" "UCB_1000_0.4")
declare -a job_names=("Explore_Always")
#declare -a job_names=("D_UCB_1000_0.01_0.99" "D_UCB_1000_0.05_0.99" "D_UCB_1000_0.1_0.99" "D_UCB_1000_0.25_0.99" "D_UCB_1000_0.01_0.98" "D_UCB_1000_0.05_0.98" "D_UCB_1000_0.1_0.98" "D_UCB_1000_0.25_0.98" "D_UCB_1000_0.01_0.975" "D_UCB_1000_0.05_0.975" "D_UCB_1000_0.1_0.975" "D_UCB_1000_0.25_0.975")
#declare -a job_names=("D_UCB_1000_0.01_0.99" "D_UCB_1000_0.01_0.98" "D_UCB_1000_0.05_0.98" "D_UCB_1000_0.1_0.98" "D_UCB_1000_0.25_0.98" "D_UCB_1000_0.01_0.975" "D_UCB_1000_0.05_0.975" "D_UCB_1000_0.1_0.975" "D_UCB_1000_0.25_0.975")
#declare -a job_names=("UCB_500_0.1" "UCB_500_0.2" "UCB_500_0.4" "UCB_500_0.8" "UCB_500_1.5")
#declare -a job_names=("UCB_1000_1.0")
#declare -a job_names=("D_UCB_1000_0.01_0.99" "D_UCB_1000_0.05_0.999" "D_UCB_1000_0.025_0.999" "D_UCB_1000_0.075_0.999")
#declare -a job_names=("D_UCB_1000_0.04_0.999" "eGREEDY_1000_0.05" "eGREEDY_1000_0.1" "eGREEDY_1000_0.15" "eGREEDY_1000_0.2" "eGREEDY_1000_0.3" "eGREEDY_1000_0.005_STATIONARY" "eGREEDY_1000_0.01_STATIONARY" "eGREEDY_1000_0.05_STATIONARY" "eGREEDY_1000_0.1_STATIONARY" "eGREEDY_1000_0.15_STATIONARY" "eGREEDY_1000_0.2_STATIONARY")
#declare -a job_names=("D_UCB_1000_0.04_0.999" "D_UCB_1000_0.01_0.9995" "D_UCB_1000_0.05_0.9995" "D_UCB_1000_0.1_0.9995" "D_UCB_1000_0.25_0.9995")
# "eGREEDY_1000_0.01" "eGREEDY_1000_0.05" "eGREEDY_1000_0.1" "eGREEDY_10000_0.01" "eGREEDY_10000_0.05" "eGREEDY_10000_0.1")
#declare -a job_names=("D_UCB_1000_0.05_0.999" "eGREEDY_1000_0.01" "eGREEDY_1000_0.05" "eGREEDY_1000_0.1" "eGREEDY_10000_0.01" "eGREEDY_10000_0.05" "eGREEDY_10000_0.1")
#declare -a job_names=("D_UCB_1000_0.04_0.999")
# "D_UCB_1000_0.01_0.985" "D_UCB_1000_0.05_0.985" "D_UCB_1000_0.1_0.985" "D_UCB_1000_0.25_0.985")
echo -n "Benchmark" > $out
echo -n "Benchmark" > $config_out
for job_name in ${job_names[@]}; do
    echo -n " $job_name" >> $out
    echo -n " $job_name" >> $config_out
done
echo "" >> $out
echo "" >> $config_out

echo -n "" > $csv_out

for dir in $(find $exp_dir -mindepth 1 -maxdepth 1 -type d); do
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
            num_bandit_intervals=$(echo $num_bandit_intervals | awk '{printf "%.0f", $1/1000}')
            final_config=$(grep -B 1 "Channel_0_RQ_row_buffer_hit" $stats_file | awk -F',' '{print $2}')
            # Print the subdirectory name and the floating point number
            if [ -z "$final_config" ]; then
                echo -n "0 " >> $config_out
            else
                python3 get_best_config.py $stats_file >> $config_out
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
    printf "%s\n" "${arr_col[$i]}" > "mined_stats/tune/out$i.txt"
    printf "%s\n" "${config_col[$i]}" > "mined_stats/tune/cfg$i.txt"
done




