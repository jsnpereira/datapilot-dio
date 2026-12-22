import pandas as pd

ORIGEM = 'data/base/sales.csv'
DESTINO = 'data/processed/sales_processed.csv'

def preprocess():

    # Carregar os dados
    df = pd.read_csv(ORIGEM)

    # Investigar os dados
    print(df.head())
    print(df.shape)
    print(df.dtypes)

    # Tratamento os dados
    # converter string para data
    df['data'] = pd.to_datetime(df['data'], errors='coerce')

    # Inserir nova coluna do mês
    df['mes'] = df['data'].dt.month

    # Inserir nova coluna do ano
    df['ano'] = df['data'].dt.year

    # Converter as letras maiuscula para minuscula
    df['status'] = df['status'].str.strip().str.lower()

    # Remover as linhas duplicatas
    df = df.drop_duplicates()

    # Adicionar a coluna receita para calcular quantidade por preço unitário
    df['receita'] = df['quantidade'] * df['preco_unitario']

    #Gravar os dados tratados para um novo arquivo.

    df.to_csv(DESTINO, sep=';', decimal=',', index=False)
    print(f"Arquivo salvo em {DESTINO}")

if __name__ == "__main__":
    preprocess()


