# Sales Analysis Project

## Overview

This project provides a complete data pipeline for analyzing sales, customer, and product data from a retail store. It starts with creating and populating a PostgreSQL database, connecting to it with Python, performing SQL-based challenges, and finally conducting in-depth analysis and KPI calculation using Pandas and Matplotlib within Jupyter Notebooks.

The project is structured to follow best practices, including the use of virtual environments, environment variables for sensitive data, and a modular project architecture.

## Features

- **Database Setup**: SQL schema for `clients`, `products`, and `sales` tables.
- **Data Population**: A Python script using `Faker` to generate realistic, random data.
- **Reusable DB Connection**: A centralized Python module to handle the database connection.
- **SQL Analysis**: Jupyter Notebook to solve key business questions using SQL queries.
- **Pandas & Visualization Analysis**: A second notebook for in-depth analysis, including:
  - Customer segmentation by gender and city.
  - Monthly sales trends.
  - New customer acquisition tracking.
- **KPI Calculation**:
  - Average Ticket Size
  - Customer Retention Rate (Repeat Customers)
  - Monthly Sales Growth

## Project Structure

```bash
sales_analysis/
├── .venv/                      # Python virtual environment
├── data/
│   └── processed/
│       └── sales_data.parquet  # Processed data for analysis
├── notebooks/
│   ├── 01_data_ingestion_and_sql_challenges.ipynb
│   └── 02_pandas_analysis_and_kpis.ipynb
├── src/
│   ├── db/
│   │   └── database.py         # Reusable database connection module
│   └── data/
│       └── populate_db.py      # Script to populate the DB with fake data
├── .env                        # Environment variables (DB credentials)
├── .gitignore                  # Files to ignore for version control
├── README.md                   # This file
└── requirements.txt            # Project dependencies
```

## Getting Started

### Prerequisites

- Python 3.8+
- PostgreSQL Server
- A database management tool like Navicat or DBeaver (optional, but recommended).

### 1. Clone the Repository 

```bash
git clone https://github.com/Elimge/sales-activity-py.git
cd sales_analysis
```
###  2. Setup the Environment

Create and activate a Python virtual environment.

```bash
# Create the virtual environment
python -m venv .venv

# Activate it
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
```

Install the required dependencies.

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a .env file in the project root. This file will store your database credentials securely. Add the following content and replace the placeholders with your actual database credentials.

```bash
DB_NAME=sales_db
DB_USER=your_postgres_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### 4. Database and Schema Creation

1.   Connect to your PostgreSQL server using your preferred database tool (e.g., Navicat).

2.   Create a new database named sales_db (or the name you specified in .env).

3.   Execute the following SQL statements to create the required tables:
```sql
CREATE TABLE clients (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    city VARCHAR(50),
    age INTEGER,
    gender VARCHAR(20)
);

CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10, 2)
);

CREATE TABLE sales (
    id SERIAL PRIMARY KEY,
    id_client INTEGER REFERENCES clients(id),
    id_product INTEGER REFERENCES products(id),
    quantity INTEGER,
    date DATE
);
```

###  5. Populate the Database

Run the populate_db.py script from the project root directory to fill the tables with random data.
``` python
python -m src.data.populate_db
```

This will generate 50 clients, 20 products, and 200 sales records by default.

## Usage

The analysis is split into two Jupyter Notebooks located in the `notebooks/` directory. They are designed to be run in order.

### Notebook 1: `01_data_ingestion_and_sql_challenges.ipynb`

This notebook connects to the PostgreSQL database, runs the initial SQL challenges, and creates a master DataFrame by joining all tables. Finally, it saves the processed data as `sales_data.parquet` in the `data/processed/` directory for efficient use in the next step.

### Notebook 2: `02_pandas_analysis_and_kpis.ipynb`

This notebook loads the `sales_data.parquet` file and performs the main analysis using Pandas. It answers business questions, calculates key performance indicators (KPIs), and generates visualizations for:
- Monthly sales performance.
- New customer acquisition over time.

## Technologies Used

- **Backend**: Python
- **Database**: PostgreSQL
- **Data Analysis**: Pandas
- **Data Visualization**: Matplotlib
- **Libraries**:
  - `psycopg2-binary`: PostgreSQL adapter for Python.
  - `Faker`: To generate fake data.
  - `python-dotenv`: To manage environment variables.
  - `pyarrow`: To work with the Parquet file format.
  - `Jupyter`: For interactive data analysis.

## Author

Created by **Miguel Canedo Vanegas**
* Github: [@Elimge](https://github.com/Elimge)
* **Email:** elimge@outlook.com