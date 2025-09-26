import pandas as pd
from extract.Extract_Data import fetch_tables

def tratar_nome(df):
    df['nome'] = df['nome'].str.title().fillna("unknown")
    return df

def tratar_email(df):
    df['email'] = df['email'].str.lower().fillna("unknown")
    return df

def transform_clientes():
    df_clientes, *_ = fetch_tables()

    df_clientes['duplicado'] = df_clientes.duplicated(subset=['cliente_id', 'email'], keep=False)
    df_clientes["cliente_id"] = pd.to_numeric(df_clientes['cliente_id'])

    df_clientes = tratar_nome(df_clientes)
    df_clientes = tratar_email(df_clientes)

    df_clientes['data_cadastro'] = pd.to_datetime(df_clientes['data_cadastro'])

    return df_clientes

