# Retail Sales ETL Analytics

End-to-end portfolio project that combines Data Engineering and Analytics using Python, PostgreSQL, and Power BI.

The project ingests a raw retail sales CSV, applies data cleaning and standardization, loads the curated dataset into PostgreSQL, and exposes an analytical layer through a Power BI dashboard.

## Overview

- **Source**: local CSV file
- **ETL**: Python + pandas
- **Storage**: PostgreSQL
- **Analytics**: Power BI
- **Output**: curated table `public.sales_orders` and an analytical dashboard

## Dashboard Preview

![Retail Sales Dashboard](docs/image.png)

## Architecture

```text
Raw CSV
   -> Extract with pandas
   -> Transform and standardize data
   -> Load into PostgreSQL
   -> Query and analyze in Power BI
```

## Dataset

The source dataset contains **9,800 rows** and **18 columns** related to retail orders, customers, products, geography, and sales values.

Main fields:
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

## Data Quality Handling

The ETL pipeline applies a lightweight but practical cleaning layer:

- removes `Unnamed` columns when present
- standardizes column names to `snake_case`
- trims text fields
- converts dates to proper date types
- converts numeric fields such as `row_id` and `sales`
- keeps `postal_code` as text to preserve analytical flexibility
- removes exact duplicates
- drops rows with nulls in critical fields required by the final table

## Final Analytical Table

The curated data is loaded into PostgreSQL as:

```sql
public.sales_orders
```

This table is intentionally modeled as a single flat analytical table for the first version of the project. That keeps the ETL flow easy to understand while still supporting business analysis and dashboarding.

## Project Structure

```text
Retail-Sales_ETL/
|-- config/
|   `-- db_config.py
|-- data/
|   `-- raw/
|       `-- dataset.csv
|-- docs/
|   `-- image.png
|-- logs/
|-- sql/
|   `-- schema.sql
|-- src/
|   |-- extract.py
|   |-- load.py
|   |-- pipeline.py
|   |-- transform.py
|   `-- utils.py
|-- .env.example
|-- main.py
|-- README.md
`-- requirements.txt
```

## ETL Flow

### Extract

- reads the CSV from `data/raw/dataset.csv`
- validates file existence
- logs the number of rows and columns read

### Transform

- removes technical noise such as `Unnamed` columns
- standardizes naming conventions
- cleans text values
- converts dates and numeric fields
- removes duplicates
- keeps only valid records for the final load

### Load

- connects to PostgreSQL with `SQLAlchemy + psycopg2-binary`
- creates the target schema and table if needed
- truncates the table before loading for a simple full-load workflow
- inserts data in batches using `pandas.to_sql(..., method="multi")`

## Why SQLAlchemy + psycopg2-binary

- `SQLAlchemy` simplifies connection handling and integrates well with pandas
- `psycopg2-binary` provides the PostgreSQL driver
- the combination is simple, readable, and practical for a local ETL project

## Key Business Questions Answered

The analytical layer supports questions such as:

- Which product categories generate the highest revenue?
- Which region has the strongest sales performance?
- How do sales evolve over time?
- Which products drive the most revenue?
- Which customer segment generates the most value?

## Example Insights from the Dashboard

- `Technology` is the highest-revenue category
- `West` is the strongest-performing region
- `Consumer` is the top customer segment by revenue
- sales show an upward trend over the years in the dataset
- a small group of products concentrates a large share of revenue

## How to Run

### 1. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Create a `.env` file

Use `.env.example` as reference:

```env
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=simple_pipeline
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password
POSTGRES_SCHEMA=public
POSTGRES_TABLE=sales_orders
```

### 4. Run the pipeline

```powershell
python main.py
```

## How to Validate the Load

```sql
SELECT COUNT(*) FROM public.sales_orders;
```

```sql
SELECT row_id, order_id, order_date, customer_name, sales
FROM public.sales_orders
LIMIT 10;
```

## Analytics Layer

The Power BI dashboard connects directly to PostgreSQL and uses the curated table `public.sales_orders` as the analytical source.

Core metrics used in the dashboard:

- `Total Sales`
- `Total Orders`
- `Average Order Value`

## Future Improvements

- add automated tests for ETL steps
- implement incremental loading
- create a star schema version for analytics
- add data quality checks and validation reports
- containerize the project with Docker

