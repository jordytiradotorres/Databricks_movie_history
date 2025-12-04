# Databricks notebook source
from pyspark.sql.functions import lit, current_timestamp

# COMMAND ----------

# MAGIC %run "../includes/configuration"

# COMMAND ----------

# MAGIC %run "../includes/commom_functions"

# COMMAND ----------

dbutils.widgets.text("p_environment","")
v_environment = dbutils.widgets.get("p_environment")

# COMMAND ----------

dbutils.widgets.text("p_file_date", "2024-12-16")
v_file_date = dbutils.widgets.get("p_file_date")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 1: Leer el archivo JSON usando "DataframeReader" de Spark

# COMMAND ----------

movie_cast_DDL = "roleId INT, languageRole STRING"

# COMMAND ----------

language_role_df = spark \
    .read.option("multiline", "true") \
    .schema(movie_cast_DDL) \
    .json(f"{bronze_folder_path}/{v_file_date}/language_role.json")


# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 2: Renombrar y añadir columnas

# COMMAND ----------

language_role_renamed_added_df = language_role_df \
  .withColumnsRenamed({"roleId": "role_id", "languageRole": "language_role"}) \
  .withColumns({"ingestion_date": current_timestamp(), "environment": lit(v_environment), "file_date": lit(v_file_date)})

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 3: Escribir la salida en formato parquet

# COMMAND ----------

language_role_final_df = language_role_renamed_added_df.write.mode("overwrite").format("delta").saveAsTable("movie_silver.language_role")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM movie_silver.language_role;

# COMMAND ----------

dbutils.notebook.exit("Success")
