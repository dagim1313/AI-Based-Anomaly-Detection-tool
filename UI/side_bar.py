

import streamlit as st
from streamlit_option_menu import option_menu




def sidebar_navbar():

 
   
    # Ensure session state has a default value
    if "page" not in st.session_state: 
        st.session_state.page = "home"


    st.sidebar.header("Main Navigation Bar")
    selected = option_menu(
        menu_title=None,
        options=[
            "Home",
            "Data Profiling",
            "RB Based Anomaly Detection",
            "Preprocessing",
            "ML-powerd",
            "Data Visualization",
            "QCAD",
            "Authoencoder"
        ],
        icons=[
            "house", "bar-chart-line", "exclamation-triangle", 
            "tools", "cpu", "graph-up", "graph-up"
        ],
        menu_icon="cast",  # Top icon (optional)
        default_index=0,
        orientation="vertical",
        styles={
            "container": {"padding": "0!important", "background-color": "#ffffff"},
            "icon": {"color": "black", "font-size": "18px"},
            "nav-link": {
                "font-size": "24px",
                "text-align": "left",
                "margin": "0px",
                "--hover-color": "#eee",
            },
            "nav-link-selected": {"background-color": "#446cbd"},
        },
    )



    # Map selected label to session state
    nav_map = {
        "Home": "home",
        "Data Profiling": "profile",
        "RB Based Anomaly Detection": "rule",
        "Preprocessing": "preprocessing",
        "ML-powerd": "modeling",
        "Data Visualization": "data_visualization",
        "QCAD": "quantile1",
        "Authoencoder" : "authencoder"
    }
    st.session_state.page = nav_map[selected]



