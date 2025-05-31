

import pandas as pd
import numpy as np  
import streamlit as st

from sklearn.impute import SimpleImputer,KNNImputer
from sklearn.compose import ColumnTransformer


  

def impute_categorical_column(df, method="Mode"):
    for col in df.columns:
        if method == "Mode":
            df[col].fillna(df[col].mode()[0], inplace=True)
        elif method == "Constant":
            df[col].fillna("Missing", inplace=True)
        elif method == "Forward Fill":
            df[col].fillna(method='ffill', inplace=True)
        elif method == "Backward Fill":
            df[col].fillna(method='bfill', inplace=True)
    return df


def impute_missing_value(df: pd.DataFrame):
    """
    Imputes missing values:
    - Numeric: Median/Mean/KNN with optional missing indicators
    - Categorical: Mode/Constant/Forward/Backward Fill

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
    use_indicator = st.checkbox("Add missing indicator columns?", value=True)

    if method in ["mean", "median"]:
        imputer = SimpleImputer(strategy=method, add_indicator=use_indicator)
    elif method == "KNN":
        if use_indicator:
            st.warning("KNNImputer does not support `add_indicator`. Missing indicator will be ignored.")
        imputer = KNNImputer(n_neighbors=3)

    numeric_data = imputer.fit_transform(df[numeric_cols])
    
    # 🧩 Build numeric column names
    numeric_output_cols = numeric_cols.copy()
    if method in ["mean", "median"] and use_indicator:
        indicator_support = imputer.indicator_.features_
        missing_indicator_cols = [f"{numeric_cols[i]}_missing" for i in indicator_support]
        numeric_output_cols += missing_indicator_cols

    numeric_df = pd.DataFrame(numeric_data, columns=numeric_output_cols)

    # 📌 Categorical Imputation Method
    cat_impute_method = st.selectbox(
        "Choose method for imputing missing categorical values:",
        ["Mode", "Constant", "Forward Fill", "Backward Fill"]
    )

    categorical_df = df[categorical_cols].copy()
    categorical_df = impute_categorical_column(categorical_df, method=cat_impute_method)
    categorical_df = pd.DataFrame(categorical_df, columns=categorical_cols)

    return numeric_df, categorical_df, method, cat_impute_method
