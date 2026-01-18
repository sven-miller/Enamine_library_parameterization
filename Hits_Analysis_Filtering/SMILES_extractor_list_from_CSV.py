import csv
import argparse

def search_and_write(input_file_names, input_csv, output_csv):
    # Read the list of names from the input file
    with open(input_file_names, 'r') as names_file:
        names = names_file.read().splitlines()

    # Open the input CSV file for reading
    with open(input_csv, 'r') as csvfile:
        reader = csv.DictReader(csvfile)
        
        # Find matches and store matching rows
        matching_rows = [row for row in reader if row['Molecule Name'] in names]

    # Write matching rows to the output CSV file
    with open(output_csv, 'w', newline='') as outfile:
        fieldnames = reader.fieldnames
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        
        # Write header
        writer.writeheader()

        # Write matching rows
        writer.writerows(matching_rows)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Search CSV file for matching molecule names.")
    parser.add_argument("--input_file_names", required=True, help="Path to the file containing names to search.")
    parser.add_argument("--input_csv", required=True, help="Path to the input CSV file.")
    parser.add_argument("--output_csv", required=True, help="Path to the output CSV file.")

    args = parser.parse_args()

    search_and_write(args.input_file_names, args.input_csv, args.output_csv)

