import streamlit as st
import numpy as np
import pandas as pd
import matplotlib as plt
import seaborn as sns
import plotly.express as px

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

if plot:

    st.text('Size represents primary parameter')
    st.text('Colourize represents secondary parameter')

    
    if select_state == 'Overall India':
        fig = px.scatter_map(df, lat="Latitude", lon="Longitude", size=primary, color=secondary, zoom=4,size_max=35,
                                map_style="carto-positron",width=1200,height=700,hover_name='District')

        st.plotly_chart(fig,use_container_width=True)
    else:
        state_df = df[df['State'] == select_state]

        fig = px.scatter_map(state_df, lat="Latitude", lon="Longitude", size=primary, color=secondary, zoom=6, size_max=35,
                                map_style="carto-positron", width=1200, height=700,hover_name='District')

        st.plotly_chart(fig, use_container_width=True)