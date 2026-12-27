import pandas as pd
import streamlit as st
from src.llm import perguntar_openRouter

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
            {"role":"user", "content": pergunta},
            {"role": "assistant", "content": resposta}
        ]