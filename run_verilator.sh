#!/bin/bash
#SBATCH --job-name=rtl_sim
#SBATCH --output=rtl_sim_%j.out

verilator --binary --timing counter.v -o sim_out
./obj_dir/sim_out
