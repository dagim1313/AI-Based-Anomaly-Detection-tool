
import pandas as pd
 








#####  auto standardizaed date column 
def auto_standardize_dates(df, threshold=1):
    detected_date_cols = []

    for col in df.columns:
        if df[col].dtype in ["object", "string"]: 
            # Try to convert to datetime
            converted = pd.to_datetime(df[col], errors='coerce', dayfirst=True)
            non_null_ratio = converted.notnull().mean()
            num_unique_dates = converted.dropna().nunique()

            # Only convert if enough values are valid dates AND multiple unique dates exist
            if non_null_ratio >= threshold and num_unique_dates >= 2:
                df[col] = converted
                detected_date_cols.append(col)

    return df, detected_date_cols
