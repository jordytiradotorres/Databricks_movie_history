# Databricks notebook source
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
# MAGIC ### Ingestión del archivo "language.csv"

# COMMAND ----------

# MAGIC %md
# MAGIC #### Leer el archivo csv usando "DataframeReader" de Spark

# COMMAND ----------

from pyspark.sql.types import StructType, StructField, IntegerType, StringType

# COMMAND ----------

languages_schema = StructType([
    StructField("languageId", IntegerType(), False),
    StructField("languageCode", StringType(), True),
    StructField("languageName", StringType(), True),
])

# COMMAND ----------

language_df = spark.read \
            .option("header", True) \
            .schema(languages_schema) \
            .csv(f"{bronze_folder_path}/{v_file_date}/language.csv")

# COMMAND ----------

# MAGIC %md
# MAGIC #### Paso 2: Seleccionar solo las columnas "requeridas"

# COMMAND ----------

from pyspark.sql.functions import col, lit

# COMMAND ----------

languages_selected_df = language_df.select(col("languageId"), col("languageName"))

# COMMAND ----------

# MAGIC %md
# MAGIC #### Paso 3: Cambiar el nombre de las columnas según lo "requerido"

# COMMAND ----------

languages_renamed_df = languages_selected_df.withColumnsRenamed({
    "languageId": "language_id",
    "languageName": "language_name"})

# COMMAND ----------

# MAGIC %md
# MAGIC #### Paso 4: Agregar la columna "ingestion_date" y "enviroment" al dataframe

# COMMAND ----------

languages_final_columns_df =  add_ingestion_date(languages_renamed_df) \
    .withColumn("environment", lit(v_environment)) \
    .withColumn("file_date", lit(v_file_date))

# COMMAND ----------

# MAGIC %md
# MAGIC #### Paso 5: Escribir datos en data lake en formato "Parquet"

# COMMAND ----------

languages_final_columns_df.write.mode("overwrite").format("delta").saveAsTable("movie_silver.languages")

# COMMAND ----------

df = spark.read.format("delta").load(f"{silver_folder_path}/languages")
df.show(5)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM movie_silver.languages;

# COMMAND ----------

dbutils.notebook.exit("Success")
