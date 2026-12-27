import pandas as pd
import plotly.express as px
import streamlit as st

from src.metrics import(
    total_revenue,total_completed_orders, average_order_value, orders_sales_chanel,
    top_producs_sales, top_cities_sales, month_revenue
)

def numbers_metric_painel(df: pd.DataFrame) -> pd.DataFrame:
    col1, col2, col3 = st.columns(3)
    col1.metric("Receita Total", f"R$ {total_revenue(df):.2f}")
    col2.metric("Pedidos",total_completed_orders(df) )
    col3.metric("Ticket Médio", f"R$ {average_order_value(df):.2f}")


def orders_channel(column, df: pd.DataFrame) -> pd.DataFrame:
    channel = px.bar(orders_sales_chanel(df),x='canal', y='pedido_id',
                    title="Pedidos por canal")
    column.plotly_chart(channel, width='stretch')

def top_products(column, df: pd.DataFrame) -> pd.DataFrame:
    products = px.bar(top_producs_sales(df),x='produto', y='quantidade',
                    title="Os 5 top produdos mais vendidos")
    column.plotly_chart(products, width='stretch')

def top_cities(column, df: pd.DataFrame) -> pd.DataFrame:
    cities = px.bar(top_cities_sales(df),x='cidade', y='quantidade',
                    title="Os 5 top cidades mais comprado")
    column.plotly_chart(cities, width='stretch')

def three_graphics(df: pd.DataFrame) -> pd.DataFrame: 
    col1, col2, col3 = st.columns(3)
    top_products(col1,df)
    top_cities(col2,df)
    orders_channel(col3,df)

def montlhy_sales_graphics(df: pd.DataFrame) -> pd.DataFrame:
        data = month_revenue(df)
        fig = px.line(data, x='mes', y ='receita', markers=True, title='Receita por mês' )
        st.plotly_chart(fig, use_container_width=True)

def page_header(title, caption):
    st.title(title)
    st.caption(caption)