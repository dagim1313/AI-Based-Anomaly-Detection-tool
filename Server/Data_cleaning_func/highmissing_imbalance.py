import streamlit as st
import numpy as np
import pandas as pd

def highmissing_imbalance(df):
    """
    Display checkboxes and user-defined thresholds in Streamlit for data cleaning options.
    
    Parameters:
        df (pd.DataFrame): The input DataFrame.
    
    Returns:
        pd.DataFrame: The cleaned DataFrame.
    """
    cleaned_df = df.copy()

    st.write("## High Missing and Imbalance Column Removal")

    # User-defined threshold for missing values
    remove_missing = st.checkbox("Remove columns with high missing values")
    if remove_missing:
        missing_threshold = st.slider(
            "Select missing value threshold (percentage of missing values to drop a column)",
            min_value=0.0, max_value=1.0, value=0.5, step=0.05
        )
        missing_ratios = cleaned_df.isnull().mean()
        dropped_missing_cols = missing_ratios[missing_ratios > missing_threshold].index.tolist()
        cleaned_df.drop(columns=dropped_missing_cols, inplace=True)

        st.success(f"Removed {len(dropped_missing_cols)} column(s) with > {missing_threshold:.0%} missing values.")
        if dropped_missing_cols:
            st.write("**Dropped columns due to missing values:**")
            st.code(", ".join(dropped_missing_cols))

    # User-defined threshold for imbalance
    remove_imbalance = st.checkbox("Remove highly imbalanced categorical features")
    if remove_imbalance:
        imbalance_threshold = st.slider(
            "Select imbalance threshold (max percentage for a single category to be considered imbalanced)",
            min_value=0.5, max_value=1.0, value=0.7, step=0.05
        )
        cat_cols = cleaned_df.select_dtypes(include='object').columns
        dropped_imbalance_cols = []
        for col in cat_cols:
            top_freq = cleaned_df[col].value_counts(normalize=True).iloc[0]
            if top_freq > imbalance_threshold:
                dropped_imbalance_cols.append(col)
        cleaned_df.drop(columns=dropped_imbalance_cols, inplace=True)

        st.success(f"Removed {len(dropped_imbalance_cols)} imbalanced categorical column(s).")
        if dropped_imbalance_cols:
            st.write("**Dropped imbalanced categorical columns:**")
            st.code(", ".join(dropped_imbalance_cols))

    return cleaned_df
