import pandas as pd 
import glob as g 
import xml.etree.ElementTree as ET 
from datetime import datetime

def extract_from_json(file):
    df= pd.read_json(file, lines=True)
    return df