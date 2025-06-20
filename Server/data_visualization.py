import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px


def data_visualization(df):
    st.title("Data Visualization Page")

    if df is not None:
        numeric_df = df.select_dtypes(include=['float64', 'int64'])

        if numeric_df.empty:
            st.warning("No numeric columns found in the dataset.")
            return

        st.subheader(" Quick Summary")
        st.write(numeric_df.describe())

        plot_type = st.selectbox("Select Visualization Type", 
                        ["Scatter Plot", "Bar Plot", "Line Graph", "Dual Axis Line Graph", "Density Plot",
                        "Correlation Matrix", "Violin Chart", "Histogram", "Summary Report", "Map View"],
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
                st.subheader("Correlation Heatmap")

                method = st.selectbox("Select Correlation Method", ["pearson", "kendall", "spearman"])

                selected_cols = st.multiselect("Select Variables for Correlation", numeric_df.columns, default=list(numeric_df.columns))

                if len(selected_cols) >= 2:
                    corr = numeric_df[selected_cols].corr(method=method)
                    fig, ax = plt.subplots(figsize=(10, 6))
                    sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
                    ax.set_title(f"Correlation Matrix ({method.title()} method)")
                    st.pyplot(fig)
                else:
                    st.warning("Please select at least two variables to compute correlation.")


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
            st.subheader(" Summary Report")
            st.markdown(f"- **Rows:** {numeric_df.shape[0]}")
            st.markdown(f"- **Columns:** {numeric_df.shape[1]}")
            st.markdown("###  Missing Values")
            st.write(numeric_df.isnull().sum())

        # New: Line Graph function
        def plot_line():
            x_axis = st.selectbox("X-axis", numeric_df.columns)
            y_axis = st.multiselect("Y-axis (select one or more)", numeric_df.columns)

            if y_axis:
                fig = px.line(numeric_df, x=x_axis, y=y_axis)
                st.plotly_chart(fig, use_container_width=True)

        def plot_density():
                column = st.selectbox("Select Column for Density Plot", numeric_df.columns)
                bw = st.slider("Bandwidth Adjustment", min_value=0.1, max_value=2.0, step=0.1, value=1.0)

                # Set a smaller figure size
                fig, ax = plt.subplots(figsize=(5, 3))  # width=6 inches, height=4 
                
                sns.kdeplot(data=numeric_df, x=column, fill=True, bw_adjust=bw, ax=ax)
                ax.set_title(f"Density Plot of {column} (bw_adjust={bw})")
                st.pyplot(fig)


        def plot_dual_axis_line():
                st.subheader("Dual-Axis Line Chart")

                x_axis = st.selectbox("X-axis", numeric_df.columns)
                y1_axis = st.selectbox("Y1-axis (left)", numeric_df.columns, key="y1")
                y2_axis = st.selectbox("Y2-axis (right)", numeric_df.columns, key="y2")

                if y1_axis != y2_axis:
                    fig = px.line(numeric_df, x=x_axis, y=[y1_axis])
                    fig.update_traces(name=y1_axis, yaxis="y1")

                    fig.add_scatter(x=numeric_df[x_axis], y=numeric_df[y2_axis],
                                    mode='lines', name=y2_axis, yaxis="y2")

                    fig.update_layout(
                        yaxis=dict(title=y1_axis),
                        yaxis2=dict(title=y2_axis, overlaying='y', side='right'),
                        xaxis=dict(title=x_axis),
                        title="Dual Axis Line Chart"
                    )
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.warning("Y1 and Y2 should be different columns.")


        def map_view():
            st.subheader(" Interactive Map (Plotly)")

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
                    st.error(f" Error generating map: {e}")
            else:
                st.warning("Please select valid latitude and longitude columns.")

                # Execute selected visualization
        if plot_type == "Scatter Plot":
            plot_scatter()
        elif plot_type == "Bar Plot":
            plot_bar()
        elif plot_type == "Line Graph":
            plot_line()
        elif plot_type == "Density Plot":
            plot_density()
        elif plot_type == "Correlation Matrix":
            plot_correlation()
        elif plot_type == "Violin Chart":
            plot_violin()
        elif plot_type == "Histogram":
            plot_histogram()
        elif plot_type == "Dual Axis Line Graph":
                plot_dual_axis_line()
        elif plot_type == "Summary Report":
            summary_report()
        elif plot_type == "Map View":
            map_view()


    else:
        st.info("Please upload the data set in order to begin visualization")
