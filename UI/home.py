import streamlit as st
import streamlit.components.v1 as components
import os
import base64


# Load dashboard-specific CSS
def load_css(css_file):
    with open(os.path.join("style", "home.css")) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Load CSS from style folder
load_css(os.path.join("style", "home.css"))

# 🔹 Load background.html animation
def render_animated_container():
    html_path = os.path.join(os.path.dirname(__file__), "background.html")
    with open(html_path, 'r', encoding='utf-8') as f:
        html_code = f.read()
    components.html(html_code, height=400, scrolling=False)



def home():

     # Section 1: Header or Introduction
    with st.container():
        
        st.title("Well come to Data anomaly detection tool")
        # st.write("#")
        left_column, right_column = st.columns(2)
        with left_column:
            st.subheader("What is Anomaly Detection?")
            st.write("""
                Anomaly detection, or outlier detection, is the identification of observations,
                events or data points that deviate from what is usual, standard or expected,
                making them inconsistent with the rest of a data set.
            """)
            render_animated_container()
        with right_column:
            st.write("#")
            img_path = os.path.join("Pictures", "ano1.jpg")
            if os.path.exists(img_path):
                st.image(img_path, use_container_width=True)
            else:
                st.error(f"Image not found at {img_path}")
        st.write("##")
      

    # -----Section 2: Title-----
    with st.container():
        col1, col2  = st.columns(2)
        with col1:
            st.subheader("Technics of Anomaly Detection")
        with col1:
            st.write("")
       

    

    # -----Section 3:  -----
    with st.container():
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            img_path = os.path.join("Pictures", "g.gif")
            if os.path.exists(img_path):
                st.image(img_path, use_container_width=True)
                st.write("""For multivariate outliers, we generally use machine learning algorithms. 
                         Because of their depth and strength, they are able to find intricate patterns 
                         in complex datasets:""")
            else:
                st.error(f"Image not found at {img_path}")
        with col2:
            st.subheader("Isolation Forest")
            st.write("""
                

                Isolation Forest: uses a collection of isolation trees (similar to decision trees
                that recursively divide complex datasets until each instance is isolated. 
                The instances that get isolated the quickest are considered outliers.
               
                
                            """)
        with col3:
            st.subheader("Local Outlier Factor (LOF)")
            st.write("""
                Local Outlier Factor (LOF): LOF measures the local density deviation of a 
                sample compared to its neighbors. Points with significantly lower density are chosen as outliers.
            """)
        with col4:
            st.subheader("Reconstruction-based methods")
            st.write("""
                  Reconstruction-based methods learn a representation or a model of the normal data using some 
                     neural network or dimensionality reduction technique, such as autoencoder, principal component
                      analysis (PCA), 
                
            """)

     # Section 3: Footer or Additional Notes
    with st.container():
        st.write("##")
        img_path = os.path.join("Pictures", "tech3.jpg")
        if os.path.exists(img_path):
            st.image(img_path, use_container_width=True)
        else:
           st.error(f"Image not found at {img_path}")
        render_animated_container()

    
    # with st.container():
    #     st.markdown("---")
    #     st.write("© 2025 Anomaly Detection Team | Powered by Streamlit")
