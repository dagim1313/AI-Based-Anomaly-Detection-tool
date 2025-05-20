import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler , RobustScaler



import pandas as pd
from sklearn.preprocessing import OneHotEncoder, RobustScaler
import streamlit as st  # Only needed if you're displaying the DataFrame in a Streamlit app









def encode_and_scale(cleaned_data,numeric_cols,categorical_cols):
    """
    Encodes categorical variables and scales numeric variables.
    Assumes missing values have already been imputed.

    Parameters:
    - cleaned_data (pd.DataFrame): The input DataFrame with no missing values

    Returns:
    - pd.DataFrame: Transformed DataFrame with encoded and scaled features
    """
    


    # Check for any remaining missing values
    if cleaned_data[categorical_cols + numeric_cols].isnull().any().any():
        raise ValueError("Data contains missing values. Please impute them before processing.")

    # One-hot encode categorical columns
    ohe = OneHotEncoder(sparse_output=False, handle_unknown='ignore')
    cat_encoded = ohe.fit_transform(cleaned_data[categorical_cols])
    cat_encoded_df = pd.DataFrame(cat_encoded, columns=ohe.get_feature_names_out(categorical_cols), index=cleaned_data.index)

    # Scale numeric columns
    if numeric_cols:
        scaler = RobustScaler()
        scaled_numeric = scaler.fit_transform(cleaned_data[numeric_cols])
        scaled_numeric_df = pd.DataFrame(scaled_numeric, columns=numeric_cols, index=cleaned_data.index)

        # Combine encoded categorical and scaled numeric data
        final_df = pd.concat([cat_encoded_df, scaled_numeric_df], axis=1)
        return final_df
    else:
        st.warning("No numeric columns found to scale.")
        return cat_encoded_df  # Still return the encoded categorical part