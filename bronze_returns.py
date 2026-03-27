# Databricks notebook source
import dlt
from pyspark.sql.functions import *

@dlt.table(name="raw_returns")
def raw_returns():
    return spark.read.json(
        "dbfs:/Volumes/hackathon_practice/bronze/raw/GlobalMart_Retail_Data/**/returns*.json",
        multiLine=True
    )