#!/bin/bash

dir1="/home/gg24/pythia/Bandits_PF/runs/spec"
dir2="/home/gg24/pythia/Bandits_PF/runs/tune_run"

# Find all subdirectories (depth 1) of dir1
for depth1 in "$dir1"/*; do
  if [ -d "$depth1" ]; then
    # Find all subdirectories (depth 2) of dir1 that are named "IQCount_1111"
    for depth2 in "$depth1/Explore_Always"; do
      if [ -d "$depth2" ]; then
        # Extract the name of the depth 1 subdirectory
        depth1_name=$(basename "$depth1")

        # Create the destination directory in dir2 if it doesn't exist
        mkdir -p "$dir2/$depth1_name/Explore_Always"

        # Copy the depth 2 subdirectory to the corresponding depth 1 subdirectory in dir2
        cp -r "$depth2"/* "$dir2/$depth1_name/Explore_Always/"
        rm -r "$depth2"
      fi
    done
  fi
done
