

import numpy as np
import pandas as pd
import streamlit as st


from sklearn.ensemble import IsolationForest 
from sklearn.neighbors import LocalOutlierFactor 
from sklearn.cluster import DBSCAN 
from sklearn.svm import OneClassSVM 



import matplotlib.pyplot as plt
from sklearn.decomposition import PCA





def plot_outliers_2d(X, labels, title="Outlier Detection (2D PCA Projection)"):
    """
    Plot outliers (label -1) in red and inliers (label 1) in blue using PCA.
    """
    pca = PCA(n_components=2)
    X_2d = pca.fit_transform(X)

    outliers = labels == -1
    inliers = labels == 1

    plt.figure(figsize=(8, 6))
    plt.scatter(X_2d[inliers, 0], X_2d[inliers, 1], c='blue', label='Inliers', alpha=0.6)
    plt.scatter(X_2d[outliers, 0], X_2d[outliers, 1], c='red', label='Outliers', alpha=0.8)
    plt.xlabel('PCA 1')
    plt.ylabel('PCA 2')
    plt.title(title)
    plt.legend()
    plt.grid(True)
    st.pyplot(plt)
    plt.close()











###########  ensemble Outlier detection function 

def ensemble_outlier_detection(Data, contamination=0.2, eps=0.5, min_samples=10, voting='majority'):
    """
    Perform anomaly detection using selected algorithm(s): Isolation Forest, LOF, DBSCAN, or an ensemble of all.

    Parameters:
    - Data: pandas DataFrame or NumPy array of input features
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
        X = np.array(Data)

        # Compute all predictions
        iso_model = IsolationForest(contamination=contamination, random_state=42, n_estimators=10)
        iso_labels = iso_model.fit_predict(X)

        lof_model = LocalOutlierFactor(n_neighbors=20, contamination=contamination)
        lof_labels = lof_model.fit_predict(X)

        svm_model = OneClassSVM(nu=0.05, kernel="rbf", gamma='scale')
        svm_labels = svm_model.fit_predict(X)

        results = {
            'IsolationForest': iso_labels,
            'LOF': lof_labels,
            'OneClassSVM': svm_labels
        }

        # Decide what to return based on algorithm choice
        if algorithm == 'Isolation-Forest':
            final_labels = iso_labels
            results_df = pd.DataFrame({'IsolationForest': iso_labels})

        elif algorithm == 'Local Outlier Factor':
            final_labels = lof_labels
            results_df = pd.DataFrame({'LOF': lof_labels})

        elif algorithm == 'Oneclass-SVM':
            final_labels = svm_labels
            results_df = pd.DataFrame({'DBSCAN': svm_labels})

        elif algorithm == 'All-Ensemble':
            all_preds = np.vstack([iso_labels, lof_labels, svm_labels]).T

            if voting == 'majority':
                final_labels = np.apply_along_axis(lambda x: -1 if list(x).count(-1) >= 2 else 1, axis=1, arr=all_preds)
            elif voting == 'weighted':
                weights = np.array([0.4, 0.4, 0.2])
                weighted_votes = (all_preds == -1) * weights
                final_labels = np.where(weighted_votes.sum(axis=1) >= 0.5, -1, 1)
            else:
                raise ValueError("Voting must be 'majority' or 'weighted'.")

            results['Ensemble'] = final_labels
            results_df = pd.DataFrame(results)

        else:
            raise ValueError("Algorithm must be 'iforest', 'lof', 'dbscan', or 'all'.")

        return final_labels, results_df
    else:
        st.warning("Please select an algorithm.")
       
    







###############  Tha main Modeling Function
def modeling():

   st.subheader("Data  Anomaly Detection Page")   


   if 'cleaned_scaled' in st.session_state:
        cleaned_data = st.session_state['cleaned_scaled']
        # Proceed with modeling using cleaned_data
        st.write("Cleaned and Scaled Data:")
        st.dataframe(cleaned_data)

   Data = st.file_uploader("Upload the file", type=["csv", "xlsx"],key="modeldata") 



   if Data is not None :
        file_name = Data.name
        file_ext = file_name.split('.')[-1]

        if file_ext == "csv":
            df = pd.read_csv(Data)
        elif file_ext == "xlsx":
            sheet_names = pd.ExcelFile(Data).sheet_names
            sheet = st.selectbox("📄 Select Sheet", sheet_names)
            df = pd.read_excel(Data, sheet_name=sheet) 
           # return df
        else:
            st.error("Unsupported file format.")
            st.stop()
        
        result =  ensemble_outlier_detection(df)
        if result:
         

            final_labels, results_df = result

            st.write("Outlier Detection Results")
        

                    # Append results to display
            data_with_labels = df.copy()
            data_with_labels['Anomaly'] = final_labels    
            st.dataframe(data_with_labels)


                    # Optional: show how each model voted
            with st.expander("Model Votes"):
                    st.dataframe(results_df) 

                # Plotting
            st.subheader("Outlier Visualization")
            plot_outliers_2d(df, final_labels)
