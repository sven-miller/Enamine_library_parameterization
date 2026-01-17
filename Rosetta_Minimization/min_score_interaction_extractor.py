import os
import csv
import sys

def process_pdb_file(file_path):
    interaction_energy = None
    interactions_count = 0

    with open(file_path, 'r') as file:
        within_interaction_block = False
        for line in file:
            if '# Interaction energy:' in line:
                # Assuming the value is present after the colon
                interaction_energy = line.split(':')[-1].strip()
            elif 'ACC_CHAIN ACC_RES ACC_NUM ACC_ATOM DON_CHAIN DON_RES DON_NUM DON_ATOM' in line:
                within_interaction_block = True
            elif within_interaction_block and line.strip() == '':
                within_interaction_block = False
            elif within_interaction_block:
                interactions_count += 1

    return interaction_energy, interactions_count

def search_and_write_to_csv(directory_path, output_csv):
    with open(output_csv, 'w', newline='') as csv_file:
        csv_writer = csv.writer(csv_file)
        csv_writer.writerow(['Name', 'Score', 'Interactions'])

        for filename in os.listdir(directory_path):
            if filename.endswith('.pdb'):
                file_path = os.path.join(directory_path, filename)
                interaction_energy, interactions_count = process_pdb_file(file_path)
                if interaction_energy is not None:
                    csv_writer.writerow([filename, interaction_energy, interactions_count])

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python script.py <directory_path> <output_csv>")
        sys.exit(1)

    directory_path = sys.argv[1]
    output_csv = sys.argv[2]

    search_and_write_to_csv(directory_path, output_csv)

