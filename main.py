import glob as g
import pandas as pd
from Extract.csv_extractor import extract_from_csv
from Extract.json_extractor import extract_from_json
from Extract.xml_extractor import extract_from_xml
from Transform.transform import transform
from Load.load import load
from Utils.logger import log

# Paths
target_file = r"Data/processed/processed_data.csv"
log_file = r"C:\Users\Msi ETC\Documents\logs\etl_log.txt"

def extract_all():
    csv_files = g.glob(r"Data/raw/*.csv")
    json_files = g.glob(r"Data/raw/*.json")
    xml_files = g.glob(r"Data/raw/*.xml")

    dfs = []
    for file in csv_files:
        dfs.append(extract_from_csv(file))
    for file in json_files:
        dfs.append(extract_from_json(file))
    for file in xml_files:
        dfs.append(extract_from_xml(file))

    df = pd.concat(dfs, axis=0, ignore_index=True)
    return df

if __name__ == "__main__":
    log('ETL process started', log_file)
    data = extract_all()
    print(data)
    log('Data extraction completed', log_file)
    data = transform(data)
    log('Data transformation completed', log_file)
    load(data, target_file)
    log('Data loading completed', log_file)
    log('ETL process finished', log_file)
