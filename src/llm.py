import json
import os
import pandas as pd

from dotenv import load_dotenv
from openrouter import OpenRouter

from src.metrics import(
    receita_total, total_pedidos_concluido, perc_pedidos_cancelados, 
    receita_mes,total_produtos_vendidos,top_produtos_vendidos, top_cidades_comprados,
    canal_vendidos_por_pedidos
)

load_dotenv()

def contexto(df: pd.DataFrame) -> pd.DataFrame:
    return {
        "receita_total": receita_total(df),
        "quantidade_pedidos": total_pedidos_concluido(df),
        "produtos_vendidos": total_produtos_vendidos(df),
        "taxa_cancelamento": perc_pedidos_cancelados(df),
        "top_5_produtos_vendidos": top_produtos_vendidos(df).to_dict("records"),
        "top_cidades_mais_comprado": top_cidades_comprados(df).to_dict("records"),
        "canal_vendidos_por_pedidos": canal_vendidos_por_pedidos(df).to_dict("records"),
        "receita_por_mes": receita_mes(df).to_dict("records")
    }

#configurar quais categorias deve ser filtrado
def create_tool(df: pd.DataFrame)-> pd.DataFrame:
    categorias = sorted(df['categoria'].dropna().unique())
    return [{
        "type": "function",
        "function": {
        "name": "category_report",
        "description": "Gera o relatório de vendas. Sem categorias, gera o relatório geral.",
        "parameters": {
            "type": "object",
            "properties": {
                "categorias": {
                    "type": "array",
                    "items": {
                        "type": "string",
                        "enum": categorias,
                    },
                    "description": "Categorias citadas pelo usuário.",
                },
            },
        },
    },
    }]

def category_report(df: pd.DataFrame, categorias= None) -> dict:
    todas = sorted(df['categoria'].dropna().unique())
    pedidos = categorias or []
    validas = [c for c in pedidos if c in todas]
    ignorada = [c for c in pedidos if c not in todas]

    if not validas:
        validas = todas

    filtrado = df[df['categoria'].isin(validas)]
    resultado = {
        "tipo": "geral" if validas == todas else "por categoria(s)",
        "total": contexto(filtrado),
        "por_categoria": {
            c: contexto(filtrado[filtrado['categoria'] == c]) for c in validas
        },
    }

    if ignorada:
        resultado["nao_encontradas"] = ignorada

    return resultado   

def introducao():
    return """Você é um assistente de vendas.
Responda em português do Brasil, de forma simples.
Para qualquer pergunta sobre vendas, use a ferramenta category_report.
Use somente os dados que ela devolver. Se eles não tiverem a resposta,
diga que você não tem essa informação.
Se o tipo for "geral", diga que o relatório considera todas as categorias.
Se houver "nao_encontradas", avise que essas categorias não existem na base."""

def base_prompt(perguta, contexto):
    dados = json.dumps(contexto, default=float, ensure_ascii=False)
    print(f"dados: {dados}")
    return f"""Você é assistente de vendas. Responda em portugês do Brasil, de forma simples. 
use somente os dados calculados abaixo. Se não tiverem a resposta, diga que você não tem essa informação.
Dados calculados: {dados}
Pergunta: {perguta}
"""

def perguntar_openRouter(pergunta, df: pd.DataFrame) -> pd.DataFrame:
    cliente = OpenRouter(api_key=os.environ['OPENROUTER_API_KEY'])
    modelo = os.getenv('OPENROUTER_MODEL','openrouter/free')
    ferramentas = create_tool(df)

    # monta a conversa
    mensagens = [
        {"role": "system", "content": introducao()},
        {"role": "user", "content": pergunta}
    ]

    # Primeira chamada: o modelo lê a pergunta e pede ferramenta
    resposta = cliente.chat.send(
        model=modelo,
        messages=mensagens,
        tools=ferramentas,
        tool_choice="auto"
    )

    mensagem = resposta.choices[0].message

    # se não pediu ferramenta: Já é a reposta final
    if not mensagem.tool_calls:
        return mensagem.content

    # o python filtra e calcula
    mensagens.append(mensagem)
    for call in mensagem.tool_calls:
        print("O modelo pediu:", call.function.name, call.function.arguments)
        argumentos = json.loads(call.function.arguments or "{}")
        resultado = category_report(df, argumentos.get("categorias"))

        mensagens.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": json.dumps(resultado, default=float,ensure_ascii=False)
        })

    # segunda chamada: o modelo explica o resultado

    final = cliente.chat.send(
        model=modelo,
        messages=mensagens,
        tools=ferramentas,
    )

    return final.choices[0].message.content

    # prompt = base_prompt(pergunta, contexto(df))

    # resposta = cliente.chat.send(
    #     model=modelo,
    #     messages=[{"role":"user", "content": prompt}],
    # )
    # return resposta.choices[0].message.content