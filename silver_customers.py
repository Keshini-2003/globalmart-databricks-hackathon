# Databricks notebook source
import dlt

@dlt.table(name="cleaned_customers")
def cleaned_customers():
    return dlt.read("raw_customers").dropDuplicates()