import pandas as pd

def clean_students(df):
    result=df.copy().drop_duplicates()
    result["mark"]=pd.to_numeric(result["mark"],errors="coerce")
    median=result["mark"].median()
    result["mark"]=result["mark"].fillna(median)
    return result
