import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px


def data_visualization(df):
    st.title("Data Visualization Page")

    if df is not None:
        numeric_df = df.select_dtypes(include=['float64', 'int64'])

        if numeric_df.empty:
            st.warning("⚠️ No numeric columns found in the dataset.")
            return

        st.subheader("🔍 Quick Summary")
        st.write(numeric_df.describe())

        plot_type = st.selectbox("📊 Select Visualization Type", 
                                 ["Scatter Plot", "Bar Plot", "Correlation Matrix", "Violin Chart", "Histogram", "Summary Report", "Map View"],
                                 index=None)

        def plot_scatter():
            x_axis = st.selectbox("X-axis", numeric_df.columns)
            y_axis = st.selectbox("Y-axis", numeric_df.columns, index=None)
            h_over = st.selectbox("Color", numeric_df.columns, index=None)
            fig = px.scatter(numeric_df, x=x_axis, y=y_axis, color=h_over)
            st.plotly_chart(fig, use_container_width=True)

        def plot_bar():
            x_axis = st.selectbox("X-axis (Categorical or Group)", df.columns)
            y_axis = st.selectbox("Y-axis (Numeric)", numeric_df.columns)
            agg_func = st.selectbox("Aggregation Function", ["sum", "mean", "count", "max", "min"])

            if agg_func == "sum":
                data = df.groupby(x_axis)[y_axis].sum().reset_index()
            elif agg_func == "mean":
                data = df.groupby(x_axis)[y_axis].mean().reset_index()
            elif agg_func == "count":
                data = df.groupby(x_axis)[y_axis].count().reset_index()
            elif agg_func == "max":
                data = df.groupby(x_axis)[y_axis].max().reset_index()
            elif agg_func == "min":
                data = df.groupby(x_axis)[y_axis].min().reset_index()

            fig = px.bar(data, x=x_axis, y=y_axis)
            st.plotly_chart(fig, use_container_width=True)

        def plot_correlation():
            st.write("🔗 Correlation Heatmap")
            corr = numeric_df.corr()
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
            st.pyplot(fig)

        def plot_violin():
            y_axis = st.multiselect("Variable", numeric_df.columns)
            fig = px.violin(numeric_df, y=y_axis, box=True, points="all")
            st.plotly_chart(fig, use_container_width=True)

        def plot_histogram():
            column = st.selectbox("Select Column for Histogram", numeric_df.columns)
            bins = st.slider("Number of Bins", min_value=5, max_value=100, value=30)
            fig = px.histogram(numeric_df, x=column, nbins=bins)
            st.plotly_chart(fig, use_container_width=True)

        def summary_report():
            st.subheader("📋 Summary Report")
            st.markdown(f"- **Rows:** {numeric_df.shape[0]}")
            st.markdown(f"- **Columns:** {numeric_df.shape[1]}")
            st.markdown("### 🔍 Missing Values")
            st.write(numeric_df.isnull().sum())

        def map_view():
            st.subheader("🗺️ Interactive Map (Plotly)")

            all_columns = df.columns.tolist()

            lat_col = st.selectbox("Select Latitude Column", all_columns, index=None)
            lon_col = st.selectbox("Select Longitude Column", all_columns, index=all_columns.index(lat_col) + 1 if lat_col and len(all_columns) > 1 else 0)

            if lat_col and lon_col:
                map_df = df.dropna(subset=[lat_col, lon_col])

                color_by = st.selectbox("Color by (optional)", [None] + list(df.columns))
                hover_data = st.multiselect("Hover data", options=list(df.columns), default=[lat_col, lon_col])

                try:
                    fig = px.scatter_mapbox(
                        map_df,
                        lat=lat_col,
                        lon=lon_col,
                        color=color_by if color_by else None,
                        hover_data=hover_data,
                        zoom=4,
                        height=600,
                    )
                    fig.update_layout(mapbox_style="open-street-map")
                    fig.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
                    st.plotly_chart(fig, use_container_width=True)

                except Exception as e:
                    st.error(f"⚠️ Error generating map: {e}")
            else:
                st.warning("Please select valid latitude and longitude columns.")

        ### Execute selected visualization
        if plot_type == "Scatter Plot":
            plot_scatter()
        elif plot_type == "Bar Plot":
            plot_bar()
        elif plot_type == "Correlation Matrix":
            plot_correlation()
        elif plot_type == "Violin Chart":
            plot_violin()
        elif plot_type == "Histogram":
            plot_histogram()
        elif plot_type == "Summary Report":
            summary_report()
        elif plot_type == "Map View":
            map_view()

    else:
        st.info("Please upload the data set in order to begin visualization")
