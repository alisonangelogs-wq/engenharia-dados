# =====================================================
# PROJETO 04 - ANALISE DE DADOS
# Arquivo: conexao.py
# Objetivo: Conectar Python ao PostgreSQL
# =====================================================

import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


# Localizar a raiz do repositorio
RAIZ_PROJETO = Path(__file__).resolve().parents[3]

# Carregar as variaveis do arquivo .env
load_dotenv(RAIZ_PROJETO / ".env")


# Recuperar a senha sem exibi-la
senha = os.getenv("POSTGRES_PASSWORD")

if not senha:
    raise RuntimeError(
        "A variavel POSTGRES_PASSWORD nao foi encontrada no .env"
    )


# Configurar a conexao com PostgreSQL
url_banco = URL.create(
    drivername="postgresql+psycopg",
    username="engenharia",
    password=senha,
    host="localhost",
    port=5433,
    database="engenharia_dados",
)

engine = create_engine(
    url_banco,
    pool_pre_ping=True,
)


def testar_conexao():
    """Testa a conexao com o banco de dados."""

    with engine.connect() as conexao:
        resultado = conexao.execute(
            text("SELECT current_database(), current_user")
        )

        banco, usuario = resultado.fetchone()

        print("Conexao realizada com sucesso!")
        print(f"Banco de dados: {banco}")
        print(f"Usuario: {usuario}")


if __name__ == "__main__":
    testar_conexao()
