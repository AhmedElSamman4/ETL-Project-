import pandas as pd

def extract_from_csv(file):
    df= pd.read_csv(file)
    return df
