# Databricks notebook source
from pyspark.sql.types import StructType, StructField, IntegerType, StringType
from pyspark.sql.functions import lit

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
# MAGIC ### Ingesta de la carpeta "movie_company"

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 1: Leer los archivos CSV usando "DataFrame Reader" de Spark

# COMMAND ----------

movies_companies_schema = StructType([
    StructField("movieId", IntegerType(), True),
    StructField("companyId", IntegerType(), True),
])

# COMMAND ----------

movies_companies_df = spark \
    .read \
    .schema(movies_companies_schema) \
    .csv(f"{bronze_folder_path}/{v_file_date}/movie_company")


# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 2: Renombrar y añadir columnas

# COMMAND ----------

movies_companies_final_df = movies_companies_df \
  .withColumnsRenamed({"movieId": "movie_id", "companyId": "company_id"}) \
  .withColumns({"environment": lit(v_environment), "file_date": lit(v_file_date)})

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 3: Escribir la salida en formato parquet

# COMMAND ----------

# overwrite_partition(movies_companies_final_df, "movie_silver", "movie_company", "file_date")

# COMMAND ----------

merge_condition = "tgt.movie_id = src.movie_id AND tgt.company_id = src.company_id AND tgt.file_date = src.file_date"
merge_delta_lake(movies_companies_final_df, "movie_silver", "movie_company", silver_folder_path, merge_condition, "file_date")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT file_date, COUNT(1) 
# MAGIC FROM  movie_silver.movie_company
# MAGIC GROUP BY file_date

# COMMAND ----------

dbutils.notebook.exit("Success")
