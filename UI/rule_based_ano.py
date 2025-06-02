

import streamlit as st
import pandas as pd
import io



########### This Functions allows users to set a rule in flexiable way to identify the anomaly 
    

def rule_based_anomaly_detection(df):
    st.header("🔎 Rule-Based Anomaly Detection (Multiple Rules)")

    if df is not None:
        st.subheader("Step 1: Select columns to define rules on")
        selected_columns = st.multiselect("Choose columns", df.columns)

        if selected_columns:
            query_parts = []
            st.subheader("Step 2: Define rules for each column")

            for col in selected_columns:
                col_dtype = df[col].dtype
                st.markdown(f"### Rule for: `{col}`")

                if pd.api.types.is_numeric_dtype(df[col]):
                    operator = st.selectbox(f"Select operator for `{col}`", [">", "<", ">=", "<=", "==", "!="], key=col,index=None)
                    user_input = st.text_input(f"Enter threshold for `{col}` (leave blank for None)", key=f"thresh_{col}")
                    threshold = float(user_input) if user_input.strip() else None
                    query_parts.append(f"(`{col}` {operator} {threshold})")

                elif pd.api.types.is_categorical_dtype(df[col]) or df[col].dtype == object:
                    unique_values = df[col].dropna().unique().tolist()
                    selected_values = st.multiselect(f"Select anomaly values for `{col}`", unique_values, key=f"cat_{col}")
                    if selected_values:
                        formatted_values = ", ".join([f"'{v}'" for v in selected_values])
                        query_parts.append(f"(`{col}` in [{formatted_values}])")
                else:
                    st.warning(f"Unsupported data type for column: {col}")

            if query_parts:
                full_query = " & ".join(query_parts)
                st.markdown("### 🧪 Combined Rule (AND logic):")
                st.code(full_query)

                try:
                    anomalies = df.query(full_query)
                    st.markdown("### 🚨 Detected Anomalies")
                    st.dataframe(anomalies)

                    if not anomalies.empty:
                        csv_buffer = io.StringIO()
                        anomalies.to_csv(csv_buffer, index=False)
                        st.download_button(
                            label="📥 Download anomalies as CSV",
                            data=csv_buffer.getvalue(),
                            file_name="anomalies.csv",
                            mime="text/csv"
                        )
                    else:
                        st.info("No anomalies found for the combined rule.")
                except Exception as e:
                    st.error(f"Error applying combined rule: {e}")
        else:
            st.info("Please select at least one column to define a rule.")
    else:
        st.warning("Please Upload the file inorder to proceeed ")