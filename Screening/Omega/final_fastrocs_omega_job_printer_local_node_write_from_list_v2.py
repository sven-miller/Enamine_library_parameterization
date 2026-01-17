import os

# Define the path to the text file containing the list of input file paths
file_list_path = "/path/to/Enamine_library_fixpka_output/"

# Read the list of file paths from the text file
with open(file_list_path, "r") as file_list_file:
    file_paths = file_list_file.read().splitlines()

# Define the submit template with placeholders
submit_template = """#!/bin/bash
#SBATCH --job-name="omega"
#SBATCH --output="{output_filename}"
#SBATCH --partition=shared
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --mem=1G
#SBATCH --export=ALL
#SBATCH --account=<ACCOUNT>
#SBATCH -t 48:00:00

#  Environment
module purge
module load slurm
module load cpu/0.15.4 gcc/10.2.0
module load anaconda3/2020.11
echo "Checking conda location..."
which conda

conda activate RNN
export OE_LICENSE=/path/to/oe_license.txt
export PATH="/path/to/openeye/bin/:$PATH"

#   perform some basic unix commands

echo "----------------------------------"
echo "hostname= " `hostname`
echo "date= " `date`
echo "whoami= " `whoami`
echo "pwd= " `pwd`

echo "Checking OE_License location..."
echo $OE_LICENSE

echo "Checking python interpreter..."
which python

echo "Getting python enviroment details..."



# Start of job commands
"""

# Function to split a list into chunks of a specified size
def chunk_list(input_list, chunk_size):
    for i in range(0, len(input_list), chunk_size):
        yield input_list[i:i + chunk_size]

# Divide the list of file paths into chunks of 6
chunks = list(chunk_list(file_paths, 6))

# Create a job file for each chunk
for i, chunk in enumerate(chunks):
    # Define job file name
    job_file_name = f"omega_job_{i + 1}.sb"

    # Define the output filename based on the job file name
    output_filename = os.path.splitext(job_file_name.split("/")[-1])[0] + f".%j.%N.out"
    # Replace placeholders in the submit template with actual values
    job_file_content = submit_template.format(job_name=job_file_name, output_filename=output_filename) + "\n"

    # Append the command with file paths to the job file content
    for file_path in chunk:
        # Define the output name based on the input file name
        output_name = os.path.splitext(os.path.basename(file_path))[0] + "__oeomega.oeb"

        # Define the command template with input and output paths
        command_template = f"/home/millers7/projects/openeye/bin/oeomega fastrocs -in {file_path} -out /scratch/<USER>/job_${{SLURM_JOBID}}/{output_name} -prefix /scratch/<USER>/job_${{SLURM_JOBID}}/ -flipper_maxCenters 3 -maxConfs 10 -warts true -commentEnergy -strict false && cp /scratch/<USER>/job_${{SLURM_JOBID}}/{output_name} /path/to/Enamine_NP_library_oeomega_fastrocs_output/"

        command = command_template
        job_file_content += command + "\n"

    # Write the job file content to a file
    with open(job_file_name, "w") as job_file:
        job_file.write(job_file_content)

    print(f"Created job file: {job_file_name}")

print("Job files created successfully.")

