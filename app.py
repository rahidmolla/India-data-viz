import streamlit as st
import numpy as np
import pandas as pd
import matplotlib as plt
import seaborn as sns
import plotly as pt

df = pd.read_csv("india.csv")

st.set_page_config(page_title="India Data Analysis", page_icon=":bar_chart:", layout="wide")