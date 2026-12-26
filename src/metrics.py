import pandas as pd

def pedidos_concluido(df: pd.DataFrame) -> pd.DataFrame:
    return df[df['status'] == 'concluído'].copy()

def receita_total(df: pd.DataFrame) -> pd.DataFrame:
    return pedidos_concluido(df)['receita'].sum()
    
def total_pedidos_concluido(df: pd.DataFrame) -> pd.DataFrame:
    validos = pedidos_concluido(df)
    return validos['pedido_id'].nunique()

def total_produtos_vendidos(df: pd.DataFrame) -> pd.DataFrame:
    return pedidos_concluido(df)['quantidade'].sum()

def cliente_unico(df: pd.DataFrame) -> pd.DataFrame:
    return pedidos_concluido(df)['cliente'].nunique()

def ticket_medio(df: pd.DataFrame) -> pd.DataFrame:
    vendas_total = receita_total(df)
    qtde_pedidos = total_pedidos_concluido(df)
    if qtde_pedidos == 0:
        return 0
    return vendas_total / qtde_pedidos

def perc_pedidos_cancelados(df: pd.DataFrame) -> pd.DataFrame:
    pedidos_concluido = total_pedidos_concluido(df)
    if pedidos_concluido == 0:
        return 0
    pedidos_cancelado = df[df['status'] == 'cancelado']['pedido_id'].nunique()
    print(f"{pedidos_cancelado} / {pedidos_concluido} * 100")
    return pedidos_cancelado/ pedidos_concluido * 100

def receita_mes(df: pd.DataFrame) -> pd.DataFrame:
    validos = pedidos_concluido(df)
    return (
        validos.groupby(['mes','ano'], as_index=False)['receita']
        .sum()
        .sort_values(['mes','ano'])
        .reset_index(drop=True)
    )

def top_produtos_vendidos(df: pd.DataFrame) -> pd.DataFrame:
    validos = pedidos_concluido(df)
    return validos.groupby('produto', as_index=False)['quantidade'].sum().sort_values(by='quantidade',ascending=False).head(n=5)

def top_cidades_comprados(df: pd.DataFrame) -> pd.DataFrame:
    validos = pedidos_concluido(df)
    return validos.groupby('cidade', as_index=False)['quantidade'].sum().sort_values(by='quantidade',ascending=False).head(n=5)

def canal_vendidos_por_pedidos(df: pd.DataFrame) -> pd.DataFrame:
    validos = pedidos_concluido(df)
    return validos.groupby('canal', as_index=False)['pedido_id'].nunique().sort_values('pedido_id', ascending=False)
