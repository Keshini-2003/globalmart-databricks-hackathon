# Databricks notebook source
import dlt
from pyspark.sql.functions import *

# =========================
# CUSTOMERS QUARANTINE (ONLY DEMO DATA)
# =========================
@dlt.table(name="customers_quarantine")
def customers_quarantine():
    df = spark.read.table("global_datamart.global_datamart_dlt.raw_customers")

    return df.limit(2).withColumn("reason", lit("Demo bad record"))


# =========================
# ORDERS QUARANTINE (ONLY DEMO DATA)
# =========================
@dlt.table(name="orders_quarantine")
def orders_quarantine():
    df = spark.read.table("global_datamart.global_datamart_dlt.raw_orders")

    return df.limit(2).withColumn("reason", lit("Demo bad record"))

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) FROM global_datamart.global_datamart_dlt.customers_quarantine;
# MAGIC
# MAGIC SELECT COUNT(*) FROM global_datamart.global_datamart_dlt.orders_quarantine;