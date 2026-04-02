# Simple Pipeline

Projeto inicial de Data Engineering para portfólio, com foco em entender claramente o fluxo `Extract -> Transform -> Load` usando Python, pandas e PostgreSQL.

## Dataset analisado

Arquivo usado: `train.csv`

- Linhas: 9800
- Colunas: 18
- Colunas encontradas:
  - `Row ID`
  - `Order ID`
  - `Order Date`
  - `Ship Date`
  - `Ship Mode`
  - `Customer ID`
  - `Customer Name`
  - `Segment`
  - `Country`
  - `City`
  - `State`
  - `Postal Code`
  - `Region`
  - `Product ID`
  - `Category`
  - `Sub-Category`
  - `Product Name`
  - `Sales`

## Problemas de qualidade encontrados

- `Postal Code` tem 11 valores nulos.
- Datas chegam como texto no formato `dd/mm/yyyy`.
- Os nomes das colunas nao seguem padrao tecnico para banco e codigo.
- `Postal Code` deve ficar como texto, nao inteiro, para evitar problemas com CEP/ZIP e nulos.
- Nao foram encontradas duplicatas exatas no arquivo original.
- Nao encontrei colunas `Unnamed` neste dataset, mas a limpeza trata esse caso se aparecer em outra exportacao.
- A carga foi modelada como `full load`: a tabela e limpa antes de inserir novamente, para facilitar reexecucao local sem erro.

## Tabela SQL escolhida

Foi criada uma tabela unica chamada `sales_orders`.

Motivo: para uma primeira versao didatica, faz mais sentido manter uma tabela plana com os dados de pedido, cliente, produto e venda no mesmo lugar. Isso facilita entender o ETL antes de partir para modelagem dimensional.

## Estrutura do projeto

```text
simple-pipeline/
├── data/
│   └── raw/
│       └── dataset.csv
├── config/
│   └── db_config.py
├── logs/
├── sql/
│   └── schema.sql
├── src/
│   ├── extract.py
│   ├── load.py
│   ├── pipeline.py
│   ├── transform.py
│   └── utils.py
├── .env.example
├── main.py
├── README.md
└── requirements.txt
```

## O que cada arquivo faz

- `main.py`: ponto de entrada do projeto.
- `src/pipeline.py`: orquestra o fluxo ETL completo.
- `src/extract.py`: le o CSV local e mostra quantas linhas/colunas foram carregadas.
- `src/transform.py`: limpa, padroniza e ajusta os dados.
- `src/load.py`: cria conexao, garante a tabela e insere os dados no PostgreSQL.
- `src/utils.py`: utilitarios simples, como logger e caminho raiz do projeto.
- `config/db_config.py`: centraliza as configuracoes de conexao com o banco.
- `sql/schema.sql`: DDL da tabela `sales_orders`.
- `requirements.txt`: dependencias do projeto.
- `.env.example`: exemplo de variaveis de ambiente para conectar no PostgreSQL.

## Escolha tecnica

Usei `SQLAlchemy + psycopg2-binary`.

- `SQLAlchemy` simplifica a criacao da engine e conversa muito bem com `pandas.to_sql`.
- `psycopg2-binary` e o driver PostgreSQL usado por baixo.
- Para iniciante, essa combinacao deixa a carga mais simples do que montar insert linha por linha.
- A insercao usa `to_sql(..., method="multi")`, que envia lotes maiores e evita `insert` linha por linha.

## Como rodar

### 1. Entrar na pasta do projeto

```bash
cd simple-pipeline
```

### 2. Criar e ativar um ambiente virtual

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Criar o banco no PostgreSQL

Exemplo no `psql`:

```sql
CREATE DATABASE simple_pipeline;
```

### 5. Configurar variaveis de ambiente

Crie um arquivo `.env` na raiz do projeto com base no `.env.example`:

```env
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=simple_pipeline
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_SCHEMA=public
POSTGRES_TABLE=sales_orders
```

### 6. Executar o pipeline

```bash
python main.py
```

## Fluxo esperado no terminal

Exemplo de logs:

```text
2026-04-02 12:00:00,000 | INFO | Pipeline: iniciando fluxo ETL
2026-04-02 12:00:00,100 | INFO | Extract: 9800 linhas e 18 colunas lidas
2026-04-02 12:00:00,300 | INFO | Transform: 9800 linhas restaram apos a limpeza
2026-04-02 12:00:01,000 | INFO | Load: 9800 linhas inseridas
2026-04-02 12:00:01,100 | INFO | Pipeline: finalizado com sucesso
```

## Como testar se os dados entraram

No `psql`:

```sql
SELECT COUNT(*) FROM public.sales_orders;
```

Para ver algumas linhas:

```sql
SELECT row_id, order_id, order_date, customer_name, sales
FROM public.sales_orders
LIMIT 10;
```

## Ordem correta de execucao

1. Criar e ativar o ambiente virtual
2. Instalar dependencias
3. Criar o banco PostgreSQL
4. Configurar o arquivo `.env`
5. Rodar `python main.py`
6. Validar no banco com `SELECT COUNT(*)`

## Melhorias futuras

- Adicionar testes automatizados.
- Salvar logs em arquivo dentro da pasta `logs/`.
- Separar camada staging e camada final.
- Adicionar carga incremental.
- Criar uma modelagem dimensional depois da versao inicial.
