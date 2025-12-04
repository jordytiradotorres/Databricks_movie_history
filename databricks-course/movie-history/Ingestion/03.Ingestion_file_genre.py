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

from pyspark.sql.functions import lit

# COMMAND ----------

genre_df = spark.read \
            .csv(f"{bronze_folder_path}/{v_file_date}/genre.csv", header=True, inferSchema=True)

# COMMAND ----------

genre_rename_df = genre_df.withColumnsRenamed({"genreId": "genre_id", "genreName": "genre_name"})

# COMMAND ----------

genre_final_df = add_ingestion_date(genre_rename_df) \
    .withColumn("environment", lit(v_environment)) \
    .withColumn("file_date", lit(v_file_date))

# COMMAND ----------

genre_final_df.write.mode("overwrite").format("delta").saveAsTable("movie_silver.genre")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM movie_silver.genre;

# COMMAND ----------

dbutils.notebook.exit("Success")
