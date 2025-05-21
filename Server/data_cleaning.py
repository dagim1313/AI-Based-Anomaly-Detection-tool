import streamlit as st
import pandas as pd
import numpy as np  
import re

from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer

from Server.Data_cleaning_func.non_standard_null import clean_non_standard_nulls
from Server.Data_cleaning_func.auto_standard_date import auto_standardize_dates
from Server.Data_cleaning_func.impute_missing_value import impute_missing_value 
from Server.Data_cleaning_func.text_column_clean import clean_text_columns 
from Server.Data_cleaning_func.highmissing_imbalance import highmissing_imbalance



def data_cleaning(df): 
    if df is None:
        st.warning("Please upload a dataset to proceed.")
        return None, None

        
    st.subheader("🧹 Data Cleaning Options")
    cleaning_steps = st.multiselect(
        "Select cleaning steps to apply:",
        ["Leave Data As-Is", 
         "Handle Non-Standard Nulls", 
         "Standardize Date Columns", 
         "Clean Text Columns", 
         "Impute Missing Values",
         "Remove High-Missing or Imbalanced Columns"
           ]
        # default=["Handle Non-Standard Nulls", "Standardize Date Columns", "Clean Text Columns", "Impute Missing Values"]
    )
    # 👉 Skip all cleaning steps if "Leave Data As-Is" is selected
    if "Leave Data As-Is" in cleaning_steps:
        numeric_df = df.select_dtypes(include=['number'])
        categorical_df = df.select_dtypes(exclude=['number'])
        return numeric_df, categorical_df
        
    st.write("###")

    # 🔄 Begin Cleaning
    cleaned = df.copy()


    # Step 1: Clean non-standard nulls
    if "Handle Non-Standard Nulls" in cleaning_steps:
        cleaned = clean_non_standard_nulls(cleaned)
        if cleaned is not None:
            st.success("Handled non-standard missing values.")

    # Step 2: Standardize date columns
    if "Standardize Date Columns" in cleaning_steps:
        cleaned, detected_dates = auto_standardize_dates(cleaned)
        if detected_dates:
            st.success(f"Standardized date columns: {', '.join(detected_dates)}")

    # Step 3: Clean text columns
    if "Clean Text Columns" in cleaning_steps:
        cleaned = clean_text_columns(cleaned)
        if cleaned is not None:
            st.success("Cleaned text columns: lowercased and stripped special characters.")

    #### Handling Highly Imbalance Data 

    # Step 3.5: Remove high-missing or imbalanced columns
    if "Remove High-Missing or Imbalanced Columns" in cleaning_steps:
        cleaned = highmissing_imbalance(cleaned)
        


    # Step 4: Impute missing values
    # 🧠 Impute numeric and categorical (uses dropdowns internally)
    if "Impute Missing Values" in cleaning_steps:
        numeric_df, categorical_df, num_method, cat_method = impute_missing_value(cleaned)
        st.success(f"Imputed numeric values with **{num_method}** strategy.")
        st.success(f"Imputed categorical values with **{cat_method}** strategy.")
    else:
        numeric_df = df.select_dtypes(include=['number'])
        categorical_df = df.select_dtypes(exclude=['number'])

    return numeric_df, categorical_df
    
 
                
        


    
