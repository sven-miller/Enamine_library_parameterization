# Enamine_library_parameterization
Download, parse, and parameterize large sections of the ENAMINE library for rapid GPU fastROCS screening

#Download ENAMINE REAL Space

python enamine_library_download_template.py
update: 
line 51 with USER and PASSWORD
line 60 '/path/to/local/directory/' 

mkdir -p /path/to/parquet_out

python er_real_csv_append_and_convert_parquet.py \
  /path/to/Enamine_REAL_*.cxsmiles.bz2 \
  /path/to/parquet_out

mkdir -p /path/to/smi_out

python updated_parquet_NP_MH_2.py

Alternatively
sbatch updated_parquet_NP_MH.sb
