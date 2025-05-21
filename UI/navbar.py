import streamlit as st
import pandas as pd
import base64
import os


def navbar():
   
   
    menu_items = {
        "Home": "home",
        "Data Profiling": "profile",
        "RB Based Anomaly Detection  ": "rule",
        "Preprocessing": "preprocessing",
        
        "Modeling": "modeling",
        "Data visualization": "data_visualization",      
        
        
    }

    if "page" not in st.session_state:
         st.session_state.page = "home"

        # Load custom CSS
    with open(os.path.join("style", "navbar.css")) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)  
        

     # Build navbar HTML
    logo_path = os.path.join("Pictures", "ahri.png")
    logo_html = ""
    if os.path.exists(logo_path):
        img_bytes = open(logo_path, "rb").read()
        encoded = base64.b64encode(img_bytes).decode()
        logo_html = f'<div class="navbar-logo"><img src="data:image/png;base64,{encoded}"></div>'
    else:
        logo_html = '<div class="navbar-logo"><strong>LOGO</strong></div>'

    st.markdown(f"""
    <div class="navbar-links">
        {logo_html}
        
        
    """, unsafe_allow_html=True)
    cols = st.columns(len(menu_items))
    for i, (label, value) in enumerate(menu_items.items()):
        with cols[i]:
            if st.button(label, key=value):
                st.session_state.page = value
                # st.experimental_rerun()

    st.markdown("</div></div>", unsafe_allow_html=True)

    # Add top spacing so content isn't hidden behind navbar
    st.markdown("<div style='margin-top:75px'></div>", unsafe_allow_html=True)


