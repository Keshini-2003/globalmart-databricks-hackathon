# Databricks notebook source
import dlt

@dlt.table(name="raw_products")
def raw_products():
    return spark.read.json(
        "/Volumes/hackathon_practice/bronze/raw/GlobalMart_Retail_Data/products.json",
        multiLine=True
    )