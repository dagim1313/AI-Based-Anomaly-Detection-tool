

import streamlit as st 
st.set_page_config(layout='wide',page_title="Data Anomaly Detection tool",page_icon='Pictures/ahri.png')


<<<<<<< HEAD
from UI.header import header_func
=======
from UI.navbar import  navbar
>>>>>>> 0aa08b55f8c440043d621210a33dbe35d787ab1d
from UI.home import home
from UI.load_data import load_data 
from UI.rule_based_ano import rule_based_anomaly_detection



<<<<<<< HEAD
from Server.profile import profile 
=======
#from Server.profile import profile 
>>>>>>> 0aa08b55f8c440043d621210a33dbe35d787ab1d
from Server.preprocessing import preprocessing
from Server.modeling import modeling
from Server.data_visualization import data_visualization  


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
    navbar()   

     # Route to the correct page based on session state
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
            st.subheader("📄 Data visualization")
            st.write("visualiseed data .")
    
    
    else:
            st.error("404 - Page not found.")

 


#calling main function 
if __name__ == "__main__":
    main()   




