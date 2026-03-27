# Databricks notebook source
import dlt

@dlt.table(name="raw_orders")
def raw_orders():
    return spark.read.csv(
        "dbfs:/Volumes/hackathon_practice/bronze/raw/GlobalMart_Retail_Data/Region */orders*.csv",
        header=True
    )