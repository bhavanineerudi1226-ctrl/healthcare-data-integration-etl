Healthcare Data Integration ETL Pipeline

Project Overview

A Python-based ETL pipeline that processes healthcare claims data, validates records, identifies duplicate claims, and separates valid and rejected records.

This project uses sample data to demonstrate data integration and data quality practices.

Key Features

Extracts healthcare claims from CSV files.

Validates claim records.

Identifies and removes duplicate records.

Separates valid and rejected claims.

Generates claims summary and rejected claims CSV reports.

Stores processed data in a SQLite database.

Includes automated tests using pytest.

Technologies Used

Python

Pandas

SQLite

SQL

CSV

Pytest

Project Structure

healthcare-data-integration-etl/
├── claims.csv
├── pipeline.py
├── run_pipeline.py
├── test_pipeline.py
├── requirements.txt
├── README.md
└── output/
    ├── claims_summary.csv
    └── rejected_claims.csv

How to Run

Install dependencies:

python -m pip install -r requirements.txt

Run the pipeline:

python run_pipeline.py

Run automated tests:

python -m pytest -v

Sample Execution Results

Valid claims loaded: 4

Rejected claims: 2

Automated tests: 1 passed

Disclaimer

This is an independent portfolio project using sample data. It does not contain real patient or healthcare information.
