# Databricks notebook source
import dlt
from pyspark.sql.functions import *

@dlt.table(name="cleaned_orders")
def cleaned_orders():
    return dlt.read("raw_orders") \
        .withColumn("order_date", to_date(col("order_approved_at"))) \
        .dropDuplicates()