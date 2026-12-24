import pandas as pd
import plotly.express as px
import streamlit as st
from src.llm import perguntar_openRouter

from src.metrics import(
    receita_total, total_pedidos_concluido, perc_pedidos_cancelados, receita_mes,total_produtos_vendidos,cliente_unico,ticket_medio,
)

@st.cache_data
def carregar_dados():
    return pd.read_csv('data/processed/sales_processed.csv', sep=';', parse_dates=['data'], decimal=',')

def cabecalho_pagina():
    st.title("DataPilot")
    st.caption("Painel de vendas")

def painel_numeros_metricas(df: pd.DataFrame) -> pd.DataFrame:
    col1, col2, col3 = st.columns(3)
    col1.metric("Receita Total", f"R$ {receita_total(df):.2f}")
    col2.metric("Pedidos",total_pedidos_concluido(df) )
    col3.metric("Ticket Médio", f"R$ {ticket_medio(df):.2f}")

def graficos(df: pd.DataFrame) -> pd.DataFrame:
        dados = receita_mes(df)
        fig = px.line(dados, x='mes', y ='receita', markers=True, title='Receita por mês' )
        st.plotly_chart(fig, use_container_width=True)

def categoria_sidebar(df: pd.DataFrame) -> pd.DataFrame:
     categorias = sorted(df['categoria'].unique())
     selecionada = st.sidebar.multiselect('Categoria', categorias) 
    
     if selecionada:
        return df[df['categoria'].isin(selecionada)]
     else:
        return df

def painel(df: pd.DataFrame) -> pd.DataFrame:
    cabecalho_pagina()
    filtrado = categoria_sidebar(df)
    painel_numeros_metricas(filtrado)
    graficos(filtrado)

def chat(df: pd.DataFrame) -> pd.DataFrame:
    if "mensagens" not in st.session_state:
        st.session_state.mensagens = []

    for msg in st.session_state.mensagens:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    pergunta = st.chat_input("Pergunta sobre as vendas")
    if pergunta:
        with st.chat_message("user"):
            st.markdown(pergunta)
        with st.chat_message("assistant"):
            with st.spinner("Consultado os dados...."):
                resposta = perguntar_openRouter(pergunta, df)
            st.markdown(resposta)
        st.session_state.mensagens +=[
            {"role":"role", "content": pergunta},
            {"role": "assistant", "content": resposta}
        ]
def navigation(df):
    return st.navigation({
        "Menu": {
            st.Page(lambda: painel(df), title="Painel de relatórios", icon="📊", url_path="relatorios", default=True),
            st.Page(lambda: chat(df), title="Conversa com robo", url_path="conversas", icon="💬")
        }
    })

def main():
    st.set_page_config(page_title="DataPilot", page_icon="📊", layout="wide")
    df = carregar_dados()
    pagina = navigation(df)
    pagina.run()