# Databricks notebook source
from pyspark.sql.types import StructType, StructField, IntegerType, StringType
from pyspark.sql.functions import lit, current_timestamp

# COMMAND ----------

# MAGIC %run "../includes/configuration"

# COMMAND ----------

# MAGIC %run "../includes/commom_functions"

# COMMAND ----------

dbutils.widgets.text("p_environment","", "")
v_environment = dbutils.widgets.get("p_environment")

# COMMAND ----------

dbutils.widgets.text("p_file_date", "2021-03-21")
v_file_date = dbutils.widgets.get("p_file_date")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Ingesta de la carpeta "production_company"

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 1: Leer los archivos CSV usando "DataFrame Reader" de Spark

# COMMAND ----------

productions_companies_schema = StructType([
    StructField("companyId", IntegerType(), True),
    StructField("companyName", StringType(), True)
])

# COMMAND ----------

productions_companies_df = spark \
    .read \
    .schema(productions_companies_schema) \
    .csv(f"{bronze_folder_path}/{v_file_date}/production_company")


# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 2: Renombrar y añadir columnas

# COMMAND ----------

productions_companies_final_df = productions_companies_df \
  .withColumnsRenamed({"companyId": "company_id", "companyName": "company_name"}) \
  .withColumns({"environment": lit(v_environment), "file_date": lit(v_file_date)})

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 3: Escribir la salida en formato parquet

# COMMAND ----------

# overwrite_partition(productions_companies_final_df, "movie_silver", "productions_companies", "file_date")

# COMMAND ----------

merge_condition = "tgt.company_id = src.company_id AND tgt.file_date = src.file_date"
merge_delta_lake(productions_companies_final_df, "movie_silver", "productions_companies", silver_folder_path, merge_condition, "file_date")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT file_date, COUNT(1)
# MAGIC FROM movie_silver.productions_companies
# MAGIC GROUP BY file_date

# COMMAND ----------

dbutils.notebook.exit("Success")
