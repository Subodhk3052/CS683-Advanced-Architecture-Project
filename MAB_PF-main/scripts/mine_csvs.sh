declare -a benchmarks=("462.libquantum-1343B" "605.mcf_s-994B" "607.cactuBSSN_s-2421B")
declare -a policies=("Single" "Periodic" "UCB" "DUCB")

#Now we need to iterate over benchmarks.
for benchmark in ${benchmarks[@]}; do
    for policy in ${policies[@]}; do
        python3 create_time_csv.py $benchmark $policy
    done
done