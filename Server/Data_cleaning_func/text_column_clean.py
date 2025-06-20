

####   
import streamlit as st
import pandas as pd
import numpy as np  
import re
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer



#####    clean text columns 
def clean_text_columns(df):
    def clean_text(val):
        if isinstance(val, str):
            val = val.strip().lower()
            val = re.sub(r"^['\"]|['\"]$", "", val)  # remove leading/trailing quotes
        return val

    for col in df.columns:
        if df[col].dtype == "object" or pd.api.types.is_string_dtype(df[col]):
            df[col] = df[col].apply(clean_text)

    return df  


