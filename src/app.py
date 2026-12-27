import pandas as pd
import streamlit as st
from src.pages.metrics_page import metrics_painel
from src.pages.chat_page import chat
from src.pages.metrics_months_page import monthly_metrics_painel


@st.cache_data
def carregar_dados():
    return pd.read_csv('data/processed/sales_processed.csv', sep=';', parse_dates=['data'], decimal=',')


def navigation(df):
    return st.navigation({
        "Menu": [
            st.Page(lambda: metrics_painel(df), title="Painel de relatórios", icon="📊", url_path="relatorios", default=True),
            st.Page(lambda: monthly_metrics_painel(df), title="Painel de relatórios mensal", icon="📊", url_path="relatorio_mensal"),
            st.Page(lambda: chat(df), title="Conversa com robo", url_path="conversas", icon="💬")
        ]
    })

def main():
    st.set_page_config(page_title="DataPilot", page_icon="📊", layout="wide")
    df = carregar_dados()
    pagina = navigation(df)
    pagina.run()