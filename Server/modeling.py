import streamlit as st
from ydata_profiling.config import Config
import pandas as pd
import streamlit as st
import numpy as np
import joblib
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor 

import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from Server.select_column_by_type import select_columns_by_type




def modeling( ):
    st.subheader("Well come to Data modeling page ")
    st.write("This platform will allow you to view models")
    