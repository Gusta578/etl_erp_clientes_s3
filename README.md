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

bash
Copy code

## Como rodar

1. Clone o repositório:
```bash
git clone https://github.com/seuusuario/etl_erp_clientes_s3.git
cd etl_erp_clientes_s3
Crie e ative um ambiente virtual (opcional, mas recomendado):

bash
Copy code
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
Instale as dependências:

bash
Copy code
pip install -r requirements.txt
Configure o arquivo .env com suas credenciais do MySQL e S3:

ini
Copy code
DB_USER=root
DB_PASSWORD=senha
DB_HOST=localhost
DB_PORT=3306
DB_NAME=erp_simulado
BUCKETNAME=nome-do-seu-bucket
Execute o ETL:

bash
Copy code
python main.py
Os arquivos transformados serão enviados para o S3 na pasta trusted/clientes ou trusted/joins (ou outras camadas que você definir).

Funcionalidades
Extração de tabelas do MySQL (clientes, pedidos, itens_pedido, produtos, pagamentos)

Transformações:

Padronização de nomes, emails, cidades e estados

Conversão de tipos (numerico, datetime)

Marcação de duplicados

Joins entre clientes, pedidos e produtos

Geração de arquivo Parquet

Upload automático para S3 com timestamp