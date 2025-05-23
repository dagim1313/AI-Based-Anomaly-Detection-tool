import streamlit as st

import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px


def data_visualization(df):
    st.subheader("Numerical Data Visualization ")

    if df is not None:
        numeric_df = df.select_dtypes(include=['float64', 'int64'])

        if numeric_df.empty:
            st.warning("⚠️ No numeric columns found in the dataset.")
            return

        st.subheader("🔍 Quick Summary")
        st.write(numeric_df.describe())

        plot_type = st.selectbox("📊 Select Visualization Type",
                                 ["Scatter Plot", "Correlation Matrix", "Violin Chart", "Summary Report"])

        def plot_scatter():
            x_axis = st.selectbox("X-axis", numeric_df.columns)
            y_axis = st.selectbox("Y-axis", numeric_df.columns, index=None)
            h_over = st.selectbox("color", numeric_df.columns, index=None)
            fig = px.scatter(numeric_df, x=x_axis, y=y_axis,color=h_over)
            st.plotly_chart(fig, use_container_width=True)

        def plot_correlation():
            st.write("🔗 Correlation Heatmap")
            corr = numeric_df.corr()
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
            st.pyplot(fig)

        def plot_violin():
            y_axis = st.selectbox("Variable", numeric_df.columns)
            fig = px.violin(numeric_df, y=y_axis, box=True, points="all")
            st.plotly_chart(fig, use_container_width=True)

        def summary_report():
            st.subheader("📋 Summary Report")
            st.markdown(f"- **Rows:** {numeric_df.shape[0]}")
            st.markdown(f"- **Columns:** {numeric_df.shape[1]}")
            st.markdown("### 🔍 Missing Values")
            st.write(numeric_df.isnull().sum())

        # Execute selected visualization
        if plot_type == "Scatter Plot":
            plot_scatter()
        elif plot_type == "Correlation Matrix":
            plot_correlation()
        elif plot_type == "Violin Chart":
            plot_violin()
        elif plot_type == "Summary Report":
            summary_report()

    else:
        st.info("Please upload a cleaned dataset to begin.")
