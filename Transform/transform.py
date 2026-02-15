import pandas as pd

def transform(data):
    if 'price' in data.columns:
        data['price'] = pd.to_numeric(data['price'], errors='coerce').round(2)
    if 'amount' in data.columns:
        data['amount'] = pd.to_numeric(data['amount'], errors='coerce').round(2)
    return data
