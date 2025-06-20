import streamlit as st
import pandas as pd
import io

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



def rule_based_anomaly_detection(df):
    st.title("Rule-Based Anomaly Detection with Cross-Field Logic")

    if df is not None:
        ### Rule 1: Manual column-based rules
        st.markdown("## Rule One: Manual Rule Definition")
        selected_columns = st.multiselect("Select one or more columns", df.columns)

        logic_type = st.radio("Combine all rules with", ["AND", "OR"], horizontal=True)
        logic_symbol = " & " if logic_type == "AND" else " | "

        query_parts = []

        if selected_columns:
            st.markdown("### Define rules per selected column")
            for col in selected_columns:
                rule = build_column_rule(df, col)
                if rule:
                    query_parts.append(rule)



        ### Rule 2: ±2 Standard Deviation Toggle Section
        st.markdown("## Rule Two: ±2 Standard Deviation Anomaly Detection")
        enable_std = st.checkbox("🔍 Enable ±2 SD outlier rule")

        if enable_std:
            numeric_cols = df.select_dtypes(include='number').columns.tolist()
            std_cols = st.multiselect("Select numeric columns to apply ±2 SD rule", numeric_cols)

            for col in std_cols:
                mean = df[col].mean()
                std = df[col].std()
                lower = mean - 2 * std
                upper = mean + 2 * std
                std_rule = f"((`{col}` < {lower}) or (`{col}` > {upper}))"
                st.info(f"📏 Rule for `{col}`: {std_rule}")
                query_parts.append(std_rule)




        ### Rule 3: Cross-field Logic
        st.markdown("## Rule Three: Add Cross-Field Rule")
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("First Column")
            left_col = st.selectbox("", df.columns, key="left_col")
        with col2:
            st.subheader("Second Column")
            right_col = st.selectbox("", df.columns, key="right_col")

        st.subheader("Choose Comparison Operator")
        operator = st.selectbox("Operator", [">", "<", ">=", "<=", "==", "!="], key="cross_op", index=None)

        if left_col and right_col and operator:
            cross_rule = f"(`{left_col}` {operator} `{right_col}`)"
            st.success(f"📌 Cross-field rule: `{cross_rule}`")
            query_parts.append(cross_rule) 



        ####   Rule 4 :  previously downloaded data
        st.markdown("## Load Predefined Rule Logic")
        uploaded_rule_file = st.file_uploader("Upload a previously saved rule file", type=["txt"])

        predefined_rule = None
        if uploaded_rule_file is not None:
            try:
                predefined_rule = uploaded_rule_file.read().decode("utf-8").strip()
                st.success("✅ Rule logic loaded successfully.")
                # st.code(predefined_rule)
            except Exception as e:
                st.error(f"Error reading uploaded rule: {e}")






        ### Execute All Rules                
        if query_parts or predefined_rule:
            st.markdown("## Review Combined Query")
            full_query = predefined_rule if predefined_rule else logic_symbol.join(query_parts)

            st.code(full_query)

            # 📥 Download the defined rule logic as text
            rule_buffer = io.StringIO()
            rule_buffer.write(full_query)
            st.download_button(
                label="⬇️ Download Rule Logic",
                data=rule_buffer.getvalue(),
                file_name="defined_rules.txt",
                mime="text/plain"
            )

            try:
                anomalies = df.query(full_query)
                st.markdown("### 🚨 Detected Anomalies")
                st.info(f"Shapes of anomalies Detected: {anomalies.shape}")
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
            st.info("Define at least one rule or upload predefined rules to begin anomaly detection.")
    else:
        st.info("Please upload the data to apply rule-based anomaly detection.")
