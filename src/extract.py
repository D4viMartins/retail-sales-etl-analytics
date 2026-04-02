from __future__ import annotations

# Path facilita receber e validar o caminho do arquivo CSV.
from pathlib import Path

# pandas le o CSV e devolve os dados em formato de DataFrame.
import pandas as pd

# get_logger reaproveita a configuracao de logs do projeto neste modulo.
from src.utils import get_logger


# Reaproveitamos o logger em todos os módulos para manter uma saída
# padronizada no terminal durante a execução do pipeline.
logger = get_logger(__name__)


def extract_csv(file_path: Path) -> pd.DataFrame:
    # A etapa de extract tem uma responsabilidade bem simples:
    # ler o arquivo bruto exatamente como ele chega da origem.
    logger.info("Extract: lendo arquivo CSV em %s", file_path)

    # Validamos se o arquivo realmente existe antes de tentar abrir.
    # Isso gera um erro mais claro para quem estiver executando o projeto.
    if not file_path.exists():
        raise FileNotFoundError(f"Arquivo nao encontrado: {file_path}")

    try:
        # O pandas converte o CSV em DataFrame, que sera usado nas
        # etapas seguintes de limpeza e carga.
        dataframe = pd.read_csv(file_path)
    except Exception as exc:
        raise RuntimeError(f"Erro ao ler o CSV: {exc}") from exc

    # Exibimos o tamanho do dataset para dar visibilidade imediata
    # sobre o que entrou no pipeline.
    logger.info(
        "Extract: %s linhas e %s colunas lidas",
        len(dataframe),
        len(dataframe.columns),
    )
    return dataframe
