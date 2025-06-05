

import streamlit as st 
st.set_page_config(layout='wide',page_title="Data Anomaly Detection tool",page_icon='Pictures/ahri.png')


from UI.navbar import  navbar
from UI.home import home
from UI.load_data import load_data 
from UI.rule_based_ano import rule_based_anomaly_detection
from UI.side_bar import sidebar_navbar


#from Server.profile import profile 
from Server.preprocessing import preprocessing
from Server.modeling import modeling
from Server.data_visualization import data_visualization  
from Server.quantile import Quantile
from Server.authencoder import autoencoder  


################################# Sticky Header ############################### 
###############################################################################
 
header = st.container()
header.title("Data Anomaly Detection Tool")
header.write("""<div class='fixed-header'/>""", unsafe_allow_html=True)


st.markdown(
    """
<style>
    div[data-testid="stVerticalBlock"] div:has(div.fixed-header) {
        position: sticky;
        top: 1.875rem;
        background-color: white;
        z-index: 999;
        text-align: center;
        color: #68c7ac;
    }
    .fixed-header {
        border-bottom: 1px solid black;
    }
</style>
    """,
    unsafe_allow_html=True
)  
########################################################################################






#####  The Main Function 
def main(): 

     #  Initialize session state
    if "page" not in st.session_state:
        st.session_state.page = "home"
        st.write("🔍 Current page:", st.session_state.page)
        
   
    df, file_name = load_data()  
    
    with st.sidebar:
           sidebar_navbar()
    page = st.session_state.page.lower()
    
    if page == "home":
            home()
    elif page == "profile":
        st.subheader("🧪 Data Profiling Page") 
        from Server.profile import profile
        profile(df) 
       
    elif page == "rule":
           rule_based_anomaly_detection(df)

    elif page == "preprocessing":
        
           preprocessing(df, file_name)
            
    elif page == "modeling":
                modeling() 
                
            
    elif page == "data_visualization":
            data_visualization(df)


    elif page == "quantile1":
           st.write("comming soon")
           Quantile()
    elif page == "authencoder":
           st.write("comming soon")
           #autoencoder(df)
    
    else:
            
            st.error("404 - Page not found.")

 



#calling main function 
if __name__ == "__main__":
    main()   