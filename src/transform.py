from __future__ import annotations

# re fornece expressoes regulares, usadas aqui para padronizar nomes de colunas.
import re

# pandas e a biblioteca usada para manipular tabelas em DataFrames.
import pandas as pd

# get_logger reaproveita a configuracao de logs do projeto neste modulo.
from src.utils import get_logger


logger = get_logger(__name__)


def _to_snake_case(column_name: str) -> str:
    # Padronizar nomes de colunas facilita muito:
    # - escrever codigo
    # - criar tabelas SQL
    # - evitar problemas com espacos, hifens e maiusculas
    normalized = column_name.strip().lower()
    normalized = re.sub(r"[^a-z0-9]+", "_", normalized)
    return normalized.strip("_")


def transform_data(dataframe: pd.DataFrame) -> pd.DataFrame:
    # Aqui comeca a etapa de transform.
    # A ideia e sair de um dado "bruto" para um dado mais consistente.
    logger.info("Transform: iniciando limpeza dos dados")

    # Trabalhamos sobre uma copia para evitar alterar o DataFrame original.
    transformed_df = dataframe.copy()

    # Alguns CSVs exportados por Excel ou outras ferramentas geram colunas
    # como "Unnamed: 0". Elas normalmente nao carregam informacao util.
    unnamed_columns = [
        column
        for column in transformed_df.columns
        if str(column).strip().lower().startswith("unnamed")
    ]
    if unnamed_columns:
        transformed_df = transformed_df.drop(columns=unnamed_columns)
        logger.info("Transform: %s colunas Unnamed removidas", len(unnamed_columns))

    # Convertendo tudo para snake_case, por exemplo:
    # "Order Date" -> "order_date"
    # "Sub-Category" -> "sub_category"
    transformed_df.columns = [_to_snake_case(column) for column in transformed_df.columns]

    # Fazemos um tratamento basico nas colunas de texto:
    # - remove espacos extras nas pontas
    # - troca string vazia por valor nulo
    string_columns = transformed_df.select_dtypes(include="object").columns
    for column in string_columns:
        transformed_df[column] = transformed_df[column].astype(str).str.strip()
        transformed_df[column] = transformed_df[column].replace({"": pd.NA, "nan": pd.NA})

    # As datas chegam como texto no CSV.
    # Aqui transformamos para datetime para facilitar analise e carga no banco.
    # dayfirst=True e importante porque o arquivo usa formato dd/mm/yyyy.
    transformed_df["order_date"] = pd.to_datetime(
        transformed_df["order_date"], dayfirst=True, errors="coerce"
    )
    transformed_df["ship_date"] = pd.to_datetime(
        transformed_df["ship_date"], dayfirst=True, errors="coerce"
    )

    # row_id deve ser numerico e sales deve ser decimal.
    # errors="coerce" transforma valores invalidos em nulo ao inves de quebrar o pipeline.
    transformed_df["row_id"] = pd.to_numeric(
        transformed_df["row_id"], errors="coerce"
    ).astype("Int64")
    transformed_df["sales"] = pd.to_numeric(
        transformed_df["sales"], errors="coerce"
    ).round(4)

    if "postal_code" in transformed_df.columns:
        # Mesmo parecendo numerico, postal_code foi mantido como texto.
        # Isso e uma escolha comum para codigos postais porque:
        # - eles nao sao usados em conta matematica
        # - podem ter zeros a esquerda em alguns paises
        # - podem ter valor ausente
        postal_code = pd.to_numeric(transformed_df["postal_code"], errors="coerce")
        transformed_df["postal_code"] = postal_code.astype("Int64").astype("string")

    # Removemos linhas totalmente repetidas, caso existam.
    initial_rows = len(transformed_df)
    transformed_df = transformed_df.drop_duplicates()
    removed_duplicates = initial_rows - len(transformed_df)
    if removed_duplicates:
        logger.info("Transform: %s linhas duplicadas removidas", removed_duplicates)

    # Aqui removemos registros que perderam campos essenciais para a tabela final.
    # Neste projeto, row_id, datas e sales sao obrigatorios.
    transformed_df = transformed_df.dropna(subset=["row_id", "order_date", "ship_date", "sales"])

    # O pandas usa varios formatos para representar nulos.
    # Converter tudo para None ajuda na etapa de insercao no banco.
    transformed_df = transformed_df.where(pd.notnull(transformed_df), None)

    logger.info(
        "Transform: %s linhas restaram apos a limpeza",
        len(transformed_df),
    )
    return transformed_df
