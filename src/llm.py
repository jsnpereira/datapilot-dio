import json
import os
import pandas as pd

from dotenv import load_dotenv
from openrouter import OpenRouter

from src.metrics import(
    receita_total, total_pedidos_concluido, perc_pedidos_cancelados, 
    receita_mes,total_produtos_vendidos,cliente_unico,ticket_medio,
)

load_dotenv()

def contexto(df: pd.DataFrame) -> pd.DataFrame:
    return {
        "receita_total": receita_total(df),
        "total_pedidos": total_pedidos_concluido(df),
        "produtos_vendidos": total_produtos_vendidos(df),
        "cliente_unicos": cliente_unico(df),
        "taxa_cancelamento": perc_pedidos_cancelados(df),
        "receita_por_mes": receita_mes(df).to_dict("records")
    }

def base_prompt(perguta, contexto):
    dados = json.dumps(contexto, default=float, ensure_ascii=False)
    return f"""Você é assistente de vendas. Responda em portugês do Brasil, de forma simples. 
use somente os dados calculados abaixo. Se não tiverem a resposta, diga que você não tem essa informação.
Dados calculados: {dados}
Pergunta: {perguta}
"""
def perguntar_openRouter(pergunta, df: pd.DataFrame) -> pd.DataFrame:
    cliente = OpenRouter(api_key=os.environ['OPENROUTER_API_KEY'])
    modelo = os.getenv('OPENROUTER_MODEL','openrouter/free')
    prompt = base_prompt(pergunta, contexto(df))

    resposta = cliente.chat.send(
        model=modelo,
        messages=[{"role":"user", "content": prompt}],
    )
    return resposta.choices[0].message.content