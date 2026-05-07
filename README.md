# E-commerce Data ETL Pipeline

## Overview
Built an end-to-end ETL pipeline using Python, Pandas, MySQL, and SQLAlchemy to process e-commerce sales data.

## Features
- Extracted raw CSV sales data
- Performed data cleaning and transformation
- Loaded transformed data into MySQL
- Implemented Star Schema data warehouse design
- Built dimension and fact tables
- Executed SQL analytical queries

## Technologies Used
- Python
- Pandas
- MySQL
- SQLAlchemy
- PyMySQL
- Git & GitHub

## Project Structure
ecommerce-etl-pipeline/
│
├── data/
├── scripts/
│ ├── extract.py
│ ├── transform.py
│ └── load.py
│
├── main.py
├── requirements.txt
└── README.md

## How to Run

```bash
pip install -r requirements.txt
python3 main.py

Star Schema
->customers_dim
->products_dim
->sales_fact