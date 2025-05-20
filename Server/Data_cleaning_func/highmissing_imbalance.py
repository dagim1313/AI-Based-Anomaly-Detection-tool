import streamlit as st
import pandas as pd 
import numpy as np



import streamlit as st
import pandas as pd



def highmissing_imbalance(df, imbalance_threshold=0.95):
    """
    Display checkboxes in Streamlit for data cleaning options.
    
    Parameters:
        df (pd.DataFrame): The input DataFrame.
        imbalance_threshold (float): Threshold for imbalance in categorical data.
    
    Returns:
        pd.DataFrame: The cleaned DataFrame.
    """
   

    cleaned_df = df.copy()

    # Option to remove columns with > 50% missing values
    if st.checkbox("Remove columns with > 50% missing values"):
        missing_threshold = 0.5
        missing_ratios = cleaned_df.isnull().mean()
        dropped_missing_cols = missing_ratios[missing_ratios > missing_threshold].index.tolist()
        
        cleaned_df = cleaned_df.drop(columns=dropped_missing_cols)

        st.success(f"Removed {len(dropped_missing_cols)} column(s) with > 50% missing values.")
        if dropped_missing_cols:
            st.write("**Dropped columns due to missing values:**")
            st.code(", ".join(dropped_missing_cols))

    # Option to remove highly imbalanced categorical columns
    if st.checkbox("Remove highly imbalanced categorical features"):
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

import streamlit as st
import pandas as pd 
import numpy as np



import streamlit as st
import pandas as pd



def highmissing_imbalance(df, imbalance_threshold=0.95):
    """
    Display checkboxes in Streamlit for data cleaning options.
    
    Parameters:
        df (pd.DataFrame): The input DataFrame.
        imbalance_threshold (float): Threshold for imbalance in categorical data.
    
    Returns:
        pd.DataFrame: The cleaned DataFrame.
    """
   

    cleaned_df = df.copy()

    # Option to remove columns with > 50% missing values
    if st.checkbox("Remove columns with > 50% missing values"):
        missing_threshold = 0.5
        missing_ratios = cleaned_df.isnull().mean()
        dropped_missing_cols = missing_ratios[missing_ratios > missing_threshold].index.tolist()
        
        cleaned_df = cleaned_df.drop(columns=dropped_missing_cols)

        st.success(f"Removed {len(dropped_missing_cols)} column(s) with > 50% missing values.")
        if dropped_missing_cols:
            st.write("**Dropped columns due to missing values:**")
            st.code(", ".join(dropped_missing_cols))

    # Option to remove highly imbalanced categorical columns
    if st.checkbox("Remove highly imbalanced categorical features"):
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
