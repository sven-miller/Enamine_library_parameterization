import pandas as pd
import os
import sys

def filter_and_sort_csv(input_csv_path, output_dir):
    # Read the CSV file into a pandas DataFrame
    df = pd.read_csv(input_csv_path)

    # Define the filtering criteria
    caco2_criteria = df['Caco-2'] > -5.15
    mdck_criteria = df['MDCK'] > 2.0E-06
    pgp_inh_criteria = df['Pgp-inh'] >= 0
    pgp_sub_criteria = df['Pgp-sub'] >= 0

    # Apply the filtering criteria to the DataFrame
    filtered_df = df[caco2_criteria & mdck_criteria]

    # Calculate the new 'Pgp_product' column
    filtered_df.loc[:, 'Pgp_product'] = (filtered_df['Pgp-inh'] + 1) * (filtered_df['Pgp-sub'] + 1)
    
    # Sort the DataFrame based on the 'Pgp_product' column
    sorted_df = filtered_df.sort_values(by='Pgp_product')

    # Create the output directory if it does not exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Generate the output CSV filename based on the input file
    input_filename = os.path.splitext(os.path.basename(input_csv_path))[0]
    output_csv_filename = f"{input_filename}_pass_Pgp_sorted.csv"

    # Construct the full output file path
    output_csv_path = os.path.join(output_dir, output_csv_filename)

    # Write the sorted DataFrame to the output CSV file
    sorted_df.to_csv(output_csv_path, index=False)

    print(f"Filtered and sorted data has been saved to {output_csv_path}")

if __name__ == "__main__":
    # Check if the correct number of command-line arguments is provided
    if len(sys.argv) != 3:
        print("Usage: python script.py <input_csv_path> <output_dir>")
        sys.exit(1)

    # Extract input and output directory from command-line arguments
    input_csv_path = sys.argv[1]
    output_dir = sys.argv[2]

    # Call the filter_and_sort_csv function with the provided file paths
    filter_and_sort_csv(input_csv_path, output_dir)

