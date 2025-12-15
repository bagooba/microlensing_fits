#!/bin/bash
#
#SBATCH -J EB_withP
#SBATCH -o ./carc_output/EB_withP%j.txt
#
#SBATCH --account=2016394
#SBATCH --nodes=1
#SBATCH --cpus-per-task=15
#SBATCH --time=45:00:00
#SBATCH --mem-per-cpu=8GB
#SBATCH --partition=general
#SBATCH --mail-user malharris19@unm.edu 
#SBATCH --mail-type BEGIN
#SBATCH --mail-type END
#SBATCH --mail-type FAIL

module load miniconda3
source activate /users/malharris/miniconda3/envs/envRunningInJupyter

# Run your Python script with the identifier as an argument
python EB_code_TRF_MCMC_fit_withP_fromEB.py