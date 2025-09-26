# join_tables.py
import pandas as pd
from extract.Extract_Data import fetch_tables

def join_clientes_pedidos_produtos():

    # Extrai todas as tabelas necessárias
    df_clientes, df_itens_pedido, _, df_pedido, df_produtos = fetch_tables()

    # Renomeando colunas para evitar confusão
    df_clientes = df_clientes.rename(columns={"nome": "nome_cliente"})
    df_produtos = df_produtos.rename(columns={"nome": "nome_produto"})

    # Merge clientes + pedidos
    clientes_pedidos = pd.merge(
        df_clientes[["cliente_id", "nome_cliente", "email"]],
        df_pedido[["cliente_id", "pedido_id", "data_pedido"]],
        on="cliente_id",
        how="inner"
    )

    # Merge itens_pedido + produtos
    itens_produtos = pd.merge(
        df_itens_pedido[["pedido_id", "produto_id", "quantidade"]],
        df_produtos[["produto_id", "nome_produto", "preco"]],
        on="produto_id",
        how="inner"
    )

    #clientes_pedidos + itens_produtos
    df_final = pd.merge(
        clientes_pedidos,
        itens_produtos,
        on="pedido_id",
        how="left"
    )

    # Criação de coluna valor total do item
    df_final["valor_total_item"] = df_final["quantidade"] * df_final["preco"]

    return df_final

if __name__ == "__main__":
    df = join_clientes_pedidos_produtos()
    print(df.head())
