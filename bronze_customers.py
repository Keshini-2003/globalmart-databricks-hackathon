# Databricks notebook source
@dlt.table(name="raw_customers")
def raw_customers():
    return spark.read.csv(
        "dbfs:/Volumes/hackathon_practice/bronze/raw/GlobalMart_Retail_Data/Region */customers*.csv",
        header=True
    )