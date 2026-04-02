# GlobalMart Databricks Hackathon

## Overview
This project implements an end-to-end data pipeline using Databricks.

## Architecture
The pipeline follows a medallion architecture:
- Bronze: Raw data ingestion
- Silver: Data cleaning and transformation
- Gold: Business-ready aggregated data

## Features
- Delta Live Tables (DLT)
- Data Quality Checks
- End-to-end pipeline orchestration
- GenAI-ready data layer

## Folder Structure
- 01_architecture → Design diagrams
- 02_bronze → Raw ingestion notebooks
- 03_silver → Cleaned data notebooks
- 04_gold → Aggregated data notebooks

## Tech Stack
- Databricks
- Python
- SQL
- Delta Lake
- Gen AI
