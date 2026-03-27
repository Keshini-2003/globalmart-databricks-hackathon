# Databricks notebook source
@dlt.table(name="raw_transactions")
def raw_transactions():
    return spark.read.csv(
        "dbfs:/Volumes/hackathon_practice/bronze/raw/GlobalMart_Retail_Data/**/transactions*.csv",
        header=True
    )