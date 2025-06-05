

import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import shap 
import seaborn as sns
import plotly.express as px


######### The model used for prdiciting the outlier 
from sklearn.ensemble import IsolationForest 
from sklearn.neighbors import LocalOutlierFactor 
from sklearn.svm import OneClassSVM 



######## ensemble Outlier detection function
def ensemble_outlier_detection(full_data, contamination=0.5, eps=0.5, min_samples=12, voting='majority'):
    """
    Perform anomaly detection using selected algorithm(s): Isolation Forest, LOF, One-Class SVM, KNN, avgKNN, or an ensemble of all.

    Returns:
    - final_labels: np.array of -1 (outlier) and 1 (inlier)
    - results_df: DataFrame with individual and/or ensemble predictions
    """

    methods = ["All-Ensemble", "Isolation-Forest", "Local Outlier Factor", "Oneclass-SVM"]
    algorithm = st.selectbox("Choose an Algorithm to detect anomalies", methods, index=None)


    if algorithm:
        X = np.array(full_data)

      

        if algorithm == 'Isolation-Forest':
            iso_model = IsolationForest(contamination=contamination, random_state=42, n_estimators=10)
            iso_labels = iso_model.fit_predict(X)
            final_labels = iso_labels
            results_df = pd.DataFrame({'IsolationForest': iso_labels})

            # SHAP for IF
            explainer = shap.Explainer(iso_model, X)
            shap_values = explainer(X)
            st.session_state['shap_values'] = shap_values
            st.session_state['feature_names'] = full_data.columns.tolist()
            st.session_state['data_used'] = full_data.copy()

        elif algorithm == 'Local Outlier Factor':
            lof_model = LocalOutlierFactor(n_neighbors=20, contamination=contamination)
            lof_labels = lof_model.fit_predict(X)
            final_labels = lof_labels
            results_df = pd.DataFrame({'LOF': lof_labels})

        elif algorithm == 'Oneclass-SVM':
            svm_model = OneClassSVM(nu=0.05, kernel="rbf", gamma='scale')
            svm_labels = svm_model.fit_predict(X)
            final_labels = svm_labels
            results_df = pd.DataFrame({'OneClassSVM': svm_labels})


        elif algorithm == 'All-Ensemble':
            iso_model = IsolationForest(contamination=contamination, random_state=42, n_estimators=100)
            iso_labels = iso_model.fit_predict(X)

            lof_model = LocalOutlierFactor(n_neighbors=20, contamination=contamination)
            lof_labels = lof_model.fit_predict(X)

            svm_model = OneClassSVM(nu=5, kernel='sigmoid', gamma='auto')
            svm_labels = svm_model.fit_predict(X)

           

            all_preds = np.vstack([iso_labels, lof_labels, svm_labels]).T

            if voting == 'majority':
                final_labels = np.apply_along_axis(lambda x: -1 if list(x).count(-1) >= 3 else 1, axis=1, arr=all_preds)
            elif voting == 'weighted':
                weights = np.array([0.25, 0.2, 0.2, 0.2, 0.15])
                weighted_votes = (all_preds == -1) * weights
                final_labels = np.where(weighted_votes.sum(axis=1) >= 0.5, -1, 1)
            else:
                raise ValueError("Voting must be 'majority' or 'weighted'.")

            results = {
                'IsolationForest': iso_labels,
                'LOF': lof_labels,
                'OneClassSVM': svm_labels,
                'Ensemble': final_labels
            }

            results_df = pd.DataFrame(results)

        else:
            raise ValueError("Invalid algorithm selected.")

        return final_labels, results_df
    else:
        st.warning("Please select an algorithm.")
       












#############################  Tha main Modeling Function
def modeling():

   st.title("ML-Powered Anomaly Detection")   

   #####  Cleaned And Scaled Data 
   if 'cleaned_scaled' in st.session_state:
        
        cleaned_data = st.session_state['cleaned_scaled']
        # Proceed with modeling using cleaned_data
        
        full_data = cleaned_data
        st.write("Preprocessed Data")
        st.dataframe(full_data.head())  



   # Check if both numeric and categorical data are available
   if 'numeric_df' in st.session_state and 'categorical_df' in st.session_state:
        numeric = st.session_state['numeric_df']
        categorical = st.session_state['categorical_df']
        combined_df = pd.concat([numeric, categorical], axis=1)

    # Optionally store back to session_state
        st.session_state['combined_df'] = combined_df


        




############## Applying Machine Learning Techniques For Detecting anomalies 
        selected_columns = st.multiselect(options=st.session_state['cleaned_scaled'].columns, label="Select features")

        if selected_columns:
            dd = st.session_state['cleaned_scaled'][selected_columns]
            st.subheader("Features Selected/Extracted to fit for the Model")
            st.dataframe(dd)
            result =  ensemble_outlier_detection(dd)


            if result:
            

                final_labels, results_df = result
                st.write("Outlier Detection Results the result")
            

                        # Append results to display
            
                data_with_labels = combined_df
                #data_with_labels = full_data.copy()
                data_with_labels['Anomaly'] = final_labels    
                
                #st.dataframe(data_with_labels[data_with_labels['Anomaly'] == -1])  # Show only anomalies
                st.session_state["labled_data"] = data_with_labels
                data_for_plot = st.session_state["labled_data"]
                st.dataframe(data_for_plot)
                st.subheader("Visualize the anomaly Detected")
                def plot_scatter(data_for_plot):
                    x_axis = st.selectbox("X-axis", data_for_plot.columns)
                    y_axis = st.selectbox("Y-axis", data_for_plot.columns, index=2)
                    
                    default_column = "Anomaly"
                    default_index = list(data_for_plot.columns).index(default_column)
                    h_over = st.selectbox("Color by", data_for_plot.columns, index=default_index)

                    color_map = None
                    if h_over == "Anomaly":
                        # Convert to string if necessary (Plotly expects discrete strings for color mapping)
                        data_for_plot[h_over] = data_for_plot[h_over].astype(str)
                        color_map = {
                            "-1": "red",
                            "1": "blue",  # Optional: choose a color for non-anomalous
                            "0": "gray"   # Optional: for any other label
                        }

                    fig = px.scatter(
                        data_for_plot,
                        x=x_axis,
                        y=y_axis,
                        color=h_over,
                        color_discrete_map=color_map if color_map else {},
                        facet_col_spacing=0.05
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)

                plot_scatter(data_for_plot)

        else:
            st.info("No columns selected.")
       


   else:
       st.info("Please upload the data and then preprocess it ")
       
  
       

            





