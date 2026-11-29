import re
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd

from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator

from src.extract import extrair_dados as extrair_dados_dw
from src.transform import transformar_dados as transformar_dados_dw

from src.load_dimensions import (
    carregar_dim_clientes,
    carregar_dim_produtos,
    carregar_dim_tempo,
)

from src.load_fact import carregar_fato_vendas


# Diretório compartilhado entre os containers do Airflow
DIRETORIO_DADOS = Path("/opt/airflow/data")


# Cria um diretório exclusivo para cada execução da DAG
def obter_diretorio_execucao(contexto):
    run_id = contexto["dag_run"].run_id

    identificador = re.sub(
        r"[^A-Za-z0-9_.-]",
        "_",
        run_id,
    )

    diretorio = DIRETORIO_DADOS / identificador
    diretorio.mkdir(parents=True, exist_ok=True)

    return diretorio


# ETAPA 1 - EXTRAÇÃO
def extrair_dados(**contexto):

    print("ETAPA 1 - EXTRAÇÃO")

    dados = extrair_dados_dw()

    diretorio = obter_diretorio_execucao(contexto)

    dados["clientes"].to_csv(
        diretorio / "clientes.csv",
        index=False,
    )

    dados["produtos"].to_csv(
        diretorio / "produtos.csv",
        index=False,
    )

    dados["vendas"].to_csv(
        diretorio / "vendas.csv",
        index=False,
    )

    print("Arquivos extraídos e armazenados com sucesso.")


# ETAPA 2 - TRANSFORMAÇÃO
def transformar_dados(**contexto):

    print("ETAPA 2 - TRANSFORMAÇÃO")

    diretorio = obter_diretorio_execucao(contexto)

    clientes = pd.read_csv(diretorio / "clientes.csv")
    produtos = pd.read_csv(diretorio / "produtos.csv")
    vendas = pd.read_csv(diretorio / "vendas.csv")

    clientes, produtos, vendas = transformar_dados_dw(
        clientes,
        produtos,
        vendas,
    )

    clientes.to_csv(
        diretorio / "clientes_tratados.csv",
        index=False,
    )

    produtos.to_csv(
        diretorio / "produtos_tratados.csv",
        index=False,
    )

    vendas.to_csv(
        diretorio / "vendas_tratadas.csv",
        index=False,
    )

    print("Transformação concluída.")
    print(f"Clientes tratados: {len(clientes)}")
    print(f"Produtos tratados: {len(produtos)}")
    print(f"Vendas tratadas: {len(vendas)}")


# ETAPA 3 - CARGA
def carregar_dados(**contexto):

    print("ETAPA 3 - CARGA")

    diretorio = obter_diretorio_execucao(contexto)

    clientes = pd.read_csv(
        diretorio / "clientes_tratados.csv",
        parse_dates=["data_cadastro"],
    )

    produtos = pd.read_csv(
        diretorio / "produtos_tratados.csv",
    )

    vendas = pd.read_csv(
        diretorio / "vendas_tratadas.csv",
        parse_dates=["data_venda"],
    )

    print("Carregando dimensão de clientes...")
    carregar_dim_clientes(clientes)

    print("Carregando dimensão de produtos...")
    carregar_dim_produtos(produtos)

    print("Carregando dimensão de tempo...")
    carregar_dim_tempo(clientes, vendas)

    print("Carregando tabela fato...")
    carregar_fato_vendas(vendas)

    print("Carga do Data Warehouse concluída.")


# DEFINIÇÃO DA DAG
with DAG(
    dag_id="pipeline_vendas_etl",
    description="Pipeline ETL de vendas integrada ao Data Warehouse",
    start_date=datetime(2026, 11, 29),
    schedule=None,
    catchup=False,
    default_args={
        "owner": "alison",
        "retries": 2,
        "retry_delay": timedelta(minutes=2),
    },
    tags=["engenharia-de-dados", "etl", "vendas", "data-warehouse"],
) as dag:

    tarefa_extrair = PythonOperator(
        task_id="extrair_dados",
        python_callable=extrair_dados,
    )

    tarefa_transformar = PythonOperator(
        task_id="transformar_dados",
        python_callable=transformar_dados,
    )

    tarefa_carregar = PythonOperator(
        task_id="carregar_dados",
        python_callable=carregar_dados,
    )

    tarefa_extrair >> tarefa_transformar >> tarefa_carregar
