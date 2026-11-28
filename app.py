import streamlit as st
import numpy as np
import pandas as pd
import matplotlib as plt
import seaborn as sns
import plotly as pt

df = pd.read_csv("india.csv")

st.set_page_config(page_title="India Data Analysis", page_icon=":bar_chart:", layout="wide")

state_list = df['State'].unique()
state_list.insert(0, 'Overall India')

st.title("India Data Analysis")
st.sidebar.title("India Data Analysis")

select_state = st.sidebar.selectbox("Select a State", state_list)
primary = st.sidebar.selectbox("Select Primary Parameter", sorted(df.columns[5:]))
secondary = st.sidebar.selectbox("Select Secondary Parameter", sorted(df.columns[5:]))

plot = st.sidebar.button("Plot Graph")