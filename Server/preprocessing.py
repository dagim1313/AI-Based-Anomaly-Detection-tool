import streamlit as st
from Server.data_cleaning import data_cleaning 
from Server.feature_engineering import feature_engineering
from Server.modeling import modeling


####  the main preprocessing function 
def preprocessing(df, file_name): 

    if df is not None:

        numeric_df, categorical_df=data_cleaning(df)
        cleneed_scaled =feature_engineering(numeric_df, categorical_df, file_name)
        
         

        return cleneed_scaled
    else:
        st.warning("Please upload the Data set inorder to proceed the Preprocessing")

