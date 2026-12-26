import pandas as pd
import plotly.express as px
import streamlit as st

from src.metrics import(
    receita_total, total_pedidos_concluido, receita_mes,
    ticket_medio,canal_vendidos_por_pedidos,top_cidades_comprados,top_produtos_vendidos
)

def painel_numeros_metricas(df: pd.DataFrame) -> pd.DataFrame:
    col1, col2, col3 = st.columns(3)
    col1.metric("Receita Total", f"R$ {receita_total(df):.2f}")
    col2.metric("Pedidos",total_pedidos_concluido(df) )
    col3.metric("Ticket Médio", f"R$ {ticket_medio(df):.2f}")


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

def graficos_vendas_mes(df: pd.DataFrame) -> pd.DataFrame:
        dados = receita_mes(df)
        fig = px.line(dados, x='mes', y ='receita', markers=True, title='Receita por mês' )
        st.plotly_chart(fig, use_container_width=True)

def cabecalho_pagina(title, caption):
    st.title(title)
    st.caption(caption)