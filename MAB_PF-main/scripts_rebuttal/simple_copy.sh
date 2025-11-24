#!/bin/bash

dir1="/home/gg24/pythia/Bandits_PF/runs/single_core_bw_sweep"
dir2="/home/gg24/pythia/Bandits_PF/runs_reb/single_core_bw_sweep"

# Find all subdirectories (depth 1) of dir1
for depth1 in "$dir1"/*; do
  if [ -d "$depth1" ]; then./build_
    # Find all subdirectories (depth 2) of dir1
    for depth2 in "$depth1"/*; do
      if [ -d "$depth2" ]; th./build_en
        # Find all subdirectories (depth 3) of dir2
        for depth3 in "$depth2"/*; do
          if [ -d "$depth3" ]; then
            # Find all subdirectories (depth 4) of dir3 that are named "IQCount_1111"
            for depth4 in "$depth3/NoPref"; do
              if [ -d "$depth4" ]; then
                # Extract the names of the subdirectories at each depth
                depth1_name=$(basename "$depth1")
                depth2_name=$(basename "$depth2")
                depth3_name=$(basename "$depth3")

                # Create the destination directory in dir2 if it doesn't exist
                mkdir -p "$dir2/$depth1_name/$depth2_name/$depth3_name/NoPref"

                # Copy the depth 4 subdirectory to the corresponding depth 3 subdirectory in dir2
                cp -r "$depth4"/* "$dir2/$depth1_name/$depth2_name/$depth3_name/NoPref/"
              fi
            done
          fi
        done
      fi
    done
  fi
done
