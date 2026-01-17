import os

def split_sdf(input_filename, chunk_size=100000):
    with open(input_filename, 'r') as infile:
        sdf_data = infile.read().split('$$$$')

    if not os.path.exists('output_chunks'):
        os.makedirs('output_chunks')

    num_chunks = len(sdf_data) // chunk_size + (1 if len(sdf_data) % chunk_size != 0 else 0)

    for i in range(num_chunks):
        chunk_start = i * chunk_size
        chunk_end = (i + 1) * chunk_size
        chunk_data = '$$$$'.join(sdf_data[chunk_start:chunk_end])

        output_filename = f'output_chunks/chunk_{i + 1}.sdf'
        with open(output_filename, 'w') as outfile:
            outfile.write(chunk_data)

    print(f'Successfully split the SDF file into {num_chunks} chunks.')

if __name__ == '__main__':
    input_sdf_file = 'shape_compiled.sdf'  # Replace with the path to your input SDF file
    split_sdf(input_sdf_file)

