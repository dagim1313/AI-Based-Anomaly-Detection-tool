
import os
import pandas as pd
import streamlit as st
from sklearn.preprocessing import LabelEncoder, StandardScaler, RobustScaler, MinMaxScaler
 


def preprocess_data(numeric_df: pd.DataFrame, categorical_df: pd.DataFrame) -> pd.DataFrame:

    """Scales numeric data and label-encodes categorical data
      based on user selection."""
     
    st.subheader("Scale Numeric Data")
    selemethod   =  st.selectbox("Select Scaler method",["Robustscaler", "MinMaxScaler", "Standard Scaler"])
    # Scale numeric data 
    if selemethod == "Robustscaler":
        scaler = RobustScaler() 
    elif selemethod == "MinMaxScaler":
        scaler = MinMaxScaler()
    elif selemethod == "Standard Scaler":
        scaler = StandardScaler()
    st.success(f"Processed Data Preview (Scaled + Encoded) using {selemethod}")


    # Label encode numerical data
    scaled_numeric = pd.DataFrame(
        scaler.fit_transform(numeric_df),
        columns=numeric_df.columns,
        index=numeric_df.index
    )

    # Label encode categorical data
    for col in categorical_df.columns:
        le = LabelEncoder()
        categorical_df[col] = le.fit_transform(categorical_df[col].astype(str))

    return pd.concat([scaled_numeric, categorical_df], axis=1)



#####  feature engineering function 
def feature_engineering(numeric_df: pd.DataFrame, categorical_df: pd.DataFrame, file_name: str) -> pd.DataFrame:
    """Displays input data, applies feature engineering, 
    and enables download of the processed data."""

    col1 , col2 = st.columns(2) 

    with col1:
        st.success("Numeric Columns Imputed")
        st.dataframe(numeric_df.head())
    with col2:
        st.success("Categorical  Columns Imputed")
        st.dataframe(categorical_df.head())


   # Feature engineering toggle
    apply_fe = st.radio("Apply Feature Engineering?", ["Yes", "No"], horizontal=True)
    
    
    # Run preprocessing
    if apply_fe == "Yes":
        processed_df = preprocess_data(numeric_df, categorical_df)
        # st.success(f"Processed Data Preview (Scaled + Encoded) using {selemethod}")
    else:
        processed_df = pd.concat([numeric_df, categorical_df], axis=1)
        st.info("Feature Engineering Skipped — Using Imputed Data Only")

    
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




    
    
                   
   
        

        
                
            
                