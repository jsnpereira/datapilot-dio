import pandas as pd
import plotly.express as px
import streamlit as st

from src.pages.base_components import (
    numbers_metric_painel, three_graphics, page_header
)

def data_sidebar(df: pd.DataFrame) -> pd.DataFrame:
    years = sorted(df['ano'].unique())
    year = st.sidebar.selectbox('Ano *', years, index=None, placeholder='Escolha o ano')

    months = sorted(df[df['ano'] == year]['mes'].unique())
    month = st.sidebar.selectbox('Mês', months, index=None, placeholder='Escolha o mês', disabled= year is None)

    if year is None:
        st.info('Escolha um ano na barra lateral para ver o painel')
        st.stop()

    df = df[df['ano']== year]
    if month is None:
        return df
    else:
        return df[df['mes'] == month]


def monthly_metrics_painel(df: pd.DataFrame) -> pd.DataFrame:
    page_header("DataPilot","Painel de vendas mensal" )
    filtered = data_sidebar(df)
    numbers_metric_painel(filtered)
    three_graphics(filtered)
