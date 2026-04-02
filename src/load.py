from __future__ import annotations

# Path facilita receber e manipular o caminho do arquivo SQL de schema.
from pathlib import Path

# pandas fornece o DataFrame que sera carregado no banco.
import pandas as pd
# create_engine cria a conexao com o banco e text encapsula comandos SQL.
from sqlalchemy import create_engine, text
# Engine representa o tipo da conexao principal do SQLAlchemy.
from sqlalchemy.engine import Engine

# DBConfig centraliza as configuracoes de conexao e nomes do banco.
from config.db_config import DBConfig
# get_logger reaproveita a configuracao de logs do projeto neste modulo.
from src.utils import get_logger


logger = get_logger(__name__)


def create_db_engine() -> Engine:
    # A engine do SQLAlchemy centraliza a conexao com o banco.
    # Ela sera reutilizada tanto para executar o DDL quanto para inserir os dados.
    logger.info("Load: criando conexao com PostgreSQL")
    return create_engine(DBConfig.connection_url())


def create_table_if_not_exists(engine: Engine, schema_file: Path) -> None:
    # Antes de inserir dados, garantimos que o schema e a tabela existem.
    # Isso evita depender de criacao manual fora do projeto.
    logger.info("Load: garantindo existencia da tabela")

    with open(schema_file, "r", encoding="utf-8") as file:
        # O SQL possui um placeholder simples para o schema.
        # Assim o mesmo arquivo schema.sql funciona mesmo se o schema mudar via .env.
        ddl = file.read().replace("{{schema_name}}", DBConfig.schema)

    with engine.begin() as connection:
        connection.execute(text(ddl))


def truncate_table(engine: Engine) -> None:
    # Este projeto usa full load:
    # apaga o conteudo atual da tabela e carrega tudo de novo.
    # Para um primeiro projeto, isso deixa a logica bem clara.
    full_table_name = f"{DBConfig.schema}.{DBConfig.table_name}"
    logger.info("Load: limpando tabela %s antes da carga completa", full_table_name)

    with engine.begin() as connection:
        connection.execute(text(f"TRUNCATE TABLE {full_table_name}"))


def load_data(dataframe: pd.DataFrame, engine: Engine) -> int:
    # Nesta funcao acontece a carga propriamente dita no PostgreSQL.
    logger.info("Load: carregando dados na tabela %s", DBConfig.table_name)

    truncate_table(engine)

    # to_sql com method="multi" envia lotes maiores de insert.
    # Isso e mais eficiente e mais simples do que inserir uma linha por vez.
    dataframe.to_sql(
        name=DBConfig.table_name,
        con=engine,
        schema=DBConfig.schema,
        if_exists="append",
        index=False,
        method="multi",
        chunksize=1000,
    )

    inserted_rows = len(dataframe)
    logger.info("Load: %s linhas inseridas", inserted_rows)
    return inserted_rows
