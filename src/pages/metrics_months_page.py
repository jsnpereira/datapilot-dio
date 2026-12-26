import pandas as pd
import plotly.express as px
import streamlit as st
from streamlit.delta_generator import DeltaGenerator
from src.llm import perguntar_openRouter

from src.metrics import(
    receita_total, total_pedidos_concluido, perc_pedidos_cancelados, receita_mes,total_produtos_vendidos
    ,cliente_unico,ticket_medio,canal_vendidos_por_pedidos,top_cidades_comprados,top_produtos_vendidos
)

def cabecalho_pagina():
    st.title("DataPilot")
    st.caption("Painel de vendas mensal")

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

def painel_numeros_metricas(df: pd.DataFrame) -> pd.DataFrame:
    col1, col2, col3 = st.columns(3)
    col1.metric("Receita Total", f"R$ {receita_total(df):.2f}")
    col2.metric("Pedidos",total_pedidos_concluido(df) )
    col3.metric("Ticket Médio", f"R$ {ticket_medio(df):.2f}")

def graficos_vendas_mes(df: pd.DataFrame) -> pd.DataFrame:
        dados = receita_mes(df)
        fig = px.line(dados, x='mes', y ='receita', markers=True, title='Receita por mês' )
        st.plotly_chart(fig, use_container_width=True)

def canal_pedidos(coluna, df: pd.DataFrame) -> pd.DataFrame:
    canal = px.bar(canal_vendidos_por_pedidos(df),x='canal', y='pedido_id',
                    title="Pedidos por canal")
    coluna.plotly_chart(canal, width='stretch')

def top_produtos(coluna, df: pd.DataFrame) -> pd.DataFrame:
    produto = px.bar(top_produtos_vendidos(df),x='produto', y='quantidade',
                    title="Os 5 top produdos mais vendidos")
    coluna.plotly_chart(produto, width='stretch')

def top_cidades(coluna, df: pd.DataFrame) -> pd.DataFrame:
    cidades = px.bar(top_cidades_comprados(df),x='cidade', y='quantidade',
                    title="Os 5 top cidades mais comprado")
    coluna.plotly_chart(cidades, width='stretch')

def tres_graficos(df: pd.DataFrame) -> pd.DataFrame: 
    col1, col2, col3 = st.columns(3)
    top_produtos(col1,df)
    top_cidades(col2,df)
    canal_pedidos(col3,df)


def metrics_mensal_painel(df: pd.DataFrame) -> pd.DataFrame:
    cabecalho_pagina()
    filtrado = data_sidebar(df)
    painel_numeros_metricas(filtrado)
    # graficos_vendas_mes(filtrado)
    tres_graficos(filtrado)
