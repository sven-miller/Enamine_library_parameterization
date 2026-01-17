import os
import glob

# Define the input directory where your files are located
input_directory = "/home/millers7/projects/Fusicoccin/round_2/confs_4_5A_pharma/"

# Define the submit template
submit_template = """#!/bin/bash
#SBATCH --job-name="min"
#SBATCH --output="Gen_modeling_round2_min_cofactors.%j.%N.out"
#SBATCH --partition=shared
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --mem=1G
#SBATCH --constraint="lustre"
#SBATCH --export=ALL
#SBATCH --account=was136
#SBATCH -t 24:00:00


# Start of job commands
"""

# Get a list of file paths in the input directory
file_paths = glob.glob(os.path.join(input_directory, '*'))

# Function to split a list into chunks of a specified size
def chunk_list(input_list, chunk_size):
    for i in range(0, len(input_list), chunk_size):
        yield input_list[i:i + chunk_size]

# Divide the list of file paths into chunks of 6
chunks = list(chunk_list(file_paths, 50))

# Create a job file for each chunk
for i, chunk in enumerate(chunks):
    job_file_name = f"Gen_modeling_round2_xtal_premin_4_5A_filter_{i + 1}.sb"
    job_file_content = submit_template + "\n"

    # Append the command with file paths to the job file content
    for file_path in chunk:
        # Define the output name based on the input file name
        output_name = "mini_gen_modeling_round2_" + os.path.splitext(os.path.basename(file_path))[0] + "__14_3_3_5nwk_premin.pdb"
        
        # Define the command template with input and output paths
        command_template = f"/home/johnk/miniconda3/bin/python /home/millers7/projects/minimizer/minimizer.py -ligand-mol2 {file_path} -protein-pdb /home/millers7/projects/Minimization_protein_models_bank/Finalized_PDBs/14_3_3_xtal_minimized_apo.pdb -flexible-radii 10 -minimized-output /home/millers7/projects/NP_Enamine_screen/NP_screen/Fusicoccin_sdf_bank_pharamacophore_remodel/Minimizations/Gen_modeling_round2_minimizations_xtal_premin_4_5A/{output_name}"
        
        command = command_template
        job_file_content += command + "\n"

    # Write the job file content to a file
    with open(job_file_name, "w") as job_file:
        job_file.write(job_file_content)

    print(f"Created job file: {job_file_name}")

print("Job files created successfully.")

