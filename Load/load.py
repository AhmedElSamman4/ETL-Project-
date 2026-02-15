import pandas as pd
import os

def load(data, target_file):
    os.makedirs(os.path.dirname(target_file), exist_ok=True)
    data.to_csv(target_file, index=False)
