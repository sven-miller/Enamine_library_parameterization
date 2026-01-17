import os
import shutil
import argparse

def copy_files(source_files, destination_directory):
    # Create the destination directory if it doesn't exist
    if not os.path.exists(destination_directory):
        os.makedirs(destination_directory)

    for file in source_files:
        source_path = file
        destination_path = os.path.join(destination_directory, os.path.basename(file))

        # Copy the file to the destination directory
        shutil.copy2(source_path, destination_path)
        print(f"Copied: {os.path.basename(file)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Copy files from a list to a destination directory.")
    parser.add_argument("source_files", nargs="+", help="List of source files to copy")
    parser.add_argument("destination_directory", help="Destination directory")

    args = parser.parse_args()

    copy_files(args.source_files, args.destination_directory)

