# Databricks notebook source
import dlt

@dlt.table(name="cleaned_vendors")
def cleaned_vendors():
    return dlt.read("raw_vendors").dropDuplicates()