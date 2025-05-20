

import pandas as pd
import numpy as np  
import streamlit as st


from sklearn.impute import SimpleImputer,KNNImputer
from sklearn.compose import ColumnTransformer





# 🧠 Utility function to impute categorical columns
def impute_categorical_column(df, method="Mode"):
    """
    Impute missing values in categorical columns using various methods.
    """
    for col in df.columns:
        if df[col].isnull().sum() > 0:
            if method == "Mode":
                mode_val = df[col].mode()
                if not mode_val.empty:
                    df[col].fillna(mode_val[0], inplace=True)
                else:
                    df[col].fillna("unknown", inplace=True)
            elif method == "Constant":
                df[col].fillna("missing", inplace=True)
            elif method == "Forward Fill":
                df[col].fillna(method='ffill', inplace=True)
            elif method == "Backward Fill":
                df[col].fillna(method='bfill', inplace=True)
            else:
                df[col].fillna("unknown", inplace=True)
    return df

 ####### 🔧 Main imputation function ######


def impute_missing_value(df: pd.DataFrame):
    """
    Imputes missing values:
    - Numeric: Median + missing indicators
    - Categorical: Various user-chosen methods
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

    st.subheader("🛠 Imputation Settings")

    # 📌 Numeric Imputation

    
    method = st.selectbox("Select imputation method", options=["mean", "median", "KNN"])
    if method == "mean":
        imputer = SimpleImputer(strategy='mean', add_indicator=True)
    elif method == "median":
        imputer = SimpleImputer(strategy='median', add_indicator=True)
    elif method == "KNN":
        imputer = SimpleImputer(strategy='median', add_indicator=True)

    numeric_data = imputer.fit_transform(df[numeric_cols])
    

    # 📌 Categorical Imputation Method
    cat_impute_method = st.selectbox(
        "Choose method for imputing missing categorical values:",
        ["Mode", "Constant", "Forward Fill", "Backward Fill"]

    )
    if cat_impute_method == "Select...":
        st.warning("Please select a categorical imputation method.")
        return None, None, None, None

    categorical_df = df[categorical_cols].copy()
    categorical_df = impute_categorical_column(categorical_df, method=cat_impute_method)

    
    # 🧩  Build numeric column names (with missing indicators)
    
    numeric_output_cols = numeric_cols.copy()
    indicator_support = imputer.indicator_.features_
    missing_indicator_cols = [f"{numeric_cols[i]}_missing" for i in indicator_support]
    numeric_output_cols += missing_indicator_cols


    # Create DataFrames
    numeric_df = pd.DataFrame(numeric_data, columns=numeric_output_cols)
    categorical_df = pd.DataFrame(categorical_df, columns=categorical_cols)

    return  numeric_df, categorical_df, method, cat_impute_method


