import pandas as pd
from utils.sql_utils import engine


def fetch_tables():
    try:
        with engine.connect() as conexao:       # Aqui faço teste de conexão
            print("Conexão feita com o banco de dados!")
            
            df_clientes = pd.read_sql("SELECT * FROM clientes", con=engine)
            df_itens_pedido = pd.read_sql("SELECT * FROM itens_pedido", con=engine)
            df_pagamentos = pd.read_sql("SELECT * FROM pagamentos", con=engine)
            df_pedido = pd.read_sql("SELECT * FROM pedidos", con=engine)
            df_produtos = pd.read_sql("SELECT * FROM produtos", con=engine)
            return df_clientes, df_itens_pedido, df_pagamentos, df_pedido, df_produtos

    except Exception as e:
        print(f"erro ao se conectar: {e}")

        return None

# Teste
if __name__ == "__main__":
    dfs = fetch_tables()
    if dfs:
        print("Dados extraídos com sucesso!")
        for df in dfs:
            print(df.head())  # Mostra as 5 primeiras linhas de cada tabela
    else:
        print("Falha na extração.")