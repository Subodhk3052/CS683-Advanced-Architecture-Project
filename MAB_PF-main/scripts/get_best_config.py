import sys

def read_config_file(file_path):
    config_dict = {}
    with open(file_path) as f:
        for line in f:
            if ".Exploit" in line:
                continue
            if ".Explore" in line:
                parts = line.strip().split()
                config_name = parts[0]
                timesteps = int(parts[1])
                config_dict[config_name] = timesteps
    # print(config_dict)
    return config_dict


def find_best_config(file_path):
    config_dict = read_config_file(file_path)
    total_timesteps = sum(config_dict.values())
    best_config = max(config_dict, key=config_dict.get)
    best_timesteps = config_dict[best_config]
    freq = best_timesteps / total_timesteps
    index = {"power7.config.Default.Explore": 0, "power7.config.Off.Explore": 1, "power7.config.Shallowest_most.Explore": 2,
             "power7.config.Shallowest.Explore": 3, "power7.config.S_Shallowest.Explore": 4, "power7.config.S_Medium.Explore": 5,
             "power7.config.Deeper.Explore": 6, "power7.config.S_Deeper.Explore": 7, "power7.config.N_Deeper.Explore": 8,
             "power7.config.Deepest_most.Explore": 9, "power7.config.S_Deepest_most.Explore": 10}
    best_config_index = index[best_config]
    # print(f"The best configuration is {best_config} with index {best_config_index}.")
    # print(f"The frequency of the best configuration is {freq:.2f}.")
    print(f"{best_config_index},{freq:.2f}",end="")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Please provide the file path as a command-line argument.")
    else:
        file_path = sys.argv[1]
        find_best_config(file_path)
