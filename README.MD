# ETL Pipeline – Supabase ( Data Engineer Assessment)

## Overview
This project implements a simple **ETL (Extract, Transform, Load) pipeline** using Python and PostgreSQL (Supabase).

The goal is to:
- Extract recent order data from a Supabase database
- Transform the data into daily business metrics
- Load the transformed results back into the database

The solution is intentionally written in a clear and readable way to demonstrate **understanding, design decisions, and reasoning**, rather than just syntax.

---

## Tech Stack
- Python 3
- PostgreSQL (Supabase)
- psycopg2
- python-dotenv
- VS Code

---

## Project Structure

Juniorde_assessment/
├── etl_pipeline.py # Main ETL logic
├── requirements.txt # Python dependencies
├── .env.example # Environment variable template
├── .gitignore # Files excluded from version control
└── README.md # Project documentation


---

## Environment Setup

### 1. Create a virtual environment
```bash
python -m venv venv

##Activate it:

##Windows

venv\Scripts\activate

##Install dependencies
pip install -r requirements.txt

3. Environment variables

Create a .env file using .env.example as a reference:

USER=your_db_user
PASSWORD=your_db_password
HOST=your_db_host
PORT=5432
DBNAME=your_db_name

# ETL Pipeline Design
# Part A – Database Connection

Uses psycopg2 to connect to PostgreSQL

Environment variables are loaded using python-dotenv

Connection logic is isolated in a reusable function

# Part B – Extract

Extracts orders from the last 30 days

Joins orders, customers, and products

Returns data as a list of dictionaries for easier processing

# Part C – Transform

Aggregates order-level data into daily metrics:

total orders

total revenue

unique customers

Uses Python data structures (dict, set) to ensure correctness and clarity

# Part D – Load

Loads daily summaries into a daily_sales_summary table

Uses PostgreSQL UPSERT (ON CONFLICT) to handle duplicate dates

Logs the number of records inserted or updated

# Part E – Orchestration

A main() function runs the ETL steps in sequence

Logging is used to track pipeline progress and failures

Running the Pipeline
python etl_pipeline.py

# Testing Approach

Each stage of the pipeline was tested independently:

Database connection tested before running ETL

Extract function tested by printing sample records

Transform function tested with in-memory data

Load function verified via database upserts

Improvements With More Time

Add unit tests for each ETL stage

Add schema validation for input data

Improve error handling and retries

Schedule the pipeline using a workflow tool (e.g. Airflow)


# Author

Cameron Hannie
