import os

def concatenate_sdf_files(input_directory, output_file):
    # List all files in the input directory
    sdf_files = [f for f in os.listdir(input_directory) if f.endswith('.sdf')]

    # Sort the list of files to concatenate them in order
    sdf_files.sort()

    # Open the output file in binary mode
    with open(output_file, 'wb') as output_sdf:
        for sdf_file in sdf_files:
            # Open each input SDF file in binary mode
            with open(os.path.join(input_directory, sdf_file), 'rb') as input_sdf:
                # Read the content of the input SDF file and write it to the output file
                output_sdf.write(input_sdf.read())

    print(f'Concatenation completed. Output file: {output_file}')

# Specify the input directory containing SDF files
input_directory = '/home/millers7/projects/NP_Enamine_screen/NP_screen/Taxol_sdf_bank_pharmacophore_remodel/tanimoto_combo/'

# Specify the output file name
output_file = './tanimoto_combo/compiled.sdf'

# Call the function to concatenate SDF files
concatenate_sdf_files(input_directory, output_file)

