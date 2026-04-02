from __future__ import annotations

# Path ajuda a montar caminhos internos do projeto de forma segura.
from pathlib import Path

# extract_csv le o arquivo bruto de entrada.
from src.extract import extract_csv
# Funcoes de load criam a conexao, garantem a tabela e inserem os dados.
from src.load import create_db_engine, create_table_if_not_exists, load_data
# transform_data aplica a limpeza e padronizacao dos dados.
from src.transform import transform_data
# Utilitarios compartilhados para logs e descoberta da raiz do projeto.
from src.utils import get_logger, get_project_root


logger = get_logger(__name__)


def run_pipeline() -> None:
    # Definimos os caminhos principais a partir da raiz do projeto.
    # Isso evita problemas com caminho relativo ao executar de lugares diferentes.
    project_root = get_project_root()
    data_file = project_root / "data" / "raw" / "dataset.csv"
    schema_file = project_root / "sql" / "schema.sql"

    # Este e o "roteiro" do ETL:
    # 1. extract
    # 2. transform
    # 3. load
    logger.info("Pipeline: iniciando fluxo ETL")

    raw_df = extract_csv(data_file)
    cleaned_df = transform_data(raw_df)

    # Depois da transformacao, abrimos a conexao e executamos a carga.
    engine = create_db_engine()
    create_table_if_not_exists(engine, schema_file)
    load_data(cleaned_df, engine)

    logger.info("Pipeline: finalizado com sucesso")
