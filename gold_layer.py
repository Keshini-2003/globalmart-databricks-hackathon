# Databricks notebook source
# MAGIC
# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW dim_customers AS
# MAGIC SELECT 
# MAGIC   SHA2(customer_identifier, 256) AS customer_key,
# MAGIC   customer_identifier AS customer_id,
# MAGIC   FIRST(customer_segment, true) AS segment,
# MAGIC   FIRST(city, true) AS city,
# MAGIC   FIRST(state, true) AS state,
# MAGIC   FIRST(country, true) AS country
# MAGIC FROM global_datamart.global_datamart_dlt.cleaned_customers
# MAGIC GROUP BY customer_identifier;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW dim_products AS
# MAGIC SELECT
# MAGIC   SHA2(product_id, 256) AS product_sk,
# MAGIC   product_id,
# MAGIC   FIRST(categories, true) AS categories,
# MAGIC   FIRST(brand, true) AS brand,
# MAGIC   FIRST(colors, true) AS colors,
# MAGIC   FIRST(weight, true) AS weight
# MAGIC FROM global_datamart.global_datamart_dlt.cleaned_products
# MAGIC GROUP BY product_id;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW dim_vendors AS
# MAGIC SELECT
# MAGIC   SHA2(vendor_id, 256) AS vendor_sk,
# MAGIC   vendor_id,
# MAGIC   FIRST(vendor_name, true) AS vendor_name
# MAGIC FROM global_datamart.global_datamart_dlt.cleaned_vendors
# MAGIC GROUP BY vendor_id;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW dim_order_status AS
# MAGIC SELECT DISTINCT
# MAGIC   SHA2(order_status, 256) AS order_status_sk,
# MAGIC   order_status
# MAGIC FROM global_datamart.global_datamart_dlt.cleaned_orders;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW dim_return_status AS
# MAGIC SELECT DISTINCT
# MAGIC   SHA2(return_status, 256) AS return_status_sk,
# MAGIC   return_status
# MAGIC FROM global_datamart.global_datamart_dlt.cleaned_returns;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM global_datamart.global_datamart_dlt.cleaned_products LIMIT 5;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW fact_orders AS
# MAGIC SELECT
# MAGIC   SHA2(o.order_id, 256) AS order_sk,
# MAGIC   SHA2(o.customer_id, 256) AS customer_sk,
# MAGIC   SHA2(o.vendor_id, 256) AS vendor_sk,
# MAGIC   SHA2(o.ship_mode, 256) AS ship_sk,
# MAGIC   SHA2(o.order_status, 256) AS order_status_sk,
# MAGIC
# MAGIC   o.order_purchase_date,
# MAGIC   o.order_approved_at,
# MAGIC   o.order_delivered_carrier_date,
# MAGIC   o.order_delivered_customer_date,
# MAGIC   o.order_estimated_delivery_date,
# MAGIC
# MAGIC   o.price,
# MAGIC   o.quantity
# MAGIC FROM global_datamart.global_datamart_dlt.cleaned_orders o;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM global_datamart.global_datamart_dlt.cleaned_orders LIMIT 5;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW fact_orders AS
# MAGIC SELECT
# MAGIC   SHA2(order_id, 256) AS order_sk,
# MAGIC   SHA2(customer_id, 256) AS customer_sk,
# MAGIC   SHA2(vendor_id, 256) AS vendor_sk,
# MAGIC   SHA2(ship_mode, 256) AS ship_sk,
# MAGIC   SHA2(order_status, 256) AS order_status_sk,
# MAGIC
# MAGIC   order_date,
# MAGIC   order_approved_at,
# MAGIC   order_delivered_carrier_date,
# MAGIC   order_delivered_customer_date,
# MAGIC   order_estimated_delivery_date
# MAGIC
# MAGIC FROM global_datamart.global_datamart_dlt.cleaned_orders;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW fact_returns AS
# MAGIC SELECT
# MAGIC   SHA2(order_id, 256) AS order_sk,
# MAGIC   refund_amount,
# MAGIC   return_date,
# MAGIC   SHA2(return_reason, 256) AS return_reason_sk,
# MAGIC   SHA2(return_status, 256) AS return_status_sk
# MAGIC FROM global_datamart.global_datamart_dlt.cleaned_returns;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) FROM fact_orders;
# MAGIC SELECT COUNT(*) FROM fact_returns;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) FROM gold.fact_orders;
# MAGIC
# MAGIC SELECT COUNT(*) FROM gold.fact_returns;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE gold.fact_orders AS SELECT * FROM fact_orders;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE gold.fact_returns AS SELECT * FROM fact_returns;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE gold.dim_customers AS SELECT * FROM dim_customers;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE gold.dim_products AS SELECT * FROM dim_products;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE gold.dim_vendors AS SELECT * FROM dim_vendors;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS gold;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE gold.fact_orders AS 
# MAGIC SELECT * FROM fact_orders;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE gold.fact_returns AS 
# MAGIC SELECT * FROM fact_returns;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE gold.dim_customers AS 
# MAGIC SELECT * FROM dim_customers;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE gold.dim_products AS 
# MAGIC SELECT * FROM dim_products;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE gold.dim_vendors AS 
# MAGIC SELECT * FROM dim_vendors;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) FROM gold.fact_orders;
# MAGIC SELECT COUNT(*) FROM gold.fact_returns;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM gold.dim_vendors LIMIT 10;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) FROM gold.dim_vendors;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) FROM gold.fact_orders;
# MAGIC SELECT COUNT(*) FROM gold.fact_returns;
# MAGIC SELECT COUNT(*) FROM gold.dim_customers;