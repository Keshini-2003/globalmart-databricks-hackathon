# Databricks notebook source
import dlt
from pyspark.sql.functions import *
from pyspark.sql.types import *

@dlt.table(name="cleaned_transactions")
def cleaned_transactions():
    return dlt.read("raw_transactions") \
        .withColumn("sales", regexp_replace(col("sales"), '[^0-9.]', '').cast(DecimalType(30,5))) \
        .withColumn("quantity", col("quantity").cast(IntegerType())) \
        .withColumn("profit", col("profit").cast(DecimalType(30,5))) \
        .withColumn("discount",
            when(col("discount").contains("%"),
                regexp_extract(col("discount"), r'(\d+(\.\d+)?)', 1).cast("double")/100
            ).otherwise(col("discount").cast("double"))
        ) \
        .withColumn("payment_type",
            when(col("payment_type")=="?", None).otherwise(col("payment_type"))
        )