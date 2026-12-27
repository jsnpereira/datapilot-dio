import pandas as pd
from pathlib import Path

FILE_ID = "1-VS3fnk6oCIVlSZlvopWjstzsp9YgsxK"
DESTINATION = 'data/processed/sales_processed.csv'

def preprocess():
    URL = f"https://drive.google.com/uc?export=download&id={FILE_ID}"

    # Load the data from CSV file
    df = pd.read_csv(URL, compression="zip")

    # Investigation the data
    print(df.head())
    print(df.shape)
    print(df.dtypes)

    # Data processing
    # Convert String to Date
    df['data'] = pd.to_datetime(df['data'], errors='coerce')

    # Insert the new month column
    df['mes'] = df['data'].dt.month

    # Insert the new year column
    df['ano'] = df['data'].dt.year

    # Convert the uppercase letters to lowcase
    df['status'] = df['status'].str.strip().str.lower()

    # Remover the duplicate lines
    df = df.drop_duplicates()

    # Add the Revenue column to multiplying quantity by unit price
    df['receita'] = df['quantidade'] * df['preco_unitario']

    # check if the folder exists; otherwise, create a new folder
    PATH_DESTINATION = Path(DESTINATION)
    PATH_DESTINATION.parent.mkdir(parents=True, exist_ok=True)

    #Save the data processed to a new file.
    df.to_csv(PATH_DESTINATION, sep=';', decimal=',', index=False)
    print(f"Arquivo salvo em {DESTINATION}")

if __name__ == "__main__":
    preprocess()


