import pandas as pd


def extract_data():
    df=pd.read_json(r"C:\Users\91833\Downloads\flat_sales_transactions.json")

    return df
print(extract_data())
