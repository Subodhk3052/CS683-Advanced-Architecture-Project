#include <iostream>
#include "power7_opt.h"
#include "champsim.h"
#include "power7_util.h"
#include <random>
//In UCB and algorithms without strict explore/exploit epoch, power7_explore_epoch is used as the timestep.


namespace knob
{
    extern uint32_t streamer_num_trackers;
    extern uint32_t streamer_pref_degree;
    extern uint32_t stride_num_trackers;
    extern uint32_t stride_pref_degree;
    extern uint32_t power7_explore_epoch;
    extern uint32_t power7_exploit_epoch;
    extern uint32_t power7_default_streamer_degree;
    extern uint32_t power7_opt_level; 
    extern uint32_t power7_rab_size;
    extern uint32_t power7_drop_factor;
    extern double exploration_bonus;
    extern uint8_t stable_config;
    extern uint16_t stable_cfg_idx;
    extern uint8_t one_time_exploration;
    extern uint8_t normalize_reward_rr;
    extern uint8_t use_all_configs;
    extern double d_ucb_gamma;
    extern double random_rr_prob;
    extern uint32_t update_latency;

}

string POWER7_Opt::get_mode_string(Mode mode)
{
    switch(mode)
    {
        case Mode::Explore: return string("Explore");
        case Mode::Exploit: return string("Exploit");
        default:            return string("UNK");
    }
}

string POWER7_Opt::get_config_string(Config cfg)
{
    switch (cfg)
    {
        case Config::Default:       return string("Default");
        case Config::Off:           return string("Off");
        case Config::Next_Line:     return string("Shallowest_most");
        case Config::Shallowest:    return string("Shallowest");
        case Config::S_Shallowest:  return string("S_Shallowest");
        case Config::Shallow:       return string("Shallow");
        case Config::S_Shallow:     return string("S_Shallow");
        case Config::N_Deeper:      return string("N_Deeper");
        case Config::S_Medium:      return string("S_Medium");
        case Config::Deep:          return string("Deep");
        case Config::S_Deep:        return string("S_Deep");
        case Config::Deeper:        return string("Deeper");
        case Config::S_Deeper:      return string("S_Deeper");
        case Config::Deepest:       return string("Deepest");
        case Config::S_Deepest:     return string("S_Deepest");
        case Config::Deepest_most:  return string("Deepest_most");
        case Config::S_Deepest_most: return string("S_Deepest_most");
        default:                    return ("UNK");
    }
}

void POWER7_Opt::init_knobs()
{
    // assert(knob::power7_exploit_epoch >= knob::power7_explore_epoch*active_num_configs);
}

void POWER7_Opt::init_stats()
{
    bzero(&stats, sizeof(stats));
}

void POWER7_Opt::print_config()
{
    cout << "streamer_num_trackers " << knob::streamer_num_trackers << endl
        << "streamer_pref_degree " << knob::streamer_pref_degree << endl
        << "stride_num_trackers " << knob::stride_num_trackers << endl
        << "stride_pref_degree " << knob::stride_pref_degree << endl
        << "power7_explore_epoch " << knob::power7_explore_epoch << endl
        << "power7_exploit_epoch " << knob::power7_exploit_epoch << endl
        << "power7_default_streamer_degree " << knob::power7_default_streamer_degree << endl
        << endl;
}

POWER7_Opt::POWER7_Opt(string type, CACHE *cache) : Prefetcher(type), m_parent_cache(cache)
{
    init_knobs();
    init_stats();

    mode = Mode::Explore;
    config = Config::Default;
    set_params();
    
    if(knob::use_all_configs)
    {
        active_num_configs = Config::NumConfigs;
    }
    else
    {
        active_num_configs = NUM_PRUNED_CONFIGS;
    }

    switch (knob::power7_opt_level)
    {
    case 0:
        version = Version::Vanilla;
        cout << "Prefetcher is operating at Vanilla mode." << endl;
        break;
    case 1:
        version = Version::Average_Reward;
        cout << "Prefetcher is operating at RAB mode." << endl;
        break;
    case 2:
        version = Version::Drop_Ineffective;
        cout << "Prefetcher is operating at Drop Ineffective mode." << endl;
        break;
    case 3:
        version = Version::UCB;
        cout << "Prefetcher is operating at UCB mode with an expl bonus of " << knob::exploration_bonus <<"." << endl;  
        break;  
    case 4:
        version = Version::KL_UCB;
        cout << "Prefetcher is operating at KL_UCB mode." << endl;  
        break;
    case 5:
        assert(0 && "Not implemented yet");
    case 6:
        version = Version::D_UCB;
        cout << "Prefetcher is operating at UCB mode with an expl bonus of " << knob::exploration_bonus <<
        " and a gamma value of " << knob::d_ucb_gamma <<"." << endl;  
        break;
    case 7:
        version = Version::e_Greedy;
        cout << "Prefetcher is operating at e_Greedy mode with an expl probability of " << knob::exploration_bonus <<
        " and an interval value of " << knob::power7_explore_epoch <<"." << endl;  
        break;    
    default:
        assert(0);
        break;
    }

    //Version initialization

    switch (version)
    {
    case Version::Vanilla:{
        access_counter = 0;
        cycle_stamp = 0;
        clear_cycle_stats();
        break;
    }
    case Version::e_Greedy:
    case Version::Average_Reward:{
        access_counter = 0;
        cycle_stamp = 0;
        ret_inst_stamp = 0;
    
        for(uint64_t cfg_it = 0; cfg_it < active_num_configs; cfg_it ++){
            RAB * rab = new RAB(knob::power7_rab_size);
            rab_vec.push_back(rab);
        }
        break;
    }
    case Version::Drop_Ineffective:{
        //TODO
        break;
    }
    case Version::UCB:{
        access_counter = 0;
        cycle_stamp = 0;
        ret_inst_stamp = 0;
        for(uint64_t cfg_it = 0; cfg_it < active_num_configs; cfg_it ++){
            reward_vec.push_back(0.0);          
            num_sel_vec.push_back(0);
        }

        //The default config has already been set at constructor.
        num_sel_vec[(uint64_t) config] ++;
        time_steps ++;
        break;
    }   
    case Version::KL_UCB:{
        access_counter = 0;
        cycle_stamp = 0;
        ret_inst_stamp = 0;
        for(uint64_t cfg_it = 0; cfg_it < active_num_configs; cfg_it ++){
            reward_vec.push_back(0.0);          
            num_sel_vec.push_back(0);
        }

        //The default config has already been set at constructor.
        num_sel_vec[(uint64_t) config] ++;
        time_steps ++;
        break;
    }
    case Version::D_UCB:{
        random_rr_arm = active_num_configs;
        gamma = knob::d_ucb_gamma;
        access_counter = 0;
        cycle_stamp = 0;
        ret_inst_stamp = 0;
        for(uint64_t cfg_it = 0; cfg_it < active_num_configs; cfg_it ++){
            reward_vec.push_back(0.0);          
            num_d_sel_vec.push_back(0.0);
        }

        d_time_steps = 0.0;
        for(uint64_t cfg_it = 0; cfg_it < active_num_configs; cfg_it ++){
            if(cfg_it == (uint64_t) config){
                num_d_sel_vec[cfg_it] = 1.0 + gamma * num_d_sel_vec[cfg_it];
            }
            else{
                num_d_sel_vec[cfg_it] = gamma * num_d_sel_vec[cfg_it];
            }
            d_time_steps += num_d_sel_vec[cfg_it];   
        }
        time_steps++;
        break;
    }  
    default:
        break;
    }

    /* create component prefetchers */
    streamer = new Streamer("streamer");
    assert(streamer);
    stride = new StridePrefetcher("stride");
    assert(stride);
}

POWER7_Opt::~POWER7_Opt()
{

}

void POWER7_Opt::set_params()
{
    knob::streamer_pref_degree = get_streamer_degree(config);
    knob::stride_pref_degree = get_stride_degree(config);
}

// uint32_t POWER7_Opt::get_streamer_degree(Config config)
// {
//     switch(config)
//     {
//         case Config::Default:           return knob::power7_default_streamer_degree;
//         case Config::Off:               return 0;
//         case Config::Next_Line:         return 0;
//         case Config::Shallowest:
//         case Config::S_Shallowest:      return 2;
//         case Config::Shallow:
//         case Config::S_Shallow:         return 3;
//         case Config::Medium:
//         case Config::S_Medium:          return 4;
//         case Config::Deep:
//         case Config::S_Deep:            return 5;
//         case Config::Deeper:
//         case Config::S_Deeper:          return 6;
//         case Config::Deepest:
//         case Config::S_Deepest:         return 7;
//         default:                        return knob::power7_default_streamer_degree;
//     }
// }

// uint32_t POWER7_Opt::get_stride_degree(Config config)
// {
//     switch(config)
//     {
//         case Config::Default:           
//         case Config::Off:
//         case Config::Next_Line:               
//         case Config::Shallowest:
//         case Config::Shallow:
//         case Config::Medium:
//         case Config::Deep:
//         case Config::Deeper:
//         case Config::Deepest:                   return 0;
//         case Config::S_Shallowest:
//         case Config::S_Shallow:
//         case Config::S_Medium:
//         case Config::S_Deep:
//         case Config::S_Deeper:
//         case Config::S_Deepest:                 return 4;
//         default:                                return 0;
//     }
// }

uint32_t POWER7_Opt::get_streamer_degree(Config config)
{
    switch(config)
    {
        case Config::Default:           return knob::power7_default_streamer_degree;
        case Config::Off:               return 0;
        case Config::Next_Line:         return 0;
        case Config::Shallowest:
        case Config::S_Shallowest:      return 2;
        case Config::Shallow:
        case Config::S_Shallow:         return 3;
        case Config::S_Medium:          return 4;
        case Config::Deep:
        case Config::S_Deep:            return 5;
        case Config::Deeper:
        case Config::N_Deeper:
        case Config::S_Deeper:          return 6;
        case Config::Deepest:
        case Config::S_Deepest:         return 7;
        case Config::Deepest_most:      
        case Config::S_Deepest_most:    return 15;
        default:                        return knob::power7_default_streamer_degree;
    }
}

uint32_t POWER7_Opt::get_stride_degree(Config config)
{
    switch(config)
    {
        case Config::Default:           
        case Config::Off:
        case Config::Next_Line:               
        case Config::Shallowest:
        case Config::Shallow:
        case Config::Deep:
        case Config::N_Deeper:
        case Config::Deeper:
        case Config::Deepest:                   return 0;
        case Config::S_Shallowest:              
        case Config::S_Shallow:                 return 2; 
        case Config::S_Medium:
        case Config::S_Deep:                    return 4;
        case Config::S_Deeper:
        case Config::S_Deepest:                 return 8;   
        case Config::S_Deepest_most:            return 15;
        default:                                return 0;
    }
}


void POWER7_Opt::invoke_prefetcher(uint64_t pc, uint64_t address, uint8_t cache_hit, uint8_t type, vector<uint64_t> &pref_addr){


    stats.called++;


    if(true)
    {
        switch (version)
        {
        case Version::Vanilla:
            update_prefetcher_vanilla();
            break;
        case Version::Average_Reward:
            update_prefetcher_avg_rew();
            break;
        case Version::Drop_Ineffective:
            update_prefetcher_drp_ine();
            break;
        case Version::UCB:
            update_prefetcher_ucb();
            break;    
        case Version::KL_UCB:
            update_prefetcher_kl_ucb();
            break;  
        case Version::D_UCB:
            update_prefetcher_d_ucb();
            break;  
        case Version::e_Greedy:
            update_prefetcher_e_greedy();
            break;
        default:
            assert(0);
            break;
        }
    }
    /* invoke each individual prefetcher */
    //At this point they already have the correct parameters.
    uint32_t pred_streamer = 0, pred_stride = 0;
    streamer->invoke_prefetcher(pc, address, cache_hit, type, pref_addr);
    pred_streamer = pref_addr.size();
    stride->invoke_prefetcher(pc, address, cache_hit, type, pref_addr);
    pred_stride = pref_addr.size() - pred_streamer;

    if((config == Config::Next_Line) || (config == Config::N_Deeper)){
        //Always fetching next line in this config.
        invoke_prefetcher_next_line(address,pref_addr);
    }

    stats.pred.streamer += pred_streamer;
    stats.pred.stride += pred_stride;
    stats.pred.total += pref_addr.size();
}

void POWER7_Opt::update_prefetcher_vanilla()
{
    access_counter++;
    uint64_t cpu_cycle = get_cpu_cycle(m_parent_cache->cpu);
    
    
    /* state machine design */
    if(mode == Mode::Exploit)
    {
        /* exploit->explore transition */
        if(access_counter >= knob::power7_exploit_epoch)
        {
            mode = Mode::Explore;
            config = Config::Default;
            set_params();
            access_counter = 0;
            cycle_stamp = cpu_cycle;
            clear_cycle_stats();
            stats.mode.exploit_to_explore++;
        }
        else
        {
            stats.mode.exploit++;
        }
        
    }
    else
    {
        /* exploration config change */
        if(access_counter >= knob::power7_explore_epoch)
        {
            /* if last config, then change to exploitation */
            if((uint32_t) config == (active_num_configs - 1))
            {
                cycle_stats[config] = (cpu_cycle - cycle_stamp);
                mode = Mode::Exploit;
                config = get_winner_config();
                clear_cycle_stats();
                set_params();
                stats.mode.explore_to_exploit++;
            }
            else
            {
                cycle_stats[config] = (cpu_cycle - cycle_stamp);
                mode = Mode::Explore;
                config = (Config)((uint32_t)config + 1); /* try out next config */
                set_params();
            }
            access_counter = 0;
            cycle_stamp = cpu_cycle;
        }
        else
        {
            stats.mode.explore++;
        }
        
    }

    /* validate */
    assert(mode == Mode::Exploit || mode == Mode::Explore);
    assert(config < active_num_configs);
    if(mode == Mode::Explore)
    {
        for(uint32_t cfg = (uint32_t)Config::Default; config < (uint32_t)config; ++cfg)
        {
            assert(cycle_stats[cfg] != 0);
        }
    }

    /* Config stats */
    stats.config.histogram[config][mode]++;



    return;
}

void POWER7_Opt::update_prefetcher_e_greedy(){

    access_counter++;
    uint64_t cpu_cycle = get_cpu_cycle(m_parent_cache->cpu);
    uint64_t ret_insts = get_cpu_ret_insts(m_parent_cache->cpu);
    if(access_counter >= knob::power7_explore_epoch){

        double running_IPC = (ret_insts - ret_inst_stamp + 0.0) / (cpu_cycle - cycle_stamp);
        rab_vec[config]->append_reward(running_IPC);
        
        Config old_config = config;
        
        std::random_device rd;
        std::mt19937 gen(rd());
        std::uniform_int_distribution<> dis(0, active_num_configs - 1);

        double coin = (double) rand() / (double) RAND_MAX;
        if(coin < knob::exploration_bonus){
            config = (Config) dis(gen);
        }
        else{
            config = get_winner_config();
        }

        if(config != old_config){
            stats.mode.exploit_to_explore++;
        }
        
        set_params();

        access_counter = 0;
        cycle_stamp = cpu_cycle;
        ret_inst_stamp = ret_insts;
        vec_cfg_stats.push_back(std::pair<uint64_t,uint16_t>(cpu_cycle,(uint16_t) config));
    }

    /* validate */
    assert(mode == Mode::Exploit || mode == Mode::Explore);
    assert(config < active_num_configs);


    /* Config stats */
    stats.config.histogram[config][mode]++;

}

void POWER7_Opt::update_prefetcher_avg_rew(){

    access_counter++;
    uint64_t cpu_cycle = get_cpu_cycle(m_parent_cache->cpu);
    uint64_t ret_insts = get_cpu_ret_insts(m_parent_cache->cpu);
    
    /* state machine design */
    if(mode == Mode::Exploit)
    {

        /* exploit->explore transition */
        
        if((access_counter >= knob::power7_exploit_epoch) && (knob::one_time_exploration == 0))
        {
            mode = Mode::Explore;
            config = Config::Default;
            set_params();
            access_counter = 0;
            cycle_stamp = cpu_cycle;
            ret_inst_stamp = ret_insts;
            stats.mode.exploit_to_explore++;
            vec_cfg_stats.push_back(std::pair<uint64_t,uint16_t>(cpu_cycle,(uint16_t) config));
        }
        else
        {
            stats.mode.exploit++;
        }
        
    }
    else
    {
        /* exploration config change */
        if(access_counter >= knob::power7_explore_epoch)
        {
            /* if last config, then change to exploitation */
            if(config == (Config) ( (uint16_t) active_num_configs - 1 ))
            {
                double running_IPC = (ret_insts - ret_inst_stamp + 0.0) / (cpu_cycle - cycle_stamp);
                rab_vec[config]->append_reward(running_IPC);
                
                mode = Mode::Exploit;
                config = get_winner_config();
                
                set_params();
                stats.mode.explore_to_exploit++;
            }
            else
            {
                double running_IPC = (ret_insts - ret_inst_stamp + 0.0) / (cpu_cycle - cycle_stamp);
                rab_vec[config]->append_reward(running_IPC);
                mode = Mode::Explore;
                config = (Config)((uint32_t)config + 1); /* try out next config */
                set_params();
            }
            access_counter = 0;
            cycle_stamp = cpu_cycle;
            ret_inst_stamp = ret_insts;
            vec_cfg_stats.push_back(std::pair<uint64_t,uint16_t>(cpu_cycle,(uint16_t) config));
        }
        else
        {
            stats.mode.explore++;
        }
        
    }

    /* validate */
    assert(mode == Mode::Exploit || mode == Mode::Explore);
    assert(config < active_num_configs);


    /* Config stats */
    stats.config.histogram[config][mode]++;

}

void POWER7_Opt::update_prefetcher_drp_ine(){
    //TODO
}


void POWER7_Opt::update_prefetcher_ucb(){

    access_counter++;
    uint64_t cpu_cycle = get_cpu_cycle(m_parent_cache->cpu);
    uint64_t ret_insts = get_cpu_ret_insts(m_parent_cache->cpu);

    if(access_counter >= knob::power7_explore_epoch){
        //Change policy.
        double running_IPC = (ret_insts - ret_inst_stamp + 0.0) / (cpu_cycle - cycle_stamp);
        double avg_IPC = reward_vec[(uint64_t) config];
        uint64_t selections = num_sel_vec[(uint64_t) config];
        reward_vec[(uint64_t) config] = (avg_IPC * (selections - 1) + (running_IPC / IPC_norm)) / selections;  
        Config old_config = config;


        uint64_t total_sels = 0;
        for(auto it = num_sel_vec.begin(); it != num_sel_vec.end(); it++){
            total_sels += *it;
        }
        if((total_sels == (uint16_t) active_num_configs) && (knob::normalize_reward_rr == 1)){

            //Traverse rew vector to find average
            double total_rew_rr = 0.0;
            for(auto it = reward_vec.begin(); it != reward_vec.end(); it++){
                total_rew_rr += *it;
            }
            
            //Set IPC_norm to average
            IPC_norm = total_rew_rr / ((uint16_t) active_num_configs);
            
            //Normalize existing vector values with average
            for(auto it = reward_vec.begin(); it != reward_vec.end(); it++){
                *it = *it / IPC_norm;
            }

        }

        config = get_winner_config();
        if(knob::stable_config == 1){
            config = (Config) knob::stable_cfg_idx;
        }        
        set_params();

        if(old_config != config)
            stats.mode.exploit_to_explore++;
        
        access_counter = 0;
        cycle_stamp = cpu_cycle;
        ret_inst_stamp = ret_insts;

        vec_cfg_stats.push_back(std::pair<uint64_t,uint16_t>(cpu_cycle,(uint16_t) config));
    }

    stats.config.histogram[config][mode]++;

}

void POWER7_Opt::update_prefetcher_d_ucb(){

    access_counter++;
    uint64_t cpu_cycle = get_cpu_cycle(m_parent_cache->cpu);
    uint64_t ret_insts = get_cpu_ret_insts(m_parent_cache->cpu);

    if(access_counter == knob::power7_explore_epoch){
        stale_cycle_stamp = cpu_cycle;
        stale_ret_inst_stamp = ret_insts;
    }

    if(access_counter >= knob::power7_explore_epoch){

        if(cpu_cycle - stale_cycle_stamp >= knob::update_latency){
            cpu_cycle = stale_cycle_stamp;
            ret_insts = stale_ret_inst_stamp;
        }
        else{
            stats.config.histogram[config][mode]++;
            return;
        }
        //Change policy.
        double running_IPC = (ret_insts - ret_inst_stamp + 0.0) / (cpu_cycle - cycle_stamp);
        double avg_IPC = reward_vec[(uint64_t) config];
        double d_selections = num_d_sel_vec[(uint64_t) config];
        //selections is updated in get_winner_config according to Nm(t) = 1 + g * Nm(t-1). 
        //thus, selections - 1 is the g * Nm(t-1) value. Thus this is the equation for updating the reward.
        reward_vec[(uint64_t) config] = (avg_IPC * (d_selections - 1) + (running_IPC / IPC_norm)) / d_selections;  
        Config old_config = config;


        if((time_steps == (uint16_t) active_num_configs) && (knob::normalize_reward_rr == 1)){

            //Traverse rew vector to find average
            double total_rew_rr = 0.0;
            for(auto it = reward_vec.begin(); it != reward_vec.end(); it++){
                total_rew_rr += *it;
            }
            
            //Set IPC_norm to average
            IPC_norm = total_rew_rr / ((uint16_t) active_num_configs);
            
            //Normalize existing vector values with average
            for(auto it = reward_vec.begin(); it != reward_vec.end(); it++){
                *it = *it / IPC_norm;
            }

        }

        config = get_winner_config();
 
        set_params();

        if(old_config != config)
            stats.mode.exploit_to_explore++;
        
        access_counter = 0;
        cycle_stamp = cpu_cycle;
        ret_inst_stamp = ret_insts;

        vec_cfg_stats.push_back(std::pair<uint64_t,uint16_t>(cpu_cycle,(uint16_t) config));
    }

    stats.config.histogram[config][mode]++;

}

void POWER7_Opt::update_prefetcher_kl_ucb(){
    access_counter++;
    uint64_t cpu_cycle = get_cpu_cycle(m_parent_cache->cpu);
    uint64_t ret_insts = get_cpu_ret_insts(m_parent_cache->cpu);

    if(access_counter >= knob::power7_explore_epoch){
        //Change policy.
        double running_IPC = (ret_insts - ret_inst_stamp + 0.0) / (cpu_cycle - cycle_stamp);
        //Normalization for kl_ucb:
        running_IPC = running_IPC / 4;
        double avg_IPC = reward_vec[(uint64_t) config];
        uint64_t selections = num_sel_vec[(uint64_t) config];
        reward_vec[(uint64_t) config] = (avg_IPC * (selections - 1) + running_IPC) / selections;  
        Config old_config = config;
        config = get_winner_config();        
        set_params();

        if(old_config != config)
            stats.mode.exploit_to_explore++;
        
        access_counter = 0;
        cycle_stamp = cpu_cycle;
        ret_inst_stamp = ret_insts;


    }


    stats.config.histogram[config][mode]++;

}

bool POWER7_Opt::empty_cycle_stats()
{
    for (uint32_t index = (uint32_t)Config::Default; index < (uint32_t)active_num_configs; ++index)
    {
        if(cycle_stats[index]) return false;
    }
    return true;
}

void POWER7_Opt::clear_cycle_stats()
{
    for(uint32_t index = (uint32_t)Config::Default; index < (uint32_t)active_num_configs; ++index)
    {
        cycle_stats[index] = 0;
    }
}

// void POWER7_Opt::clear_cycle_mab_stats(){

//     for(uint32_t index = (uint32_t)Config::Default; index < (uint32_t)active_num_configs; ++index)
//     {
//         for(uint32_t depth = 0; depth < )
//         cycle_stats[index] = 0;
//     } 
// }

Config POWER7_Opt::get_winner_config()
{

    switch (version)
    {
    case Version::Vanilla:{
        uint64_t min_cycles = UINT64_MAX;
        Config min_cfg = Config::Default;

        for (uint32_t index = (uint32_t)Config::Default; index < (uint32_t)active_num_configs; ++index)
        {
            if(cycle_stats[index] <= min_cycles)
            {
                min_cycles = cycle_stats[index];
                min_cfg = (Config)index;
            }
        }

        return min_cfg;
        break;
    }
    case Version::e_Greedy:
    case Version::Average_Reward:{
        double max_ipc = 0.0;
        Config max_cfg = Config::Default;

        for (uint32_t index = (uint32_t)Config::Default; index < (uint32_t)active_num_configs; ++index)
        {
            if(rab_vec[index]->get_average_reward() > max_ipc){

                max_ipc = rab_vec[index]->get_average_reward();
                max_cfg = (Config)index;
            }

        }


        return max_cfg;
        break;
    }   

    case Version::Drop_Ineffective:{

        break;
    }
    case Version::UCB:{
        double max_util = -0.0001;
        Config best_cfg = Config::Default;

        for (uint32_t index = (uint32_t)Config::Default; index < (uint32_t)active_num_configs; ++index)
        {
            double times_tried = (num_sel_vec[index] > 0.0000001)? num_sel_vec[index] : 0.0000001;
            double cur_util = reward_vec[index] + knob::exploration_bonus * std::sqrt(std::log(time_steps)/times_tried);
            
            if(cur_util > max_util){    
                max_util = cur_util;
                best_cfg = (Config) index;
            }

        }
        
        num_sel_vec[(uint64_t) best_cfg] ++;
        time_steps ++;
        return best_cfg;
        break;
    }
    case Version::KL_UCB:{

        Config best_cfg;

        if(time_steps < (uint32_t) active_num_configs){
            best_cfg = (Config) (time_steps % (uint32_t) active_num_configs); 
        }
        else{

            std::vector<double> arm_confidence;
            for (uint32_t index = (uint32_t)Config::Default; index < (uint32_t)active_num_configs; ++index)
            {
                arm_confidence.push_back(kl_confidence(time_steps,reward_vec[index],num_sel_vec[index]));
            }

            double max_confidence = arm_confidence[0];
            best_cfg = Config::Default;
            
            for (uint32_t index = (uint32_t)Config::Default; index < (uint32_t)active_num_configs; ++index)
            {
                if(arm_confidence[index] > max_confidence){
                    max_confidence = arm_confidence[index];
                    best_cfg = (Config) index;
                }
            }

        }

        num_sel_vec[(uint64_t) best_cfg] ++;
        time_steps ++;
        return best_cfg;
        break;
    }
    case Version::D_UCB:{

        //Inserting random round robin probability.
        if(random_rr_arm == (uint32_t) active_num_configs){
            double coin = (double) rand() / (double) RAND_MAX;
            if(coin < knob::random_rr_prob){
                random_rr_arm = 0;
            }
        }

        double max_util = -0.0001;
        Config best_cfg = Config::Default;

        if(random_rr_arm == (uint32_t) active_num_configs){
            for (uint32_t index = (uint32_t)Config::Default; index < (uint32_t)active_num_configs; ++index)
            {
                double times_tried = (num_d_sel_vec[index] > 0.00001)? num_d_sel_vec[index] : 0.00001;
                double cur_util = reward_vec[index] + knob::exploration_bonus * std::sqrt(std::log(d_time_steps)/times_tried);
                
                if(cur_util > max_util){    
                    max_util = cur_util;
                    best_cfg = (Config) index;
                }

            }
        }
        else{
            best_cfg = (Config) random_rr_arm;
            random_rr_arm ++;
        }
        //Timestep update is done here.
        d_time_steps = 0.0;
        for(uint64_t cfg_it = 0; cfg_it < active_num_configs; cfg_it ++){
            if(cfg_it == (uint64_t) best_cfg){
                num_d_sel_vec[cfg_it] = 1.0 + gamma * num_d_sel_vec[cfg_it];
            }
            else{
                num_d_sel_vec[cfg_it] = gamma * num_d_sel_vec[cfg_it];
            }
            d_time_steps += num_d_sel_vec[cfg_it];   
        }
        time_steps ++;
        return best_cfg;
        break;
    }
    default:
        
        break;
    }

    assert(0);
    return (Config) 0;

}



void POWER7_Opt::dump_stats()
{
    cout << "power7.called " << stats.called << endl 
         << "power7.mode.explore " << stats.mode.explore << endl
         << "power7.mode.exploit " << stats.mode.exploit << endl
         << "power7.mode.explore_to_exploit " << stats.mode.explore_to_exploit << endl
         << "power7.mode.exploit_to_explore " << stats.mode.exploit_to_explore << endl
         << endl;

    for (uint32_t cfg = (uint32_t)Config::Default; cfg < (uint32_t)active_num_configs; ++cfg)
    {
        for (uint32_t mode = (uint32_t)Mode::Explore; mode < (uint32_t)Mode::NumModes; ++mode)
        {
            cout << "power7.config." << get_config_string((Config)cfg) << "." << get_mode_string((Mode)mode) << " " << stats.config.histogram[cfg][mode] << endl;
        }
    }
    cout << endl;

    cout << "power7.pred.total " << stats.pred.total << endl
        << "power7.pred.streamer " << stats.pred.streamer << endl
        << "power7.pred.stride " << stats.pred.stride << endl
        << endl;

    cout << endl;
    cout << "Vector of configurations in time:" << endl;
    for(uint64_t i = 0; i < vec_cfg_stats.size(); i++){
        cout << vec_cfg_stats[i].first << "," << vec_cfg_stats[i].second << endl; 
    }
}




void POWER7_Opt::invoke_prefetcher_next_line(uint64_t address, vector<uint64_t> &pref_addr){

    uint64_t page = address >> LOG2_PAGE_SIZE;
	uint32_t offset = (address >> LOG2_BLOCK_SIZE) & ((1ull << (LOG2_PAGE_SIZE - LOG2_BLOCK_SIZE)) - 1);
    // uint32_t count = 0;


    int32_t pref_offset = offset + 1;
    if(pref_offset >= 0 && pref_offset < 64) /* bounds check */
    {
        uint64_t addr = (page << LOG2_PAGE_SIZE) + (pref_offset << LOG2_BLOCK_SIZE);
        pref_addr.push_back(addr);
    }


}

//    uint64_t page = address >> LOG2_PAGE_SIZE;
// 	uint32_t offset = (address >> LOG2_BLOCK_SIZE) & ((1ull << (LOG2_PAGE_SIZE - LOG2_BLOCK_SIZE)) - 1);
//    uint32_t count = 0;

//    for(uint32_t deg = 0; deg < knob::stride_pref_degree; ++deg)
//    {
//       int32_t pref_offset = offset + stride*deg;
//       if(pref_offset >= 0 && pref_offset < 64) /* bounds check */
//       {
//          uint64_t addr = (page << LOG2_PAGE_SIZE) + (pref_offset << LOG2_BLOCK_SIZE);
//          pref_addr.push_back(addr);
//          count++;
//       }
//       else
//       {
//          break;
//       }
//    }
// }