# Enamine_library_parameterization
Download, parse, and parameterize large sections of the ENAMINE library for rapid GPU fastROCS screening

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

#Prepare Library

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




