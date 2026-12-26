import pandas as pd
import plotly.express as px
import streamlit as st

from src.pages.base_components import (
     painel_numeros_metricas, tres_graficos, cabecalho_pagina, graficos_vendas_mes
)

from src.metrics import(
    receita_total, total_pedidos_concluido, perc_pedidos_cancelados, receita_mes,total_produtos_vendidos
    ,cliente_unico,ticket_medio,canal_vendidos_por_pedidos,top_cidades_comprados,top_produtos_vendidos
)

def categoria_sidebar(df: pd.DataFrame) -> pd.DataFrame:
     categorias = sorted(df['categoria'].unique())
     selecionada = st.sidebar.multiselect('Categoria', categorias) 
    
     if selecionada:
        return df[df['categoria'].isin(selecionada)]
     else:
        return df

def metrics_painel(df: pd.DataFrame) -> pd.DataFrame:
    cabecalho_pagina("DataPilot","Painel de vendas" )
    filtrado = categoria_sidebar(df)
    painel_numeros_metricas(filtrado)
    graficos_vendas_mes(filtrado)
    tres_graficos(filtrado)
