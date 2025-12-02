import pandas as pd
import re

def transform_data(df):
    filter_data=df[df["sale_amount"] > 50]
    df["product_name"]=df["product_name"].astype(str).str.strip().str.title()
    df=df.dropna(subset=["product_name", "customer_id"], how = "all")
    df["sale_date"]= pd.to_datetime(df["sale_date"], errors='coerce')
    df["sale_amount"]= pd.to_numeric(df["sale_amount"], errors='coerce')

    df=df.drop_duplicates(subset="customer_id", keep="first")
    df=df.drop_duplicates(subset="sale_date", keep='first')

    df["sale_category"]= df["sale_amount"].apply(
        lambda x: "budget" if 50 <= x <= 100
        else "midrange" if 100 <= x <= 300
        else "premium" if x > 300 
        else "below-50"
    )

    df["discount_eligible"]= df["sale_amount"].apply(
        lambda x: "yes" if x > 200 else "no"
    )

    df.to_csv("cleaned_data.csv")

    return df
    
   

  


