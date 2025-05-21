import numpy as np
import pandas as pd
import streamlit as st


from sklearn.ensemble import IsolationForest 
from sklearn.neighbors import LocalOutlierFactor 
from sklearn.cluster import DBSCAN 
from sklearn.svm import OneClassSVM 

import matplotlib.pyplot as plt
from sklearn.decomposition import PCA   
import shap 




###########  ensemble Outlier detection function 

def ensemble_outlier_detection(full_data, contamination=0.2, eps=0.5, min_samples=10, voting='majority'):
    """
    Perform anomaly detection using selected algorithm(s): Isolation Forest, LOF, DBSCAN, or an ensemble of all.

    Parameters:
    - full_data: pandas DataFrame or NumPy array of input features
    - contamination: float, percentage of expected outliers (used in IF & LOF)
    - eps: float, DBSCAN neighborhood radius
    - min_samples: int, DBSCAN minimum number of points to form a cluster
    - voting: 'majority' or 'weighted' (used only when algorithm='all')
    - algorithm: 'iforest', 'lof', 'dbscan', or 'all'

    Returns:
    - final_labels: np.array of -1 (outlier) and 1 (inlier)
    - results_df: DataFrame with individual and/or ensemble predictions
    """

    methods = ["All-Ensemble","Isolation-Forest","Local Outlier Factor","Oneclass-SVM"]
    algorithm =  st.selectbox("Choose an Algorithm to detect anomalies",methods ,index=None)
    if algorithm:
        X = np.array(full_data)

       

        # Decide what to return based on algorithm choice
        if algorithm == 'Isolation-Forest':
             # Compute all predictions
            iso_model = IsolationForest(contamination=contamination, random_state=42, n_estimators=10)
            iso_labels = iso_model.fit_predict(X)
            final_labels = iso_labels
            results_df = pd.DataFrame({'IsolationForest': iso_labels})
            explainer = shap.Explainer(iso_model, X)
            shap_values = explainer(X)
            # Store SHAP values and feature names for use elsewhere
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
            results_df = pd.DataFrame({'DBSCAN': svm_labels})

        elif algorithm == 'All-Ensemble':

            ####  Isolation Forest 
            iso_model = IsolationForest(contamination=contamination, random_state=42, n_estimators=10)
            iso_labels = iso_model.fit_predict(X)

            ####   Local Outlier Factor 
            lof_model = LocalOutlierFactor(n_neighbors=20, contamination=contamination)
            lof_labels = lof_model.fit_predict(X) 


            ####   One Class Support Vector Machine
            svm_model = OneClassSVM(nu=0.05, kernel="rbf", gamma='scale')
            svm_labels = svm_model.fit_predict(X)
            all_preds = np.vstack([iso_labels, lof_labels, svm_labels]).T
   

            if voting == 'majority':
                final_labels = np.apply_along_axis(lambda x: -1 if list(x).count(-1) >= 2 else 1, axis=1, arr=all_preds)
            elif voting == 'weighted':
                weights = np.array([0.4, 0.4, 0.2])
                weighted_votes = (all_preds == -1) * weights
                final_labels = np.where(weighted_votes.sum(axis=1) >= 0.5, -1, 1)
            else:
                raise ValueError("Voting must be 'majority' or 'weighted'.")
            

            results = {
            'IsolationForest': iso_labels,
            'LOF': lof_labels,
            'OneClassSVM': svm_labels
        }  
            


            results['Ensemble'] = final_labels
            results_df = pd.DataFrame(results)

        else:
            raise ValueError("Algorithm must be 'iforest', 'lof', 'dbscan', or 'all'.")

        return final_labels, results_df
    else:
        st.warning("Please select an algorithm.")
       




##################   Expalining With Shap Values   
def explain_with_shap(data_with_labels):
    if 'shap_values' in st.session_state and 'data_used' in st.session_state:
        shap_values = st.session_state['shap_values']
        feature_names = st.session_state['feature_names']
        data_used = st.session_state['data_used']

        st.subheader("Explain Individual Anomalies (Isolation Forest)")

        row_index = st.number_input("Choose Row to Explain", min_value=0, max_value=len(data_with_labels)-1, value=0)

        st.write("Feature values for selected row:")
        st.write(data_used.iloc[row_index])

        st.write("SHAP explanation:")
        shap.plots.waterfall(shap_values[row_index], max_display=10)
        st.pyplot(bbox_inches='tight')

        if 'Anomaly' in data_with_labels.columns:
            st.subheader("Top Features Contributing to Anomalies")

            # Filter SHAP values for anomalies only
            anomaly_indices = data_with_labels[data_with_labels['Anomaly'] == -1].index
            shap_anomalies = shap_values[anomaly_indices.tolist()]

            # Aggregate SHAP values
            shap_df = pd.DataFrame(np.abs(shap_anomalies.values), columns=feature_names)
            mean_shap = shap_df.mean().sort_values(ascending=False)

            st.write("Top Contributing Features (average SHAP value on anomalies):")
            st.dataframe(mean_shap.reset_index().rename(columns={'index': 'Feature', 0: 'Mean SHAP Value'}))

            # Plot
            plt.figure(figsize=(8, 4))
            mean_shap.head(10).plot(kind='barh')
            plt.xlabel("Mean Absolute SHAP Value")
            plt.title("Top 10 Contributing Features to Anomalies")
            plt.gca().invert_yaxis()
            st.pyplot(plt)
            plt.close()







###############  Tha main Modeling Function
def modeling():

   st.subheader("Data  Anomaly Detection Page")   

   #####  Cleaned And Scaled Data 
   if 'cleaned_scaled' in st.session_state:
        
        cleaned_data = st.session_state['cleaned_scaled']
        # Proceed with modeling using cleaned_data
        st.write("Cleaned and Scaled Data:")
         



   # Check if both numeric and categorical data are available
   if 'numeric_df' in st.session_state and 'categorical_df' in st.session_state:
        numeric = st.session_state['numeric_df']
        categorical = st.session_state['categorical_df']


        # Concatenate them horizontally
        full_data = pd.concat([numeric, categorical], axis=1)

        st.write("Combined Numeric and Categorical Data:")
        st.dataframe(full_data.head())  




############## Applying Machine Learning Techniques For Detecting anomalies 
        result =  ensemble_outlier_detection(full_data)
        if result:
         

            final_labels, results_df = result

            st.write("Outlier Detection Results")
        

                    # Append results to display
            data_with_labels = full_data.copy()
            data_with_labels['Anomaly'] = final_labels    
            st.dataframe(data_with_labels)


                    # Optional: show how each model voted
            with st.expander("Model Votes"):
                    st.dataframe(results_df)   



###################### Shap Vlaue Explanation for the Outlier Detected
            if 'shap_values' in st.session_state:
                explain_with_shap(data_with_labels)




   else:
       st.warning("Please upload or Preprocesse data ")
       
  
       

            





