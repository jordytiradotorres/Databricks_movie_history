# Databricks notebook source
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
# MAGIC ## Ingestión del archivo "genre.json"

# COMMAND ----------

from pyspark.sql.types import StructType, StructField, StringType, IntegerType
from pyspark.sql.functions import col, lit

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 1: Leer el archivo JSON usando "DataframeReader" de Spark

# COMMAND ----------

movie_genre_schema = StructType([
    StructField("movieId", IntegerType(), False),
    StructField("genreId", IntegerType(), False)
])

# COMMAND ----------

movie_genre_df = spark \
    .read \
    .schema(movie_genre_schema) \
    .json(f"{bronze_folder_path}/{v_file_date}/movie_genre.json")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 2: Renombrar las columnas y añadir nuevas columnas
# MAGIC

# COMMAND ----------

movie_renamed_df = movie_genre_df \
    .withColumnsRenamed({"movieId": "movie_id", "genreId": "genre_id"})
movie_final_df = add_ingestion_date(movie_renamed_df) \
    .withColumn("environment", lit(v_environment)) \
    .withColumn("file_date", lit(v_file_date))

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 4: Escribir la salida en formato parquet

# COMMAND ----------

# overwrite_partition(movie_final_df, "movie_silver", "movies_genre", "file_date")

# COMMAND ----------

merge_condition = "tgt.movie_id = src.movie_id AND tgt.genre_id = src.genre_id AND tgt.file_date = src.file_date"
merge_delta_lake(movie_final_df, "movie_silver", "movies_genre", silver_folder_path, merge_condition, "file_date")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT file_date, COUNT(1)
# MAGIC FROM movie_silver.movies_genre
# MAGIC GROUP BY file_date

# COMMAND ----------

dbutils.notebook.exit("Success")
