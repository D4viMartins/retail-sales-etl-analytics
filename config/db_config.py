from __future__ import annotations

import os
from urllib.parse import quote_plus

from dotenv import load_dotenv


# Carrega automaticamente as variaveis do arquivo .env, se ele existir.
load_dotenv()


class DBConfig:
    # Esta classe concentra as configuracoes do banco em um unico lugar.
    # Assim, o restante do codigo nao precisa conhecer detalhes da conexao.
    host = os.getenv("POSTGRES_HOST", "localhost")
    port = os.getenv("POSTGRES_PORT", "5432")
    database = os.getenv("POSTGRES_DB", "simple_pipeline")
    user = os.getenv("POSTGRES_USER", "postgres")
    password = os.getenv("POSTGRES_PASSWORD", "postgres")
    schema = os.getenv("POSTGRES_SCHEMA", "public")
    table_name = os.getenv("POSTGRES_TABLE", "sales_orders")

    @classmethod
    def connection_url(cls) -> str:
        # quote_plus protege a senha caso ela tenha caracteres especiais.
        password = quote_plus(cls.password)
        return (
            f"postgresql+psycopg2://{cls.user}:{password}"
            f"@{cls.host}:{cls.port}/{cls.database}"
        )
