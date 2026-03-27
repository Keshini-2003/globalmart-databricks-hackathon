# Databricks notebook source
import dlt

@dlt.table(name="raw_vendors")
def raw_vendors():
    return spark.read.csv(
        "/Volumes/hackathon_practice/bronze/raw/GlobalMart_Retail_Data/vendors.csv",
        header=True
    )