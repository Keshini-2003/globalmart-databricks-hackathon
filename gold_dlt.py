# Databricks notebook source
import dlt
from pyspark.sql.functions import *

# =========================
# DIM CUSTOMERS
# =========================
@dlt.table(name="dim_customers")
def dim_customers():
    return (
        spark.read.table("global_datamart.global_datamart_dlt.cleaned_customers")
        .select("customer_identifier", "customer_segment", "city", "state", "country")
        .dropDuplicates(["customer_identifier"])
        .withColumn("customer_key", sha2(col("customer_identifier"), 256))
        .withColumnRenamed("customer_identifier", "customer_id")
        .withColumnRenamed("customer_segment", "segment")
    )

# =========================
# DIM PRODUCTS
# =========================
@dlt.table(name="dim_products")
def dim_products():
    return (
        spark.read.table("global_datamart.global_datamart_dlt.cleaned_products")
        .select("upc", "brand", "categories")
        .dropDuplicates(["upc"])
        .withColumn("product_sk", sha2(col("upc"), 256))
        .withColumnRenamed("categories", "category")
    )

# =========================
# DIM VENDORS
# =========================
@dlt.table(name="dim_vendors")
def dim_vendors():
    return (
        spark.read.table("global_datamart.global_datamart_dlt.cleaned_vendors")
        .select("vendor_id", "vendor_name")
        .dropDuplicates(["vendor_id"])
        .withColumn("vendor_sk", sha2(col("vendor_id"), 256))
    )

# =========================
# DIM SHIP MODE
# =========================
@dlt.table(name="dim_ship_mode")
def dim_ship_mode():
    return (
        spark.read.table("global_datamart.global_datamart_dlt.cleaned_orders")
        .select("ship_mode")
        .dropDuplicates(["ship_mode"])
        .withColumn("ship_sk", sha2(col("ship_mode"), 256))
    )

# =========================
# DIM ORDER STATUS
# =========================
@dlt.table(name="dim_order_status")
def dim_order_status():
    return (
        spark.read.table("global_datamart.global_datamart_dlt.cleaned_orders")
        .select("order_status")
        .dropDuplicates(["order_status"])
        .withColumn("order_status_sk", sha2(col("order_status"), 256))
    )

# =========================
# DIM RETURN STATUS
# =========================
@dlt.table(name="dim_return_status")
def dim_return_status():
    return (
        spark.read.table("global_datamart.global_datamart_dlt.cleaned_returns")
        .select("return_status")
        .dropDuplicates(["return_status"])
        .withColumn("return_status_sk", sha2(col("return_status"), 256))
    )

# =========================
# DIM RETURN REASON
# =========================
@dlt.table(name="dim_return_reason")
def dim_return_reason():
    return (
        spark.read.table("global_datamart.global_datamart_dlt.cleaned_returns")
        .select("return_reason")
        .dropDuplicates(["return_reason"])
        .withColumn("return_reason_sk", sha2(col("return_reason"), 256))
    )

# =========================
# FACT ORDERS
# =========================
@dlt.table(name="fact_orders")
def fact_orders():
    df = spark.read.table("global_datamart.global_datamart_dlt.cleaned_orders")

    return df.select(
        sha2(col("order_id"), 256).alias("order_sk"),
        sha2(col("customer_id"), 256).alias("customer_sk"),
        sha2(col("vendor_id"), 256).alias("vendor_sk"),
        sha2(col("ship_mode"), 256).alias("ship_sk"),
        sha2(col("order_status"), 256).alias("order_status_sk"),

        col("order_id"),
        col("order_date"),
        col("order_approved_at"),
        col("order_delivered_customer_date"),
        col("order_estimated_delivery_date")
    )

# =========================
# FACT RETURNS
# =========================
@dlt.table(name="fact_returns")
def fact_returns():
    df = spark.read.table("global_datamart.global_datamart_dlt.cleaned_returns")

    return df.select(
        sha2(col("order_id"), 256).alias("order_sk"),
        col("refund_amount"),
        col("return_date"),
        sha2(col("return_reason"), 256).alias("return_reason_sk"),
        sha2(col("return_status"), 256).alias("return_status_sk")
    )