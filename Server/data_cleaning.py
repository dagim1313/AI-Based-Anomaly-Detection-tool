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





##### cleaning main function
def data_cleaning(df):
    

    if df is not None: 

        ### calling a function for handling non standard missing value 
        cleaned1 = clean_non_standard_nulls(df)  
        if cleaned1 is not None:
            st.success("Handled Non Standard Missing value")


        ####  calling function to auto detect the date coumn and standardized it  
        cleaned2, detected_dates = auto_standardize_dates(cleaned1)
        if detected_dates:
                st.success(f"Standardized date columns: {', '.join(detected_dates)}")
          
        

        
        ######  calling function to strip out the quoted text / numeric values  
        cleaned3=clean_text_columns(cleaned2)
        if cleaned3 is not None:
            st.success("Lowered all texts , striped out all quoted text")


        cleaned4 = highmissing_imbalance(cleaned3)
        if cleaned4 is not None:
            st.success("Highly missing / imbalanced column removed")
        

        #######    Imputing numeric column 
        numeric_df, categorical_df = impute_missing_value(cleaned4) 
        if numeric_df is not None and categorical_df is not None:

            st.success("Numeric Columns Imputed")
            

            
            
        return numeric_df, categorical_df
           
    else:
        st.warning("Please upload the dataset inorder to proceed to the data cleaning activity")

        
            
        


    
