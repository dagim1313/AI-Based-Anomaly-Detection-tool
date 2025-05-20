

import numpy as np
import pandas as pd
import streamlit as st


from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.cluster import DBSCAN 
from sklearn.preprocessing import StandardScaler  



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



















def ensemble_outlier_detection(Data, contamination=0.05, eps=0.5, min_samples=10, voting='majority'):
    """
    Perform ensemble anomaly detection using Isolation Forest, LOF, and DBSCAN.

    Parameters:
    - X: pandas DataFrame or NumPy array of input features
    - contamination: float, percentage of expected outliers (used in IF & LOF)
    - eps: float, DBSCAN neighborhood radius
    - min_samples: int, DBSCAN minimum number of points to form a cluster
    - voting: 'majority' or 'weighted'

    Returns:
    - final_labels: np.array of -1 (outlier) and 1 (inlier)
    - results_df: DataFrame with individual and ensemble predictions
    """
    X = np.array(Data)
  
    # Isolation Forest
    iso_model = IsolationForest(contamination=contamination, random_state=42,n_estimators=10)
    iso_labels = iso_model.fit_predict(X)

    # Local Outlier Factor
    lof_model = LocalOutlierFactor(n_neighbors=20, contamination=contamination)
    lof_labels = lof_model.fit_predict(X)

    # DBSCAN
    db_model = DBSCAN(eps=eps, min_samples=min_samples)
    db_labels = db_model.fit_predict(X)
    dbscan_labels = np.where(db_labels == -1, -1, 1)

    # Combine all predictions
    all_preds = np.vstack([iso_labels, lof_labels, dbscan_labels]).T

    if voting == 'majority':
        final_labels = np.apply_along_axis(lambda x: -1 if list(x).count(-1) >= 2 else 1, axis=1, arr=all_preds)
    elif voting == 'weighted':
        weights = np.array([0.4, 0.4, 0.2])  # adjust as needed
        weighted_votes = (all_preds == -1) * weights
        final_labels = np.where(weighted_votes.sum(axis=1) >= 0.5, -1, 1)
    else:
        raise ValueError("Voting must be 'majority' or 'weighted'.")

    # Create DataFrame for transparency
    results_df = pd.DataFrame({
        'IsolationForest': iso_labels,
        'LOF': lof_labels,
        'DBSCAN': dbscan_labels,
        'Ensemble': final_labels
    })

    return final_labels, results_df






def modeling():

   st.subheader("Data  Anomaly Detection Page")   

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


 
        final_labels, results_df = ensemble_outlier_detection(df, contamination=0.02) 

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
    