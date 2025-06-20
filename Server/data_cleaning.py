
import streamlit as st


from Server.Data_cleaning_func.impute_missing_value import impute_missing_value 
from Server.Data_cleaning_func.highmissing_imbalance import highmissing_imbalance






def data_cleaning(df): 
    

    if df is not None:
        
        
       
        cleaned = df.copy() 

        cleaned = highmissing_imbalance(cleaned)
    
        numeric_df, categorical_df = impute_missing_value(cleaned)
            
        if numeric_df is not None and categorical_df is not None:

               return numeric_df, categorical_df 
                   
    return None, None
    
 
                
        


    
