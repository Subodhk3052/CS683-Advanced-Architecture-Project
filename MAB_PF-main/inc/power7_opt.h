#ifndef POWER7_OPT_H
#define POWER7_OPT_H

#include "prefetcher.h"
#include "streamer.h"
#include "stride.h"
#include "cache.h"
#include <list>
using namespace std;

// typedef enum
// {
//     Default = 0, /* streamer degree 5, stride disabled */
//     Off,
//     Next_Line,
//     Shallowest, S_Shallowest,
//     Shallow, S_Shallow,
//     Medium, S_Medium,
//     Deep, S_Deep,
//     Deeper, S_Deeper,
//     Deepest, S_Deepest,
//     NumConfigs
// } Config;

#define NUM_PRUNED_CONFIGS 11
typedef enum
{
    Default = 0, /* streamer degree 4, stride disabled */
    Off,
    Next_Line,
    Shallowest, S_Shallowest,
    S_Medium,
    Deeper, S_Deeper, N_Deeper,
    Deepest_most, S_Deepest_most,
    //The rest 6 are used only for more arms experiment.
    Shallow, S_Shallow,
    Deep, S_Deep,
    Deepest, S_Deepest,
    NumConfigs
} Config;

typedef enum
{
    Vanilla,
    Average_Reward,
    Drop_Ineffective,
    UCB,
    D_UCB,
    KL_UCB,
    KL_UCB_QCD,
    e_Greedy
} Version;


typedef enum
{
    Explore = 0,
    Exploit,

    NumModes
} Mode;

class RAB
{
public:
    uint64_t full_locs = 0;
    std::list<double> reward_history;
    uint64_t size;

    RAB(uint64_t eSize){
        for(uint64_t i = 0; i < eSize; i ++){
            reward_history.push_back(0);
        }
        
        size=eSize;
        
    }

    void append_reward(double reward){
        reward_history.push_back(reward);
        full_locs++;

        if(full_locs > size){
            reward_history.pop_front();
            full_locs = size;
        }


    }

    double get_average_reward(){
        double avg_rew = 0.0;
        for(auto it : reward_history){
            avg_rew += it;
        }
        if(full_locs != 0){
            avg_rew = avg_rew / full_locs;
        }
        return avg_rew;
    }





};

class POWER7_Opt : public Prefetcher
{
public:
    CACHE *m_parent_cache;
    Config config;
    Mode mode;
    uint64_t access_counter;
    uint64_t cycle_stats[NumConfigs];
    uint64_t cycle_stamp;
    uint64_t ret_inst_stamp;
    StridePrefetcher *stride;
    Streamer *streamer;
    
    //Defines algorithm variant.
    Version version;

    /* stats */
    struct 
    {
        uint64_t called;
        struct
        {
            uint64_t explore;
            uint64_t exploit;
            uint64_t explore_to_exploit;
            uint64_t exploit_to_explore;
        } mode;

        struct
        {
            uint64_t histogram[Config::NumConfigs][Mode::NumModes];
        } config;

        struct
        {
            uint64_t total;
            uint64_t streamer;
            uint64_t stride;
        } pred;
    } stats;
    

private:
    void init_knobs();
    void init_stats();
    void set_params();
    uint32_t get_streamer_degree(Config config);
    uint32_t get_stride_degree(Config config);
    bool empty_cycle_stats();
    void clear_cycle_stats();
    Config get_winner_config();
    string get_config_string(Config cfg);
    string get_mode_string(Mode mode);
    void update_prefetcher_vanilla();
    void update_prefetcher_avg_rew();
    void update_prefetcher_drp_ine();
    void update_prefetcher_ucb();
    void update_prefetcher_d_ucb();
    void update_prefetcher_kl_ucb();
    void update_prefetcher_e_greedy();
    void invoke_prefetcher_next_line(uint64_t addr, vector<uint64_t> &pref_addr);

    uint64_t active_num_configs;
    std::vector<RAB *> rab_vec;
    std::vector<double> reward_vec;
    std::vector<uint64_t> num_sel_vec;
    std::vector<double> num_d_sel_vec;
    std::vector<std::pair<uint64_t,uint16_t>> vec_cfg_stats;
    uint64_t time_steps = 0;
    uint64_t stale_cycle_stamp;
    uint64_t stale_ret_inst_stamp;
    uint16_t random_rr_arm;
    double d_time_steps = 0.0;
    double gamma = 1.0;
    double IPC_norm = 1.0;

public : 
    POWER7_Opt(string type, CACHE *cache);
    ~POWER7_Opt();
    void invoke_prefetcher(uint64_t pc, uint64_t address, uint8_t cache_hit, uint8_t type, vector<uint64_t> &pref_addr);
    void dump_stats();
    void print_config();
};

#endif /* PREF_POWER7 */

