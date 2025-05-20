

import pandas as pd
import numpy as np  
import streamlit as st


from sklearn.impute import SimpleImputer,KNNImputer
from sklearn.compose import ColumnTransformer




######This function will does imputing missing value with meadian and creating missing indicator  

##### 
def impute_missing_value(df: pd.DataFrame):
    """
    Imputes missing values:
    - Numeric: Median + missing indicators
    - Categorical: 'Unknown' for missing values
    Returns separate DataFrames for numeric and categorical columns.

    Parameters:
        df (pd.DataFrame): Input DataFrame

    Returns:
        numeric_df (pd.DataFrame): Imputed numeric DataFrame
        categorical_df (pd.DataFrame): Imputed categorical DataFrame
    """ 
    # Separate columns
    numeric_cols = df.select_dtypes(include='number').columns.tolist()
    categorical_cols = df.select_dtypes(exclude='number').columns.tolist()  
     
    method = st.selectbox("Select imputation method", options=["mean", "median"])
    if method == "mean":
        imputer = SimpleImputer(strategy='mean', add_indicator=True)
    elif method == "median":
        imputer = SimpleImputer(strategy='median', add_indicator=True)


    # Define imputers
    
    categorical_imputer = SimpleImputer(strategy='constant', fill_value='Unknown')

    # Apply imputers 
    if numeric_cols is not None:

        numeric_data = imputer.fit_transform(df[numeric_cols]) 
        # Build numeric column names (with missing indicators)
        numeric_output_cols = numeric_cols.copy()
        indicator_support = imputer.indicator_.features_
        missing_indicator_cols = [f"{numeric_cols[i]}_missing" for i in indicator_support]
        numeric_output_cols += missing_indicator_cols
       


    # Create DataFrames
    numeric_df = pd.DataFrame(numeric_data, columns=numeric_output_cols)

    if categorical_cols is not None:

        categorical_data = categorical_imputer.fit_transform(df[categorical_cols]) 
        categorical_df = pd.DataFrame(categorical_data, columns=categorical_cols)
       
    
    
   

    return numeric_df, categorical_df


