
import streamlit as st 
import pandas as pd



def select_columns_by_type(df: pd.DataFrame, label: str = "Select variables to include in the profile report"):
    """
    Streamlit UI component to select DataFrame columns by data type.

    Parameters:
    - df: pandas.DataFrame
    - label: str, optional label for multiselect

    Returns:
    - selected_columns: list of selected column names
    """

    data_type_options = ["All", "Numeric", "Categorical", "Datetime", "Boolean"]
    selected_type = st.selectbox("Filter variables by type", data_type_options,key="selectdatatype")

    # Filter columns based on selected type
    if selected_type == "Numeric":
        filtered_columns = df.select_dtypes(include=["number"]).columns.tolist()
    elif selected_type == "Categorical":
        filtered_columns = df.select_dtypes(include=["object", "category"]).columns.tolist()
    elif selected_type == "Datetime":
        filtered_columns = df.select_dtypes(include=["datetime"]).columns.tolist()
    elif selected_type == "Boolean":
        filtered_columns = df.select_dtypes(include=["bool"]).columns.tolist()
    else:
        filtered_columns = df.columns.tolist()

    if not filtered_columns:
        st.warning(f"No columns found for type '{selected_type}'.")
        return []

    # Select all or specific variables
    select_all = st.checkbox("Select all filtered variables",key="select_all_filitered_databse")

    if select_all:
        selected_columns = filtered_columns
    else:
        selected_columns = st.multiselect(label, options=filtered_columns , key="multi_select")

    return selected_columns 

