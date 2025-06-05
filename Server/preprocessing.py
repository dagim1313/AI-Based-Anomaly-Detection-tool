
import streamlit as st
from Server.data_cleaning import data_cleaning 
from Server.feature_engineering import feature_engineering




####  the main preprocessing function 
def preprocessing(df, file_name):  
    st.title("Data Preprocessing Page")

    if df is not None:

        

        numeric_df, categorical_df=data_cleaning(df)
        cleneed_scaled =feature_engineering(numeric_df, categorical_df, file_name)
            

        # Save to session state
        st.session_state['numeric_df'] = numeric_df
        st.session_state['categorical_df'] = categorical_df
        st.session_state['cleaned_scaled'] = cleneed_scaled
         

        return cleneed_scaled
    else:
        st.info("Please upload the Data set inorder to proceed the Preprocessing")

