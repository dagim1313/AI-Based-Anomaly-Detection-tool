import numpy as np
import pandas as pd
import streamlit as st


from sklearn.ensemble import IsolationForest 
from sklearn.neighbors import LocalOutlierFactor 
from sklearn.svm import OneClassSVM 
from sklearn.neighbors import NearestNeighbors
import matplotlib.pyplot as plt
import shap 


from sklearn.manifold import TSNE



###########  ensemble Outlier detection function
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

        def knn_outlier(X, k=5, contamination=0.2):
            nbrs = NearestNeighbors(n_neighbors=k + 1).fit(X)
            distances, _ = nbrs.kneighbors(X)
            scores = distances[:, -1]  # distance to k-th nearest neighbor
            threshold = np.percentile(scores, 100 * (1 - contamination))
            return np.where(scores > threshold, -1, 1)

        def avg_knn_outlier(X, k=5, contamination=0.2):
            nbrs = NearestNeighbors(n_neighbors=k + 1).fit(X)
            distances, _ = nbrs.kneighbors(X)
            avg_dist = distances[:, 1:].mean(axis=1)  # average distance to k neighbors
            threshold = np.percentile(avg_dist, 100 * (1 - contamination))
            return np.where(avg_dist > threshold, -1, 1)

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

        elif algorithm == 'KNN':
            knn_labels = knn_outlier(X, k=5, contamination=contamination)
            final_labels = knn_labels
            results_df = pd.DataFrame({'KNN': knn_labels})

        elif algorithm == 'avgKNN':
            avg_knn_labels = avg_knn_outlier(X, k=5, contamination=contamination)
            final_labels = avg_knn_labels
            results_df = pd.DataFrame({'avgKNN': avg_knn_labels})

        elif algorithm == 'All-Ensemble':
            iso_model = IsolationForest(contamination=contamination, random_state=42, n_estimators=10)
            iso_labels = iso_model.fit_predict(X)

            lof_model = LocalOutlierFactor(n_neighbors=20, contamination=contamination)
            lof_labels = lof_model.fit_predict(X)

            svm_model = OneClassSVM(nu=0.05, kernel="rbf", gamma='scale')
            svm_labels = svm_model.fit_predict(X)

            knn_labels = knn_outlier(X, k=5, contamination=contamination)
            avg_knn_labels = avg_knn_outlier(X, k=5, contamination=contamination)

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
        
        full_data = cleaned_data
        st.write("Final Data to be fited for the alogorithm")
        st.dataframe(full_data.head())  



   # Check if both numeric and categorical data are available
   if 'numeric_df' in st.session_state and 'categorical_df' in st.session_state:
        numeric = st.session_state['numeric_df']
        categorical = st.session_state['categorical_df']
        combined_df = pd.concat([numeric, categorical], axis=1)

    # Optionally store back to session_state
        st.session_state['combined_df'] = combined_df


        



############## Applying Machine Learning Techniques For Detecting anomalies 
        result =  ensemble_outlier_detection(full_data)
        if result:
         

            final_labels, results_df = result 
            

            st.write("Outlier Detection Results")
        

                    # Append results to display
           
            data_with_labels = combined_df
            #data_with_labels = full_data.copy()
            data_with_labels['Anomaly'] = final_labels    
            st.dataframe(data_with_labels)
            #st.dataframe(data_with_labels[data_with_labels['Anomaly'] == -1])  # Show only anomalies
            import plotly.express as px
            def plot_scatter(data_with_labels):
                x_axis = st.selectbox("X-axis", data_with_labels.columns)
                y_axis = st.selectbox("Y-axis", data_with_labels.columns, index=None)
                default_column = "Anomaly"
                default_index = list(data_with_labels.columns).index(default_column)
                
                h_over = st.selectbox("", data_with_labels.columns, index=default_index)
                fig = px.scatter(data_with_labels, x=x_axis, y=y_axis,color=h_over)
               
                st.plotly_chart(fig, use_container_width=True) 
            plot_scatter(data_with_labels) 
               



                    # Optional: show how each model voted
            with st.expander("Model Votes"):
                    st.dataframe(results_df)   




###################### Shap Vlaue Explanation for the Outlier Detected
            if 'shap_values' in st.session_state:
                st.write("Here is shap value")
               # explain_with_shap(data_with_labels)




   else:
       st.warning("Please upload or Preprocesse data ")
       
  
       

            





