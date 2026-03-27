# Databricks notebook source
import dlt

@dlt.table(name="cleaned_products")
def cleaned_products():
    return dlt.read("raw_products").dropDuplicates()