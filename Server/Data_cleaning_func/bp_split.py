


import pandas as pd
import re



def split_bp_column(df):
    

    bp_pattern = re.compile(r'^\s*\d{2,3}\s*/\s*\d{2,3}\s*$')

    # Try to automatically find the BP column
    candidate_column = None
    for col in df.columns:
        if df[col].dtype == object or pd.api.types.is_string_dtype(df[col]):
            sample_values = df[col].dropna().astype(str).head(10)
            if sample_values.apply(lambda x: bool(bp_pattern.match(x))).any():
                candidate_column = col
                break

    if candidate_column:
        bp_split = df[candidate_column].dropna().astype(str).str.split('/', expand=True)
        df['Systolic_BP'] = pd.to_numeric(bp_split[0].str.strip(), errors='coerce')
        df['Diastolic_BP'] = pd.to_numeric(bp_split[1].str.strip(), errors='coerce')
        df = df.drop(columns=[candidate_column])
    
        
    return df