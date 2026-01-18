[Enamine_library_parametrization]
HPC optimized parametrization of the Enamine library for GPU-enabled fastROCS screening and subsequent hits analysis/extraction

#Paths will need to be updated

cd ~/Enamine_library_parametrization/Enamine_library_prep

#Download ENAMINE REAL Space

create -f Erparq.yml
conda activate Erparq

python enamine_library_download_template.py


[NOTES]:
line 36: you can choose to break up into multiple downloads by specifying subdirectories here (suggest copying and renaming each sub-section download *.py script differently for submission)
lines 50/51: change login info as needed
line 57: file extensions you want to download
line 60: where on Expanse you want files to go
line 51 with USER and PASSWORD
line 60 '/path/to/local/directory/'


**You can also use line 57 to only download files with desired MW or LogP of *.cxsmiles.bz2 file names before going to next step
** A jupyter notebook of the download script is also included if you want to test things interactively


#Convert_to_parquet
mkdir -p /path/to/parquet_out

er_real_csv_append_and_convert_parquet.py  #does the actual converting
er_real_csv_append_and_convert_parquet_submit_template.sb #slurm script for submitting a job

python er_real_csv_append_and_convert_parquet.py \
  /path/to/Enamine_REAL_*.cxsmiles.bz2 \
  /path/to/parquet_out

[NOTES]:
- Enamine tends to chunk up data differently on a routine basis so line 21 in er_real_csv_append_and_convert_parquet.py may need to be modified to reflect the naming scheme for column headings

- line 23 needs to reflect YOUR conda enviornment name in er_real_csv_append_and_convert_parquet_submit_template.sb  #mine was ERparq (see above)

$ for i in submit_* ; do echo ‘sbatch ‘$i’’; done > parquet_batch_submit.sh

#Physicochemical_filtering

conda -f duckdb.yml
conda activate duckdb

mkdir -p /path/to/smi_out

python physicochemical_parquet_filter.py

Alternatively
sbatch physicochemical_parquet_filter_job.sb

[Prepare Library]
cd ~/Enamine_library_parametrization/Screening/prep
[Create Tautomers]
conda create -f RNN.yml
conda activate RNN

https://docs.eyesopen.com/toolkits/python/quacpactk/examples_summary_getreasonabletautomers.html

python getreasonabletautomers_warts_4max.py

(create jobs)
#update paths
mkdir Enamine_library_tautomer_output

#update paths
python final_getrasonabletautomer_job_printer.py

$ for i in tautomer_job_* ; do echo ‘sbatch ‘$i’’; done > tautomer_submit.sh
$bash tautomer_submit.sh

[Set Charge] 
https://docs.eyesopen.com/toolkits/cpp/quacpactk/examples_summary_setreasonablechargestate.html

python setreasonablechargestate.py

(create jobs)
mkdir Enamine_library_fixpka_output

#update paths
python final_setreasonablechargestate_job_printer.py

$ for i in fixpka_job_* ; do echo ‘sbatch ‘$i’’; done > fixpka_submit.sh
$bash fixpka_submit.sh

[Generate Conformers]
(install openeye)
$conda install -c openeye openeye-toolkits

(plus the Openeye applications)
https://www.eyesopen.com/download-links?submissionGuid=5bc31ae0-e0c4-47b3-b2de-53569707b912

##Navigate to Applications
##start to down the OpenEye-applications-<VERSION>.tar.gz
##copy <LINK> 
$wget ‘<LINK>’
$tar -xzf download

(create jobs)
#update paths
python final_fastrocs_omega_job_printer_local_node.py

$ for i in omega_job_* ; do echo ‘sbatch ‘$i’’; done > omega_submit.sh
$bash omega_submit.sh

https://docs.eyesopen.com/toolkits/python/fastrocstk/tutorials/Tutorial_2_Database_Preparation/database_prep.html


mkdir Enamine_library_oeomega_fastrocs_compressed

#update paths
python final_fastrocs_compression_job_printer.py

$ for i in fastROCS_compression_job_* ; do echo ‘sbatch ‘$i’’; done > fastROCS_compress_submit.sh
$bash fastROCS_compress_submit.sh

- Proceed with ROCS screening

[fastROCS Screening]
cd ~/Enamine_library_parametrization/Screening/fastROCS_screen

mkdir ROCS_screening_output

#update paths
python ROCS_screen_job_printer.py

sbatch rocs_batch_submit.sb

- Example of low throughput rocs screen command ROCS_sdf_screen_command.txt


[ROCS Screening Analysis]

Had ~394k chunks (@~5k chunks/GPU in 48hrs) becamse 394k sdf_files with top 25 hits, 
[Extract sdfs from sorted CSVs]
extract scores and SMILES from SDF output files from fastROCS screen

cd ~/Enamine_library_parametrization/Hits_Analysis_Filtering/
*make a list of all directories in output from ROCS screen 
$ls /path/to/ROCS_output_DIR/* > output_directories.txt

python final_fast_rocs_screen_parser_job.py
$ for i in parser_job_* ; do echo ‘sbatch ‘$i’’; done > parser_job_submit.sh
$bash parser_job_submit.sh

will read through all files at input directory and create output csv with ~10M compounds (based off selection, i.e., TanimotoCombo)

[Extract sdfs from sorted CSVs]

python ~/Enamine_library_parametrization/Hits_Analysis_Filtering/sdf_extraction_script_numbered_output_auto_sort.py  <CSV_file_path> < reference_sdf_directory_path> <output_directory_path> --rows <100000>

$ for i in extraction_job_* ; do echo ‘sbatch ‘$i’’; done > extraction_job_submit.sh
$sbatch extraction_job_submit.sh

-Will extract the top 100k scores and copy those sdf files for additional modeling

(submit as jobs)

Enamine_library_parametrization/Hits_Analysis_Filtering/sdf_extraction_processing/fast_rocs_screen_parser_job.py
      
      -Need to specify input CSV files from parsed step and SDF output file from fastROCS screen
      -Can also switch to sdf_extraction_script_numbered_output_auto_sort_numbered.py if numbered sdf outputs are desired
-Can sort by Combo, Color, and Shape then put each output into unique named output_directories

[Extract SMILES from CSVs]

python SMILES_extractor_list_from_CSV.py --input_file_names /path/to/hits_names_list.txt --input_csv /path/to/large_scale_ROCS_screen/parser_outputs/PARSER_CSV_OUTPUT.csv --output_csv /path/to/large_scale_ROCS_screen/parser_outputs/Extracted_SMILES.csv


###Rescreen Hits
Useful for re-scoring using different metric (Tvserky) or narrowing focus to pharmacophore

cd ~/Enamine_library_parametrization/Screening/Secondary_screen

[Cat SDFs from output_directory]

python ~/Enamine_library_parametrization/Screening/Secondary_screen/compile_sdfs.py <directory_with_extracted_SDFs> /path/to/DIR/chunk_output_file.sdf>

**Makes single SDF with molecules from extraction step 


[Chunk SDFs for screening]

python ~/Enamine_library_parametrization/Screening/Secondary_screen/chunk_sdfs.py 
*** Need to change input SDF file at end of python script manually


[Screen]
1st: create ROCS jobs
python ~/Enamine_library_parametrization/Screening/Secondary_screen/classic_ROCS_rescreen_printer.py

Need to manually change: 
Line 5: change to full path of directory where Chunk SDF files are
Line 31/32: path to OElicense and export path
Line 68: naming based off Ref or FitTv screening
Line 74: naming based off Ref or FitTv screening
Line 77: details of ROCS command

**This will output a ROCS job for each chunk of SDFs in previous step

$ for i in fROCS_chunks_rescreen_* ; do echo ‘sbatch ‘$i’’; done > fROCS_chunks_rescreen_submit.sh
$sbatch fROCS_chunks_rescreen_submit.sh



[Post ROCS rescreening]

$for i in *.oeb.gz; do echo '~/path/to/openeye/bin/oeb2sdconf '$i' > '$(basename ${i%.oeb.gz}.sdf)''; done > oeb2sdf_convert.sh

$bash oeb2sdf_convert.sh

#Example oeb2sdconf command
~/path/to/openeye/bin/oeb2sdconf chunk_1__RefTv_hits_1.oeb.gz > chunk_1__RefTv_hits_1.sdf


$python ~/Enamine_library_parametrization/Screening/Secondary_screen/compile_sdfs.py /path/to/chunk_sdf_fROCS_rescreen/  /path/to/compiled_fROCS_rescreen.sdf


$python split_sdf.py compiled_fROCS_rescreen.sdf
- Creates single output directory <compiled_fROCS_rescreen> with all re-screening results as individual SDF

###Proceed with Rosetta Minimization for finalizing protein:ligand modeling

[Rosetta Minimization]

mkdir /path/to/Minimization_output

python minimization_shared_printer.py
- can switch between minimizer.py and minimizer_cofactors.py depending on protein target

(extract Interface Score (I_sc) from minimized structures)

$python min_score_interaction_extractor.py /path/to/Minimization_output/ /path/to/minimized_scores.csv


