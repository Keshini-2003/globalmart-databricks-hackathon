# Databricks notebook source
import dlt
from pyspark.sql.functions import *

@dlt.table(name="cleaned_returns")
def cleaned_returns():
    return dlt.read("raw_returns") \
        .withColumn("refund_amount", col("refund_amount").cast("double"))