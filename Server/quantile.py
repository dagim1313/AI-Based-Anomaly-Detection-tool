
import streamlit as st

import streamlit as st
import pandas as pd
from rapidfuzz import process  



from sklearn.ensemble import GradientBoostingRegressor
import plotly.express as px 


##### 1. Define expected model variable names and their possible synonyms
expected_columns = [
    "Age", "Temp_C", "Pulse", "SpO2", "Glucose", "HbA1c",
    "WBC", "Hemoglobin", "Systolic_BP", "Diastolic_BP"
]



###### 2. Fuzzy matching function
def fuzzy_suggested_mapping(uploaded_columns, expected_columns, threshold=70):
    mapping = {}
    for expected in expected_columns:
        match, score, _ = process.extractOne(expected, uploaded_columns)
        if score >= threshold:
            mapping[expected] = match
        else:
            mapping[expected] = None
    return mapping



#######  3. Streamlit UI to confirm/correct mapping 
def column_matching_ui(uploaded_df):
    uploaded_columns = uploaded_df.columns.tolist()
    initial_mapping = fuzzy_suggested_mapping(uploaded_columns, expected_columns)

    st.subheader("📊 Column Mapping Review")
    st.write("Confirm or adjust which columns from your uploaded dataset should map to the model's expected variables.")


    user_mapping = {}
    for expected in expected_columns:
        default = initial_mapping.get(expected)
        user_mapping[expected] = st.selectbox(
            f"Map to '{expected}'", options=["-- None --"] + uploaded_columns,
            index=uploaded_columns.index(default) + 1 if default in uploaded_columns else 0,
            key=expected
        )


   #####  4. Rename columns accordingly
    rename_dict = {v: k for k, v in user_mapping.items() if v != "-- None --"}
    standardized_df = uploaded_df.rename(columns=rename_dict)

    # 5. Warn about any missing expected variables

    missing = [col for col in expected_columns if col not in standardized_df.columns]
    if missing:
        st.warning(f"⚠️ The following required columns are still missing: {missing}")
    else:
        st.success("✅ All required variables are mapped!")

    return standardized_df





####  Quantile regression forest  
def quantile_random_forest_outlier_detection(df, target_var, predictor_vars, quantiles=[5, 50, 95]):
    """
    Predict quantiles of a target variable using Gradient Boosting for Quantile Regression.
    
    Parameters:
    - df: DataFrame containing the data
    - target_var: The variable to predict
    - predictor_vars: List of predictors
    - quantiles: List of quantiles to predict (default: [5, 50, 95])
    
    Returns:
    - DataFrame with actual value, predicted quantiles, and outlier flag
    """

    # Drop missing values
    data = df[predictor_vars + [target_var]].dropna()
    X = data[predictor_vars]
    y = data[target_var]

    results = pd.DataFrame({"actual": y}) 


    for q in quantiles:
        alpha = q / 100.0
        model = GradientBoostingRegressor(loss="quantile", alpha=alpha, n_estimators=100, random_state=42)
        model.fit(X, y)
        results[f"q{q}"] = model.predict(X)

    results["outlier"] = ~results.apply(
        lambda row: row[f"q{quantiles[0]}"] <= row["actual"] <= row[f"q{quantiles[-1]}"], axis=1
    )

    return results









########### Qunatile main function 


def Quantile():


    if 'cleaned_scaled' in st.session_state:
        
        df = st.session_state['cleaned_scaled']
        # Proceed with modeling using cleaned_data
        
        if df is not None:
            standardized_df = column_matching_ui(df)

            if all(col in standardized_df.columns for col in expected_columns):
                data = standardized_df[expected_columns]

               # data =  st.session_state["cleaned_scaled"]
                st.write("Preview of standardized data:")
                st.dataframe(data.head())


                target_var = st.selectbox("Select target variable to predict", options=data.columns)
                predictor_vars = st.multiselect("Select predictor variables", options=[col for col in data.columns if col != target_var])  

                if target_var and predictor_vars:
                    result_df = quantile_random_forest_outlier_detection(data, target_var, predictor_vars)
                    st.write("Quantile prediction results:")
                    st.dataframe(result_df)

                    outliers = result_df[result_df['outlier']]
                    st.write(f"Detected {len(outliers)} outliers")

                    # Visualization
                    fig = px.scatter(
                        result_df,
                        x='actual',
                        y='q50',
                        color=result_df['outlier'].astype(str),
                        labels={"color": "Outlier"},
                        title="Actual vs. Predicted Median (q50) with Outliers Highlighted"
                    )
                    st.plotly_chart(fig, use_container_width=True) 

                else:
                    st.info("Please select both target and predictors.") 



                

                
                


            
