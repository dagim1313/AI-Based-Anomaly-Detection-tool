
import pandas as pd
import streamlit as st

from Server.Data_cleaning_func.bp_split import split_bp_column 
from Server.Data_cleaning_func.non_standard_null import clean_non_standard_nulls



import os
import requests 
from sqlalchemy import create_engine 



# Image path
img_path = os.path.join("Pictures", "pp.gif")


### Load data based on source
def load_data():
    st.sidebar.image(img_path, use_container_width=True, width=10)
    st.subheader("Load The Data")

    source = st.selectbox(" Select Data Source", ["From File", "From API", "From PostgreSQL"])

    if source == "From File":
        load_from_file()
    elif source == "From API":
        load_from_api()
    elif source == "From PostgreSQL":
        load_from_postgres()

    # ✅ Return persisted data if available
    if "df" in st.session_state and "source" in st.session_state:
        return st.session_state["df"], st.session_state["source"]
    
    return None, None


## Load from file
def load_from_file():
    file = st.file_uploader("📁 Upload file", type=["csv", "xlsx"], key="rawdata")

    if file:
        st.success("✅ File uploaded successfully")
        df, source_name = process_file(file)
        st.session_state["df"] = df
        st.session_state["source"] = source_name


# Load from REDCap API
def load_from_api():
    api_url = st.text_input("API Endpoint", "https://redcapsvr2.ahri.gov.et/api/")
    api_token = st.text_input("API Token", type="password")

    if st.button("Fetch Data from REDCap"):
        if not api_token:
            st.error("API Token is required.")
            return

        payload = {
            "token": api_token,
            "content": "record",
            "format": "json",
            "type": "flat",
            "rawOrLabel": "label",
        }

        try:
            response = requests.post(api_url, data=payload)
            response.raise_for_status()

            data = response.json()
            df = pd.DataFrame(data)

            if df.empty:
                st.warning("Data loaded successfully, but it is empty.")
            else:
                df = split_bp_column(df)
                df = clean_non_standard_nulls(df)
                st.session_state["df"] = df
                st.session_state["source"] = "REDCap API Data"
                st.success("✅ Data loaded successfully from REDCap.")
        except Exception as e:
            st.error(f"Failed to fetch data from REDCap: {e}")


# Load from PostgreSQL
def load_from_postgres():
    st.write("🔐 Enter PostgreSQL Connection Info:")
    host = st.text_input("Host", "localhost")
    port = st.text_input("Port", "5432")
    database = st.text_input("Database")
    user = st.text_input("Username")
    password = st.text_input("Password", type="password")
    table = st.text_input("Table Name")

    if st.button("Connect & Load"):
        try:
            conn_str = f"postgresql://{user}:{password}@{host}:{port}/{database}"
            engine = create_engine(conn_str)
            df = pd.read_sql_table(table, con=engine)
            df = split_bp_column(df)
            df = clean_non_standard_nulls(df)
            st.session_state["df"] = df
            st.session_state["source"] = f"{table} from PostgreSQL"
            st.success("✅ Data loaded successfully from PostgreSQL.")
        except Exception as e:
            st.error(f"Failed to connect or fetch data: {e}")


### Cache the actual processing for file upload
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
        df = clean_non_standard_nulls(df)
    except Exception as e:
        st.warning(f"No valid BP column to split: {e}")

    return df, file_name
