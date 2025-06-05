import pandas as pd
import streamlit as st
from Server.Data_cleaning_func.bp_split import split_bp_column
import os


#image path 
img_path = os.path.join("Pictures", "spinn2.gif") 


###  Load_data funcction 
def load_data():
    img_path = os.path.join("Pictures", "spinn2.gif")
    st.sidebar.image(img_path, use_container_width=True , width=10)
    st.subheader("Upload The Data")
    
    file = st.file_uploader("Upload the file", type=["csv", "xlsx"], key="rawdata" )
    
    if file:  
        st.success(" ✅ file uploaded Sucessfully")
        return process_file(file) 
    return None, None

### Cache the actual processing
@st.cache_data
def process_file(file):
    file_name = file.name
    file_ext = file_name.split('.')[-1]

    if file_ext == "csv":
        df = pd.read_csv(file)
    elif file_ext == "xlsx":
        sheet_names = pd.ExcelFile(file).sheet_names
        sheet = st.selectbox("📄 Select Sheet", sheet_names)
        df = pd.read_excel(file, sheet_name=sheet)
    else:
        st.error("Unsupported file format.")
        st.stop()

    try:
        df = split_bp_column(df)
    except Exception as e:
        st.warning(f"No valid BP column to split: {e}")

    return df, file_name 
