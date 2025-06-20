
import os
import pandas as pd
import streamlit as st
from sklearn.preprocessing import LabelEncoder, StandardScaler, RobustScaler, MinMaxScaler
 


def preprocess_data(numeric_df: pd.DataFrame, categorical_df: pd.DataFrame, scale: bool = True) -> pd.DataFrame:
    """
    Scales selected numeric data and label-encodes categorical data based on user input.
    Returns a combined DataFrame of scaled numeric, unscaled numeric, and encoded categorical features.
    """
    numeric_df = numeric_df.copy()
    
    if scale:
        st.subheader("Scale Numeric Data")
        
        # Let user select which columns to scale
        columns_to_scale = st.multiselect("Select numeric columns to scale", numeric_df.columns.tolist())
        
        # Let user choose scaling method
        selemethod = st.selectbox("Select Scaler method", ["Robustscaler", "MinMaxScaler", "Standard Scaler"])

        if selemethod == "Robustscaler":
            scaler = RobustScaler() 
        elif selemethod == "MinMaxScaler":
            scaler = MinMaxScaler()
        elif selemethod == "Standard Scaler":
            scaler = StandardScaler()

        scaled_numeric = numeric_df.copy()
        if columns_to_scale:
            scaled_values = scaler.fit_transform(numeric_df[columns_to_scale])
            scaled_numeric[columns_to_scale] = scaled_values
            st.success(f"Scaled columns: {columns_to_scale} using {selemethod}")
        else:
            st.warning("No columns selected for scaling. Proceeding without scaling.")
    else:
        scaled_numeric = numeric_df.copy()

    # Label encode categorical data
    categorical_df = categorical_df.copy()
    for col in categorical_df.columns:
        le = LabelEncoder()
        categorical_df[col] = le.fit_transform(categorical_df[col].astype(str))

    return pd.concat([scaled_numeric, categorical_df], axis=1)


#####  feature engineering function 
def feature_engineering(numeric_df: pd.DataFrame, categorical_df: pd.DataFrame, file_name: str) -> pd.DataFrame:
    """Displays input data, applies feature engineering, 
    and enables download of the processed data."""
    
    if not numeric_df.empty and not categorical_df.empty:
        col1 , col2 = st.columns(2) 

        with col1:
            st.success("Numeric Columns ")
            st.dataframe(numeric_df.head())
        with col2:
            st.success("Categorical  Columns ")
            st.dataframe(categorical_df.head())


    # Feature engineering toggle
        apply_fe = st.radio("Apply Feature Engineering?", ["Yes", "No"], horizontal=True)
        
        # Run preprocessing
        if apply_fe == "Yes":
            processed_df = preprocess_data(numeric_df, categorical_df, scale=True)
            # st.success(f"Processed Data Preview (Scaled + Encoded) using {selemethod}")
        else:
            processed_df = preprocess_data(numeric_df, categorical_df, scale=False)
            st.info("Scaling Skipped — Only Encoding Applied")

        
        st.dataframe(processed_df.head())
        
        # Prepare the download button
        base_name = os.path.splitext(file_name)[0]
        csvfinal = processed_df.to_csv(index=False) 

        st.download_button(
                    label="Download Cleaned and Scaled Data in csv format",
                    data=csvfinal,
                    file_name = f"{base_name}_cleaned_data.csv", 
                    mime='text/csv',
                    key="download_scaled"
                )   
        return processed_df




    
    
                   
   
        

        
                
            
                