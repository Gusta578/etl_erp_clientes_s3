import boto3
import os
import io
from dotenv import load_dotenv
from datetime import datetime


load_dotenv()
BUCKET = os.getenv("BUCKETNAME")

def upload_parquet_s3(df, arquivo, camada):
    agora = datetime.now()
    timestamp = agora.strftime("%Y%m%d_%H%M%S")
    nome_arquivo = f"{arquivo}_{timestamp}.parquet"
    chave = f"{camada}/{nome_arquivo}"

    buffer = io.BytesIO()
    df.to_parquet(buffer, index=False, engine="pyarrow", compression="snappy")
    buffer.seek(0)

    try:
        s3 = boto3.client("s3")
        s3.upload_fileobj(buffer, BUCKET, chave)
        print(f"Upload feito: s3://{BUCKET}/{chave}")
    except Exception as e:
        print(f"Erro no upload: {e}")

