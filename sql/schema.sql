CREATE SCHEMA IF NOT EXISTS {{schema_name}};

-- Tabela final usada neste projeto.
-- Como esta e uma primeira versao didatica, mantivemos o modelo plano
-- para deixar o ETL mais facil de entender.
CREATE TABLE IF NOT EXISTS {{schema_name}}.sales_orders (
    -- row_id vem do proprio dataset e funciona bem como chave primaria.
    row_id BIGINT PRIMARY KEY,
    order_id VARCHAR(30) NOT NULL,
    order_date DATE NOT NULL,
    ship_date DATE NOT NULL,
    ship_mode VARCHAR(30) NOT NULL,
    customer_id VARCHAR(30) NOT NULL,
    customer_name VARCHAR(150) NOT NULL,
    segment VARCHAR(30) NOT NULL,
    country VARCHAR(80) NOT NULL,
    city VARCHAR(80) NOT NULL,
    state VARCHAR(80) NOT NULL,
    postal_code VARCHAR(20),
    region VARCHAR(30) NOT NULL,
    product_id VARCHAR(30) NOT NULL,
    category VARCHAR(50) NOT NULL,
    sub_category VARCHAR(50) NOT NULL,
    product_name TEXT NOT NULL,
    sales NUMERIC(12, 4) NOT NULL
);
