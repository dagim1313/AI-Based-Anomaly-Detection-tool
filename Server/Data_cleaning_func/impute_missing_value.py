import pandas as pd
import streamlit as st
from sklearn.impute import KNNImputer

def apply_numeric_imputation(series, method, constant_value=None):
    if method == "Mean":
        return series.fillna(series.mean())
    elif method == "Median":
        return series.fillna(series.median())
    elif method == "Min":
        return series.fillna(series.min())
    elif method == "Max":
        return series.fillna(series.max())
    elif method == "Constant":
        return series.fillna(constant_value)
    elif method == "Forward Fill":
        return series.fillna(method='ffill')
    elif method == "Backward Fill":
        return series.fillna(method='bfill')
    elif method == "Linear Interpolation":
        return series.interpolate()
    elif method == "Remove Row":
        return series
    else:
        return series  # Leave as Missing

def apply_categorical_imputation(series, method, constant_value=None):
    if method == "Mode":
        return series.fillna(series.mode().iloc[0])
    elif method == "Constant":
        return series.fillna(constant_value)
    elif method == "Forward Fill":
        return series.fillna(method='ffill')
    elif method == "Backward Fill":
        return series.fillna(method='bfill')
    elif method == "Remove Row":
        return series
    else:
        return series  # Leave as Missing


def knn_impute_numeric(df, cols):
    imputer = KNNImputer(n_neighbors=3)
    df[cols] = imputer.fit_transform(df[cols])
    return df




def impute_missing_value(df):
    numeric_cols = df.select_dtypes(include='number').columns.tolist()
    categorical_cols = df.select_dtypes(exclude='number').columns.tolist()

    tab1, tab2 = st.tabs(["Default Settings", "Column Settings"])

    # --- SESSION STATE INIT ---
    if "override_methods" not in st.session_state:
        st.session_state.override_methods = {}
        st.session_state.constants = {}
    if "configured_columns" not in st.session_state:
        st.session_state.configured_columns = []

    # --- TAB 1: Default Strategy ---
    with tab1:
        st.subheader("Default Imputation Methods")
        default_num_method = st.selectbox("Default method for numeric columns", 
                                          ["Leave as Missing", "Mean", "Median", "Min", "Max", "Constant",
                                           "Forward Fill", "Backward Fill", "Linear Interpolation", "KNN", "Remove Row"],
                                           key="default_numeric") 
        
        default_cat_method = st.selectbox("Default method for categorical columns", 
                                          ["Leave as Missing", "Mode", "Constant", "Forward Fill", "Backward Fill", "Remove Row"],
                                          key="default_categorical")

    # --- TAB 2: Column-Level Overrides ---
    with tab2:
        st.subheader("Column Overrides")

        col_to_configure = st.selectbox("Select column to configure", df.columns)

        if col_to_configure not in st.session_state.configured_columns:
            if st.button("➕ Add Override"):
                st.session_state.configured_columns.append(col_to_configure)

        # Show override configuration UI for each selected column
        for col in st.session_state.configured_columns:
            col_type = "Numeric" if col in numeric_cols else "Categorical"
            with st.expander(f"⚙️ `{col}` ({col_type})", expanded=True):
                method_options = (
                    ["Leave as Missing", "Mean", "Median", "Min", "Max", "Constant",
                     "Forward Fill", "Backward Fill", "Linear Interpolation", "KNN", "Remove Row"]
                    if col_type == "Numeric"
                    else ["Leave as Missing", "Mode", "Constant", "Forward Fill", "Backward Fill", "Remove Row"]
                )

                current_method = st.session_state.override_methods.get(col, "Leave as Missing")
                new_method = st.selectbox("Imputation method", method_options, index=method_options.index(current_method), key=f"method_{col}")

                st.session_state.override_methods[col] = new_method

                if new_method == "Constant":
                    if col_type == "Numeric":
                        const_val = st.number_input("Constant value", key=f"const_{col}")
                    else:
                        const_val = st.text_input("Constant value", key=f"const_{col}")
                    st.session_state.constants[col] = const_val
                else:
                    st.session_state.constants.pop(col, None)

                if st.button(f"❌ Remove Override for `{col}`", key=f"remove_{col}"):
                    st.session_state.configured_columns.remove(col)
                    st.session_state.override_methods.pop(col, None)
                    st.session_state.constants.pop(col, None)

    # --- IMPUTATION LOGIC ---
    drop_cols = []
    knn_cols = []
    result_df = df.copy()

    for col in df.columns:
        col_type = "Numeric" if col in numeric_cols else "Categorical"
        default_method = default_num_method if col_type == "Numeric" else default_cat_method
        method = st.session_state.override_methods.get(col, default_method)
        const_val = st.session_state.constants.get(col)

        if method == "KNN" and col_type == "Numeric":
            knn_cols.append(col)
        elif method == "Remove Row":
            drop_cols.append(col)
        elif method != "Leave as Missing":
            if col_type == "Numeric":
                result_df[col] = apply_numeric_imputation(result_df[col], method, const_val)
            else:
                result_df[col] = apply_categorical_imputation(result_df[col], method, const_val)

    if knn_cols:
        result_df = knn_impute_numeric(result_df, knn_cols)

    if drop_cols:
        result_df.dropna(subset=drop_cols, inplace=True)

    # Final split
    numeric_df = result_df[numeric_cols]
    categorical_df = result_df[categorical_cols]

    return numeric_df, categorical_df
