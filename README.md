# ETL ERP Clientes para S3

## Descrição
Projeto de ETL em Python que extrai dados de um ERP simulado (MySQL), realiza transformações nos dados de clientes, pedidos e produtos, faz joins entre tabelas e envia os arquivos processados para um Data Lake no Amazon S3.  

O objetivo é demonstrar boas práticas de engenharia de dados: extração, transformação, carga (ETL), padronização de dados e versionamento.

## Tecnologias utilizadas
- Python 3.13
- Pandas
- SQLAlchemy
- PyMySQL
- Boto3 (AWS S3)
- Dotenv
- MySQL

## Estrutura do projeto

pycache/
.env
extract_data.py
join_tables.py
main.py
s3_utils.py
sql_utils.py
transform_clientes.py
