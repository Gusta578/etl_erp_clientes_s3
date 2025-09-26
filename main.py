from transform.Transform_clientes import transform_clientes
from join_tables import join_clientes_pedidos_produtos  # função que retorna o DF final do join
from load.s3_utils import upload_parquet_s3

def main():
    # Transformação da tabela clientes
    df_clientes = transform_clientes()
    upload_parquet_s3(df_clientes, "clientes", "trusted")

    # Join de clientes, pedidos e produtos
    df_final = join_clientes_pedidos_produtos()  # importante os parênteses para chamar a função
    upload_parquet_s3(df_final, "clientes_pedidos_produtos", "trusted")

if __name__ == "__main__":
    main()
