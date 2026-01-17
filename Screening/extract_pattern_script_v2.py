import re
import sys

def extract_pattern(input_filename, output_filename):
    pattern = re.compile(r'(m_|s_)(\d+____\d+____\d+____\d+_\d_\d).*_exemplar.pdb')
    output_list = []

    try:
        with open(input_filename, 'r') as input_file:
            for line in input_file:
                match = pattern.search(line)
                if match:
                    extracted_pattern = f"{match.group(1)}{match.group(2)}"
                    output_list.append(extracted_pattern)

        with open(output_filename, 'w') as output_file:
            for name in output_list:
                output_file.write(name + '\n')

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python script.py input_file output_file")
        sys.exit(1)

    input_file_path = sys.argv[1]
    output_file_path = sys.argv[2]

    extract_pattern(input_file_path, output_file_path)

print("Extraction completed successfully.")

