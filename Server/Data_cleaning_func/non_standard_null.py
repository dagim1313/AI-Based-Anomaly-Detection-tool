
import numpy as np

######   A functions that cleans a non standard null values
def clean_non_standard_nulls(df):

    """Replace common non-standard null values across all columns with np.nan."""
    non_standard_nulls = ['-', 'N/A', 'n/a', 'NA', 'na', 'null', 'NULL', 'None', '', ' ','---','--','----']
    df.replace(non_standard_nulls, np.nan, inplace=True)
    return df