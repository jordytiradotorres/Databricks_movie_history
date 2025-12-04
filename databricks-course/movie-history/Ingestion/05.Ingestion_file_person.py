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
# MAGIC ## Ingestión del archivo "person.json"

# COMMAND ----------

from pyspark.sql.types import StructType, StructField, StringType, IntegerType
from pyspark.sql.functions import col, concat, lit

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 1: Leer el archivo JSON usando "DataframeReader" de Spark

# COMMAND ----------

name_schema = StructType([
    StructField("forename", StringType(), True),
    StructField("surname", StringType(), True)
])

# COMMAND ----------

person_schema = StructType([
    StructField("personId", IntegerType(), False),
    StructField("personName", name_schema)
])

# COMMAND ----------

person_df = spark \
    .read \
    .schema(person_schema) \
    .json(f"{bronze_folder_path}/{v_file_date}/person.json")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 2: Renombrar las columnas y añadir nuevas columnas
# MAGIC
# MAGIC 1. Renombrar "personId" a "person_id"
# MAGIC 2. Agregar las columnas "ingestion_date"y "enviroment"
# MAGIC 3. Agregar la columna "name" a partir de la concatenacion de "forename" y "surename"

# COMMAND ----------

person_with_columns_df = person_df \
    .withColumnRenamed("personId", "person_id") \
    .withColumn("name", concat(col("personName.forename"), lit(" "), col("personName.surname"))) \
    .withColumn("environment", lit(v_environment)) \
    .withColumn("file_date", lit(v_file_date))
    
person_added_df = add_ingestion_date(person_with_columns_df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 3: Eliminar las columnas no requeridas

# COMMAND ----------

person_final_df = person_added_df.drop(col("personName"))

# COMMAND ----------

# MAGIC %md
# MAGIC ### Paso 4: Escribir la salida en formato parquet

# COMMAND ----------

# overwrite_partition(person_final_df, "movie_silver", "persons", "file_date")

# COMMAND ----------

# person_final_df.write.mode("append").partitionBy("file_date").format("parquet").saveAsTable("movie_silver.persons")

# COMMAND ----------

merge_condition = "tgt.person_id = src.person_id AND tgt.file_date = src.file_date"
merge_delta_lake(person_final_df, "movie_silver", "persons", silver_folder_path, merge_condition, "file_date")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT file_date, COUNT(1)
# MAGIC FROM movie_silver.persons
# MAGIC GROUP BY file_date;

# COMMAND ----------

dbutils.notebook.exit("Success")
