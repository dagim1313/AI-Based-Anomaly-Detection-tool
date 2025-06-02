import streamlit as st
import pandas as pd
import io

# Build individual column rule (unchanged)
def build_column_rule(df, col):
    col_dtype = df[col].dtype
    with st.expander(f"Define rule for `{col}`"):
        if pd.api.types.is_numeric_dtype(col_dtype):
            operator = st.selectbox("Operator", [">", "<", ">=", "<=", "==", "!="], key=f"op_{col}")
            threshold = st.number_input("Threshold", key=f"val_{col}")
            return f"(`{col}` {operator} {threshold})"

        elif pd.api.types.is_categorical_dtype(col_dtype) or col_dtype == object:
            unique_values = df[col].dropna().unique().tolist()
            selected = st.multiselect("Select anomaly values", unique_values, key=f"cat_{col}")
            if selected:
                values_str = ", ".join([f"'{v}'" for v in selected])
                return f"(`{col}` in [{values_str}])"
    return None

<<<<<<< HEAD
########### This Functions allows users to set a rule in flexiable way to identify the anomaly 
    

=======
# Main function with cross-field support
>>>>>>> 4922f383521c70a3e06f0a3dcc3f9de1579e6a97
def rule_based_anomaly_detection(df):
    st.title("Rule-Based Anomaly Detection with Cross-Field Logic")

    if df is not None:
        st.markdown("## Step 1: Select columns for individual rules")
        selected_columns = st.multiselect("Select one or more columns", df.columns)

        logic_type = st.radio("Combine all rules with", ["AND", "OR"], horizontal=True)
        logic_symbol = " & " if logic_type == "AND" else " | "

        query_parts = []

        # Build simple per-column rules
        if selected_columns:
            st.markdown("## Step 2: Define rules per column")
            for col in selected_columns:
                rule = build_column_rule(df, col)
                if rule:
                    query_parts.append(rule)

        # Add custom cross-field logic
                # Step 3: Build cross-field rule with dropdowns
        st.markdown("## Step 3: (Optional) Add a cross-field rule")

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("First Column")
            left_col = st.selectbox("", df.columns, key="left_col")
        with col2:
            st.subheader("Second Column")
            right_col = st.selectbox("", df.columns, key="right_col", help="Select the second column")
        st.subheader("Choose Operator")
        operator = st.selectbox("Operator", [">", "<", ">=", "<=", "==", "!="], key="cross_op",index=None)

        if left_col and right_col and operator:
            cross_rule = f"({left_col} {operator} {right_col})"
            st.success(f"📌 Cross-field rule: `{cross_rule}`")
            query_parts.append(cross_rule)


        # Combine and apply
        if query_parts:
            st.markdown("## Step 4: Review and apply rules")
            full_query = logic_symbol.join(query_parts)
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
                    st.info("No anomalies found for the current rule(s).")
            except Exception as e:
                st.error(f"Error applying rule: {e}")
        else:
            st.info("Define at least one rule to begin anomaly detection.")
    else:
        st.info("please upload the Data to apply rule based anomaly detection")
