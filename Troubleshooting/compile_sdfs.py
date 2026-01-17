import os
import sys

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

if __name__ == "__main__":
    # Check if the correct number of command-line arguments is provided
    if len(sys.argv) != 3:
        print("Usage: python script.py input_directory output_file")
        sys.exit(1)

    # Get input directory and output file from command-line arguments
    input_directory = sys.argv[1]
    output_file = sys.argv[2]

    # Check if the input directory exists
    if not os.path.exists(input_directory):
        print(f"Error: Input directory '{input_directory}' does not exist.")
        sys.exit(1)

    # Call the function to concatenate SDF files
    concatenate_sdf_files(input_directory, output_file)

