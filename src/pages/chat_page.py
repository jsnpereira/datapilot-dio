import pandas as pd
import streamlit as st
from src.llm import ask_openRouter

def chat(df: pd.DataFrame) -> pd.DataFrame:
    if "mensagens" not in st.session_state:
        st.session_state.mensagens = []

    for msg in st.session_state.mensagens:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    ask = st.chat_input("Pergunta sobre as vendas")
    if ask:
        with st.chat_message("user"):
            st.markdown(ask)
        with st.chat_message("assistant"):
            with st.spinner("Consultado os dados...."):
                response = ask_openRouter(ask, df)
            st.markdown(response)
        st.session_state.mensagens +=[
            {"role":"user", "content": ask},
            {"role": "assistant", "content": response}
        ]