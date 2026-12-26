import pandas as pd
import plotly.express as px
import streamlit as st

from src.pages.base_components import (
    painel_numeros_metricas, tres_graficos, cabecalho_pagina
)

def data_sidebar(df: pd.DataFrame) -> pd.DataFrame:
    anos = sorted(df['ano'].unique())
    ano = st.sidebar.selectbox('Ano *', anos, index=None, placeholder='Escolha o ano')

    meses = sorted(df[df['ano'] == ano]['mes'].unique())
    mes = st.sidebar.selectbox('Mês', meses, index=None, placeholder='Escolha o mês', disabled= ano is None)

    if ano is None:
        st.info('Escolha um ano na barra lateral para ver o painel')
        st.stop()

    df = df[df['ano']== ano]
    if mes is None:
        return df
    else:
        return df[df['mes'] == mes]


def metrics_mensal_painel(df: pd.DataFrame) -> pd.DataFrame:
    cabecalho_pagina("DataPilot","Painel de vendas mensal" )
    filtrado = data_sidebar(df)
    painel_numeros_metricas(filtrado)
    tres_graficos(filtrado)
