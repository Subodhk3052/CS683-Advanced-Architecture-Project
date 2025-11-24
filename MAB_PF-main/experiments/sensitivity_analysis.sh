# declare -a exp_bonus_array=("0.001" "0.01" "0.1" "1.0")
# declare -a exp_epoch_array=("1000" "5000" "10000" "40000")
# declare -a exp_bonus_array=("0.005" "0.01" "0.02" "0.03" "0.04" "0.08" "0.1" "0.15" "0.2")
# declare -a exp_epoch_array=("2500")
declare -a exp_bonus_array=("0.0225" "0.025" "0.0275")
declare -a exp_epoch_array=("5000")
# declare -a exp_epoch_array=("5000")
# declare -a exp_bonus_array=("0.001")
# declare -a exp_epoch_array=("1000")
declare -a benchmark_array=("403.gcc-16B" "410.bwaves-1963B" "429.mcf-184B" "429.mcf-192B" "429.mcf-51B" "433.milc-127B" "436.cactusADM-1804B" "437.leslie3d-149B" "437.leslie3d-232B" "437.leslie3d-265B" "437.leslie3d-271B" "445.gobmk-30B" "445.gobmk-36B" "450.soplex-247B" "459.GemsFDTD-1211B" "459.GemsFDTD-1418B" "459.GemsFDTD-765B" "462.libquantum-1343B" "462.libquantum-714B" "470.lbm-1274B" "471.omnetpp-188B" "473.astar-359B" "481.wrf-1254B" "481.wrf-196B" "481.wrf-816B" "482.sphinx3-1297B" "482.sphinx3-1395B" "483.xalancbmk-127B" "602.gcc_s-1850B" "602.gcc_s-734B" "603.bwaves_s-2931B" "605.mcf_s-994B" "607.cactuBSSN_s-2421B" "619.lbm_s-2677B" "619.lbm_s-3766B" "619.lbm_s-4268B" "620.omnetpp_s-141B" "620.omnetpp_s-874B" "621.wrf_s-6673B" "621.wrf_s-8065B" "623.xalancbmk_s-10B" "623.xalancbmk_s-592B" "627.cam4_s-573B" "628.pop2_s-17B" "649.fotonik3d_s-10881B" "654.roms_s-1007B")
declare -a normalize=1

for exp_bonus in "${exp_bonus_array[@]}"; do
    sleep 1
    for exp_epoch in "${exp_epoch_array[@]}"; do
        for benchmark in "${benchmark_array[@]}"; do
            declare exp_dir=/home/gg24/pythia/Bandits_PF/experiments/exp_sensitivity_ndeep/${exp_epoch}_${exp_bonus}_${benchmark}
            mkdir -p $exp_dir
            
            echo "power7_explore_epoch = $exp_epoch" > ${exp_dir}/power7_ucb.ini
            echo "power7_default_streamer_degree = 4" >> ${exp_dir}/power7_ucb.ini
            echo "power7_opt_level = 3" >> ${exp_dir}/power7_ucb.ini
            echo "exploration_bonus = $exp_bonus" >> ${exp_dir}/power7_ucb.ini
            echo "streamer_num_trackers = 64" >> ${exp_dir}/power7_ucb.ini
            echo "streamer_pref_degree = 4" >> ${exp_dir}/power7_ucb.ini
            echo "stride_num_trackers = 64" >> ${exp_dir}/power7_ucb.ini
            echo "stride_pref_degree = 2" >> ${exp_dir}/power7_ucb.ini
            echo "normalize_reward_rr = $normalize" >> ${exp_dir}/power7_ucb.ini
            echo "#!/usr/bin/bash" > ${exp_dir}/exec.sh 
            echo "/home/gg24/pythia/Bandits_PF/bin/perceptron-multi-multi-no-ship-1core --warmup_instructions=0 --simulation_instructions=999999999 --l2c_prefetcher_types=power7_opt --config=$exp_dir/power7_ucb.ini  -traces /home/gg24/pythia/Bandits_PF/traces/${benchmark}.champsimtrace.xz > $exp_dir/${benchmark}_power7_opt.out 2>&1" >> $exp_dir/exec.sh
            chmod +x $exp_dir/exec.sh


            cp /home/gg24/condor_job_template.submit ${exp_dir}/condor_job.submit
            echo "Request_memory = 1GB" >> ${exp_dir}/condor_job.submit
            echo "Executable = ${exp_dir}/exec.sh" >> ${exp_dir}/condor_job.submit
            echo "Output = $exp_dir/${benchmark}_power7_opt.out" >> ${exp_dir}/condor_job.submit
            echo "Log = ${exp_dir}/condor_log.log" >> ${exp_dir}/condor_job.submit
            echo "Log = ${exp_dir}/condor_err.err" >> ${exp_dir}/condor_job.submit
            echo "Queue" >> ${exp_dir}/condor_job.submit
            
            condor_submit ${exp_dir}/condor_job.submit

        done
    done

done