from sqlalchemy import URL, create_engine, text
from sqlalchemy import Engine
from dotenv import load_dotenv
import pandas as pd
from pathlib import Path
import os
import psycopg

load_dotenv()
HOST= os.getenv("PG_HOST")
PORT= os.getenv("PG_PORT")
DBNAME= os.getenv("DB_NAME")
PG_USER= os.getenv("PG_USER")

def ler_arquivo(caminho: Path, tipo_arquivo: str, script: str ="" ) -> str:
    """
    Objetivo:
        - essa funcao tem como objetivo ler os arquivos de um diretorio e percorrer
          por cada arquivo e unificar/concatenar o texto de todos os arquivos

    args:
        - caminho: diretorio dos arquivos
        - tipo_arquivo: o tipo do arquivo se vai ser txt, sql,py, html, css e etc

    retorno:
        - ira retornar o texto de todos os arquivos
    """

    for arquivos in sorted(caminho.glob(f"*{tipo_arquivo}")):
        with open(arquivos, mode="r", encoding="utf-8") as texto:
            conteudo = texto.read()
            script += conteudo
    return script


def ler_arquivo_v2(caminho: Path ) -> str:
    """
    Objetivo:
        - essa funcao tem como objetivo ler os arquivos de um diretorio e percorrer
          por cada arquivo e unificar/concatenar o texto de todos os arquivos

    args:
        - caminho: diretorio dos arquivos
        - tipo_arquivo: o tipo do arquivo se vai ser txt, sql,py, html, css e etc

    retorno:
        - ira retornar o texto de todos os arquivos
    """

    with open(caminho, mode="r", encoding="utf-8") as texto:
            conteudo = texto.read()
    return conteudo

def criar_engine() -> Engine:
    """
    objetivo:
        - se conectar ao postgres
    """
    USER_PASSWORD= os.getenv("PG_PASSWORD")
    if not USER_PASSWORD:
        raise RuntimeError("Defina na variavel de ambiente 'PG_PASSWORD' uma senha")
    url = URL.create(
        drivername="postgresql+psycopg",
        username=PG_USER,
        password=USER_PASSWORD,
        host=HOST,
        port=int(PORT),
        database=DBNAME
    )
    return create_engine(url=url)

def criar_tabelas(engine: Engine, comando):
    """
    objetivo:
        cria as tabelas de acordo o comando SQL
    args:
        -engine: Engine utilizada para se conectar ao banco de dados
        -comando: comando sql para realizar a criacoes da tabelas
    return:
        none
    """
    with engine.begin() as conn:
        conn.execute(text(comando))

def inserir_dados(engine: Engine, tabela: str, colunas: pd.DataFrame):
    """
    objetivo:
        -insere os dados na tabela de acordo com o nome da tabela, e as colunas do DataFrame

    args:
        -engine: engine para conectar ao postgres
        -tabela: tabela destino que ira ser utilizada como armazenamento do DataFrame
        -colunas: coluna do DF que foram extraidas no arquivo extract.copy()

    return:
        -None
    """
    with engine.begin() as conn:
        colunas.to_sql(name=tabela, con=conn, schema="raw", if_exists="append",index=False)

