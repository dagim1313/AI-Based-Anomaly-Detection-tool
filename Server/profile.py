


from streamlit_pandas_profiling import st_profile_report
from ydata_profiling  import ProfileReport  


import streamlit as st
import numpy as np
import matplotlib.pyplot as plt   


from Server.select_column_by_type import select_columns_by_type 






def clean_non_standard_nulls(df):

    """Replace common non-standard null values across all columns with np.nan."""
    non_standard_nulls = ['-', 'N/A', 'n/a', 'NA', 'na', 'null', 'NULL', 'None', '', ' ','---','--','----']
    df.replace(non_standard_nulls, np.nan, inplace=True)
    return df




##### Data Profiling section Function 
def profile(df): 
       
       
       if df is not None:
            
            st.title("Data Profiling Page") 
            st.subheader("Data Profiling Options")    
            
            ## to show some of the uplodaed data
            #st.dataframe(df.head())
            
            
                # Clean non standard null values with a standard values
            df = clean_non_standard_nulls(df)

            selected_columns = select_columns_by_type(df)

            # Step 4: Generate profile report
            if selected_columns: 
                filtered_df = df[selected_columns]
                numeric_col = filtered_df.select_dtypes(include="number") 
                if not numeric_col.empty:
                    fig, ax = plt.subplots(figsize=(9, 2))
                    numeric_col.boxplot(rot=45, ax=ax)
                    st.pyplot(fig)
                profile = ProfileReport(
                    filtered_df,
                    sort="ascending",
                    plot={"missing": {"cmap": "RdBu_r"}},
                    title="Data Profiling",
                    minimal=False,
                    explorative=True,
                    samples={"head": 0, "tail": 0},
                    correlations = None,  
                    interactions=None
                    
                    
                    
                )
                st_profile_report(profile)

            else:
                 st.warning("Please select at least one variable to generate a profile report.")
       else:
          st.info("Please Upload a file in order to start profiling")





##correlations = None  
##interactions=None 
##sort = ascending  
##plot={"dpi": 200, "image_format": "png"},