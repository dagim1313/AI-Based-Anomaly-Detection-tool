
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from Server.select_column_by_type import select_columns_by_type
from Server.preprocessing import preprocessing

def modeling(final_data):
    if final_data is not None:
       

        st.dataframe(final_data.head())
    