# Databricks notebook source
from pyspark.sql.types import StructType, StructField, IntegerType, StringType
from pyspark.sql.functions import lit, col, current_timestamp

# COMMAND ----------

# MAGIC %run "../includes/configuration"

# COMMAND ----------

# MAGIC %run "../includes/commom_functions"

# COMMAND ----------

dbutils.widgets.text("p_environment","", "")
v_environment = dbutils.widgets.get("p_environment")

# COMMAND ----------

dbutils.widgets.text("p_file_date", "2024-12-30")
v_file_date = dbutils.widgets.get("p_file_date")

# COMMAND ----------

# MAGIC %md
# MAGIC > ### Ingesta de la carpeta "production_country"

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 1: Leer los archivos JSON usando "DataFrame Reader" de Spark

# COMMAND ----------

production_country_schema = StructType([
    StructField("movieId", IntegerType(), True),
    StructField("countryId", IntegerType(), True)
])

# COMMAND ----------

production_country_df = spark \
    .read \
    .schema(production_country_schema) \
    .option("multiline","true") \
    .json(f"{bronze_folder_path}/{v_file_date}/production_country")


# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 2: Renombrar y añadir columnas

# COMMAND ----------

production_country_final_df = production_country_df \
  .withColumnsRenamed({"movieId": "movie_id", "countryId": "country_id"}) \
  .withColumns({"environment": lit(v_environment), "file_date": lit(v_file_date)})

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 4: Escribir la salida en formato parquet

# COMMAND ----------

# overwrite_partition(production_country_final_df, "movie_silver", "production_countries", "file_date")

# COMMAND ----------

merge_condition = "tgt.movie_id = src.movie_id AND tgt.country_id = src.country_id AND tgt.file_date = src.file_date"
merge_delta_lake(production_country_final_df, "movie_silver", "production_countries", silver_folder_path, merge_condition, "file_date")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT file_date, COUNT(1)
# MAGIC FROM movie_silver.production_countries
# MAGIC GROUP BY file_date

# COMMAND ----------

dbutils.notebook.exit("Success")
