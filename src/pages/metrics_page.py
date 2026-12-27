import pandas as pd
import plotly.express as px
import streamlit as st

from src.pages.base_components import (
    numbers_metric_painel, page_header, montlhy_sales_graphics, three_graphics
)

def categories_sidebar(df: pd.DataFrame) -> pd.DataFrame:
     categories = sorted(df['categoria'].unique())
     selected = st.sidebar.multiselect('Categoria', categories) 
    
     if selected:
        return df[df['categoria'].isin(selected)]
     else:
        return df

def metrics_painel(df: pd.DataFrame) -> pd.DataFrame:
    page_header("DataPilot","Painel de vendas" )
    filtrado = categories_sidebar(df)
    numbers_metric_painel(filtrado)
    montlhy_sales_graphics(filtrado)
    three_graphics(filtrado)
