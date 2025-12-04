# Databricks notebook source
from pyspark.sql.types import StructType, StructField, IntegerType, StringType
from pyspark.sql.functions import col, lit, current_timestamp

# COMMAND ----------

# MAGIC %run "../includes/configuration"

# COMMAND ----------

# MAGIC %run "../includes/commom_functions"

# COMMAND ----------

dbutils.widgets.text("p_environment","")
v_environment = dbutils.widgets.get("p_environment")

# COMMAND ----------

dbutils.widgets.text("p_file_date", "2024-12-30")
v_file_date = dbutils.widgets.get("p_file_date")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 1: Leer el archivo JSON usando "DataframeReader" de Spark

# COMMAND ----------

movie_cast_schema = StructType([
    StructField("movieId", IntegerType(), False),
    StructField("personId", IntegerType(), False),
    StructField("characterName", StringType(), True),
    StructField("genderId", IntegerType(), False),
    StructField("castOrder", IntegerType(), True)
])

# COMMAND ----------

movie_cast_df = spark \
    .read.option("multiline", "true") \
    .schema(movie_cast_schema) \
    .json(f"{bronze_folder_path}/{v_file_date}/movie_cast.json")


# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 2: Eliminar, Renombrar y añadir columnas

# COMMAND ----------

movie_cast_delete_df = movie_cast_df.drop(col("genderId"), col("castOrder"))

# COMMAND ----------

movie_cast_renamed_df = movie_cast_delete_df.withColumnsRenamed({"movieId": "movie_id", "personId": "person_id", "characterName": "character_name"})

# COMMAND ----------

movie_cast_final_df = movie_cast_renamed_df.withColumns({
    "ingestion_date": current_timestamp(),
    "environment": lit(v_environment),
    "file_date": lit(v_file_date)})

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 3: Escribir la salida en formato parquet

# COMMAND ----------

# overwrite_partition(movie_cast_final_df, "movie_silver", "movie_cast", "file_date")

# COMMAND ----------

merge_condition = "tgt.movie_id = src.movie_id AND tgt.person_id = src.person_id AND tgt.file_date = src.file_date"
merge_delta_lake(movie_cast_final_df, "movie_silver", "movie_cast", silver_folder_path, merge_condition, "file_date")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT file_date, COUNT(1)
# MAGIC FROM movie_silver.movie_cast
# MAGIC GROUP BY file_date

# COMMAND ----------

dbutils.notebook.exit("Success")
