
import streamlit as st
import pandas as pd
from Server.data_cleaning import data_cleaning
import os



import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler , RobustScaler
import pandas as pd
from sklearn.preprocessing import OneHotEncoder, RobustScaler,LabelEncoder,MinMaxScaler
import streamlit as st  # Only needed if you're displaying the DataFrame in a Streamlit app
from Server.Data_cleaning_func.encode_scale import encode_and_scale



def preprocess_data(numeric_df, categorical_df): 
    # 
    selemethod   =  st.selectbox("Select Scaler method",["Robustscaler", "MinMaxScaler", "Standard Scaler"])
    # Scale numeric data 
    if selemethod == "Robustscaler":
        scaler = RobustScaler() 
    elif selemethod == "MinMaxScaler":
        scaler = MinMaxScaler()
    elif selemethod == "Standard Scaler":
        scaler = StandardScaler()


    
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
def feature_engineering(numeric_df, categorical_df, file_name): 

    col1 , col2 = st.columns(2) 

    with col1:
        st.subheader("Numeric Columns Imputed")
        st.dataframe(numeric_df.head())
    with col2:
        st.subheader("Categorical Columns Imputed")
        st.dataframe(categorical_df.head())


    base_name = os.path.splitext(file_name)[0] 

    processed_df = preprocess_data(numeric_df, categorical_df)
    st.dataframe(processed_df.head()) 
    
    csvfinal = processed_df.to_csv(index=False) 

    st.download_button(
                label="Download Cleaned and Scaled Data in csv format",
                data=csvfinal,
                file_name = f"{base_name}_cleaned_data.csv", 
                mime='text/csv',
                key="download_scaled"
            )   
    return preprocess_data




    
    
                   
   
        

        
                
            
                