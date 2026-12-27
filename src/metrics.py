import pandas as pd

def completed_order(df: pd.DataFrame) -> pd.DataFrame:
    return df[df['status'] == 'concluído'].copy()

def total_revenue(df: pd.DataFrame) -> pd.DataFrame:
    return completed_order(df)['receita'].sum()
    
def total_completed_orders(df: pd.DataFrame) -> pd.DataFrame:
    valid = completed_order(df)
    return valid['pedido_id'].nunique()

def total_products_sold(df: pd.DataFrame) -> pd.DataFrame:
    return completed_order(df)['quantidade'].sum()

def unique_customers(df: pd.DataFrame) -> pd.DataFrame:
    return completed_order(df)['cliente'].nunique()

def average_order_value(df: pd.DataFrame) -> pd.DataFrame:
    total_sales = total_revenue(df)
    quantity_orders = total_completed_orders(df)
    if quantity_orders == 0:
        return 0
    return total_sales / quantity_orders

def canceled_orders_perc(df: pd.DataFrame) -> pd.DataFrame:
    completed_orders = total_completed_orders(df)
    if completed_orders == 0:
        return 0
    cancelled_orders = df[df['status'] == 'cancelado']['pedido_id'].nunique()
    print(f"{cancelled_orders} / {completed_orders} * 100")
    return cancelled_orders/ completed_orders * 100

def month_revenue(df: pd.DataFrame) -> pd.DataFrame:
    valid = completed_order(df)
    return (
        valid.groupby(['mes','ano'], as_index=False)['receita']
        .sum()
        .sort_values(['mes','ano'])
        .reset_index(drop=True)
    )

def top_producs_sales(df: pd.DataFrame) -> pd.DataFrame:
    valid = completed_order(df)
    return valid.groupby('produto', as_index=False)['quantidade'].sum().sort_values(by='quantidade',ascending=False).head(n=5)

def top_cities_sales(df: pd.DataFrame) -> pd.DataFrame:
    valid = completed_order(df)
    return valid.groupby('cidade', as_index=False)['quantidade'].sum().sort_values(by='quantidade',ascending=False).head(n=5)

def orders_sales_chanel(df: pd.DataFrame) -> pd.DataFrame:
    validos = completed_order(df)
    return validos.groupby('canal', as_index=False)['pedido_id'].nunique().sort_values('pedido_id', ascending=False)
