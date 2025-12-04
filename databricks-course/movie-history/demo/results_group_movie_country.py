# Databricks notebook source
from pyspark.sql.functions import sum, rank, desc
from pyspark.sql.window import Window

# COMMAND ----------

# MAGIC %run "../includes/configuration"

# COMMAND ----------

movies_df = spark.read.parquet(f"{silver_folder_path}/movies")

# COMMAND ----------

countries_df = spark.read.parquet(f"{silver_folder_path}/countries")

# COMMAND ----------

production_countries_df = spark.read.parquet(f"{silver_folder_path}/production_countries")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Join entre "countries" y "production_countries"

# COMMAND ----------

countries_prod_countries_df = countries_df.join(production_countries_df, countries_df.country_id == production_countries_df.country_id, "inner")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Join entre "movies" y "countries_prod_countries"

# COMMAND ----------

# MAGIC %md
# MAGIC - Filtrar y seleccionar columnas

# COMMAND ----------

movies_filtered_df = movies_df \
    .filter("year_release_date >= 2015")

# COMMAND ----------

movies_countries_df = movies_filtered_df.join(countries_prod_countries_df, movies_filtered_df.movie_id == countries_prod_countries_df.movie_id, "inner")

# COMMAND ----------

movies_countries_df = movies_countries_df.select("year_release_date", "country_name", "budget", "revenue")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Group by

# COMMAND ----------

movies_group_by_df = movies_countries_df \
    .groupBy("year_release_date", "country_name") \
    .agg(
        sum("budget").alias("total_budget"), 
        sum("revenue").alias("total_revenue")
    )

# COMMAND ----------


rank_movies_df = Window.partitionBy("year_release_date").orderBy(
    desc("total_budget"),
    desc("total_revenue"),
)
final_df = movies_group_by_df.withColumn("rank", rank().over(rank_movies_df))


# COMMAND ----------

final_df.write.mode("overwrite").parquet(f"{gold_folder_path}/results_group_movie_country")

# COMMAND ----------

spark.read.parquet(f"{gold_folder_path}/results_group_movie_country").display()
