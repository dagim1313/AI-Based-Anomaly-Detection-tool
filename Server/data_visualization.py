import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
from Server.data_cleaning import data_cleaning

def data_visualization(df):
    st.subheader("👋 Welcome to the Data Visualization Page")
    # Call data_cleaning with df
   
    if df is not None:
        numeric_df, categorical_df = data_cleaning(df)
        # Separate numeric and categorical columns
        # numeric_df = df.select_dtypes(include=['float64', 'int64'])
        # categorical_df = df.select_dtypes(include=['object', 'category'])
    
        st.subheader("🔍 Quick Summary")
        st.write(numeric_df, categorical_df.describe(include='all'))

        plot_type = st.selectbox("📊 Select Visualization Type",
                                 ["Scatter Plot", "Correlation Matrix", "Violin Chart",
                                  "Geographic Distribution", "Summary Report"])

        numeric_df = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
        categorical_df = df.select_dtypes(include=['object', 'category']).columns.tolist()

        def plot_scatter():
            x_axis = st.selectbox("X-axis", numeric_df)
            y_axis = st.selectbox("Y-axis", numeric_df, index=None)
            hue = st.selectbox("Color by (optional)", categorical_df + [None])
            fig = px.scatter(df, x=x_axis, y=y_axis, color=hue)
            st.plotly_chart(fig, use_container_width=True)

        def plot_correlation():
            st.write("🔗 Correlation Heatmap")
            corr = df[numeric_df].corr()
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
            st.pyplot(fig)

        def plot_violin():
            y_axis = st.selectbox("Variable", numeric_df)
            x_axis = st.selectbox("Group by", categorical_df)
            fig = px.violin(df, y=y_axis, x=x_axis, box=True, points="all")
            st.plotly_chart(fig, use_container_width=True)

        def plot_geo():
            st.subheader("🌍 Geographic Distribution of Health Events / Resources")

            possible_lat_names = ['latitude', 'lat', 'col_lat', 'geo_lat', 'lat_value', 'cor_lat']
            possible_lon_names = ['longitude', 'lon', 'long', 'lng', 'col_long', 'geo_lon', 'long_value', 'cor_long']

            normalized_cols = {col.lower(): col for col in df.columns}

            lat_col = next((normalized_cols[name] for name in possible_lat_names if name in normalized_cols), None)
            lon_col = next((normalized_cols[name] for name in possible_lon_names if name in normalized_cols), None)

            if lat_col and lon_col:
                try:
                    df_geo = df[[lat_col, lon_col, 'adress', 'firstname', 'gender']].dropna()
                    df_geo = df_geo.rename(columns={lat_col: 'lat', lon_col: 'lon'})
                    fig = px.scatter_mapbox(
                        df_geo,
                        lat="lat",
                        lon="lon",
                        hover_name="firstname",
                        hover_data=["adress", "gender"],
                        zoom=5,
                        height=500
                    )
                    fig.update_layout(mapbox_style="open-street-map")
                    fig.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
                    st.plotly_chart(fig)
                except Exception as e:
                    st.error(f"❌ Plotly map failed: {e}")
            else:
                st.warning("⚠️ No valid lat/lon columns found.")


        def summary_report():
            st.subheader("📋 Summary Report")
            st.markdown(f"- **Rows:** {df.shape[0]}")
            st.markdown(f"- **Columns:** {df.shape[1]}")
            st.markdown("- **Missing values:**")
            st.write(df.isnull().sum())
            st.markdown("### 🧾 Value Counts (Top Categorical Columns)")
            for col in categorical_df[:3]:
                st.write(f"#### {col}")
                st.write(df[col].value_counts())

        # Execute selected visualization
        if plot_type == "Scatter Plot":
            plot_scatter()
        elif plot_type == "Correlation Matrix":
            plot_correlation()
        elif plot_type == "Violin Chart":
            plot_violin()
        elif plot_type == "Geographic Distribution":
            plot_geo()
        elif plot_type == "Summary Report":
            summary_report()
    else:
        st.info("Please upload a cleaned CSV file to begin.")
