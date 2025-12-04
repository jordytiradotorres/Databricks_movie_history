-- Databricks notebook source
CREATE SCHEMA IF NOT EXISTS movie_silver
LOCATION "/mnt/moviehistory2store/silver";

-- COMMAND ----------

DESCRIBE DATABASE movie_silver
