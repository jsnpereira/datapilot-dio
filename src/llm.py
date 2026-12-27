import json
import os
import pandas as pd

from dotenv import load_dotenv
from openrouter import OpenRouter

from src.metrics import(
    total_revenue, total_completed_orders, canceled_orders_perc, 
    month_revenue,total_products_sold,top_producs_sales, top_cities_sales,
    orders_sales_chanel
)

load_dotenv()

def context(df: pd.DataFrame) -> pd.DataFrame:
    return {
        "receita_total": total_revenue(df),
        "quantidade_pedidos": total_completed_orders(df),
        "produtos_vendidos": total_products_sold(df),
        "taxa_cancelamento": canceled_orders_perc(df),
        "top_5_produtos_vendidos": top_producs_sales(df).to_dict("records"),
        "top_cidades_mais_comprado": top_cities_sales(df).to_dict("records"),
        "canal_vendidos_por_pedidos": orders_sales_chanel(df).to_dict("records"),
        "receita_por_mes": month_revenue(df).to_dict("records")
    }

# Configure which categories should be filtered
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

def category_report(df: pd.DataFrame, categories= None) -> dict:
    all_categories = sorted(df['categoria'].dropna().unique())
    orders = categories or []
    valid_categories = [c for c in orders if c in all_categories]
    ignore = [c for c in orders if c not in all_categories]

    if not valid_categories:
        valid_categories = all_categories

    filtered = df[df['categoria'].isin(valid_categories)]
    result = {
        "tipo": "geral" if valid_categories == all_categories else "por categoria(s)",
        "total": context(filtered),
        "por_categoria": {
            c: context(filtered[filtered['categoria'] == c]) for c in valid_categories
        },
    }

    if ignore:
        result["nao_encontradas"] = ignore

    return result   

def introduction():
    return """Você é um assistente de vendas.
Responda em português do Brasil, de forma simples.
Para qualquer pergunta sobre vendas, use a ferramenta category_report.
Use somente os dados que ela devolver. Se eles não tiverem a resposta,
diga que você não tem essa informação.
Se o tipo for "geral", diga que o relatório considera todas as categorias.
Se houver "nao_encontradas", avise que essas categorias não existem na base."""

def ask_openRouter(pergunta, df: pd.DataFrame) -> pd.DataFrame:
    client = OpenRouter(api_key=os.environ['OPENROUTER_API_KEY'])
    openrouter_model = os.getenv('OPENROUTER_MODEL','openrouter/free')
    tool = create_tool(df)

    # Build the chat conversation
    llm_messages = [
        {"role": "system", "content": introduction()},
        {"role": "user", "content": pergunta}
    ]


    # First call: the model read the ask and request the tool
    response = client.chat.send(
        model=openrouter_model,
        messages=llm_messages,
        tools=tool,
        tool_choice="auto"
    )

    llm_message = response.choices[0].message

    # If user not request the tools, it will be final response
    if not llm_message.tool_calls:
        return llm_message.content

    # o python filtered and calculaded
  
    llm_messages.append(llm_message)
    for call in llm_message.tool_calls:
        print("O modelo pediu:", call.function.name, call.function.arguments)
        arguments = json.loads(call.function.arguments or "{}")
        results = category_report(df, arguments.get("categorias"))

        llm_messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": json.dumps(results, default=float,ensure_ascii=False)
        })

    # Second call: the model explain the result
    final = client.chat.send(
        model=openrouter_model,
        messages=llm_messages,
        tools=tool,
    )

    return final.choices[0].message.content