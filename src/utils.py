from __future__ import annotations

# logging e a biblioteca padrao para registrar mensagens de execucao.
import logging
# sys permite apontar a saida dos logs para o terminal.
import sys
# Path facilita trabalhar com caminhos de arquivos e pastas de forma segura.
from pathlib import Path


def get_project_root() -> Path:
    # Resolve a pasta raiz do projeto com base na localizacao deste arquivo.
    # Isso ajuda a encontrar data/raw, sql/ e outros caminhos internos.
    return Path(__file__).resolve().parents[1]


def get_logger(name: str = "simple_pipeline") -> logging.Logger:
    # Criamos um logger simples para acompanhar a execucao no terminal.
    logger = logging.getLogger(name)

    # Evita adicionar handlers duplicados se a funcao for chamada mais de uma vez.
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    # O StreamHandler envia os logs para a saida padrao do terminal.
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(
        logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
    )

    logger.addHandler(handler)
    logger.propagate = False
    return logger
