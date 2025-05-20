import streamlit as st




def side_bar(df):

    is_file_uploaded = df is not None

    if st.sidebar.button("Data Profiling", disabled=not is_file_uploaded, use_container_width=True):
        st.session_state.page = "profiling"

    if st.sidebar.button("Data Preprocessing", disabled=not is_file_uploaded, use_container_width=True):
        st.session_state.page = "preprocessing"

    if st.sidebar.button("Modeling", disabled=not is_file_uploaded, use_container_width=True):
        st.session_state.page = "modeling"

    if st.sidebar.button("Chatbot", disabled=not is_file_uploaded, use_container_width=True):
        st.session_state.page = "chatbot"

 