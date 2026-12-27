#!/bin/bash
#SBATCH --job-name=eda_test
#SBATCH --output=sim_%A_%a.out
#SBATCH --array=1-3

echo "Running simulation task $SLURM_ARRAY_TASK_ID on $(hostname) at $(date)"
sleep 2
echo "Task $SLURM_ARRAY_TASK_ID complete."
