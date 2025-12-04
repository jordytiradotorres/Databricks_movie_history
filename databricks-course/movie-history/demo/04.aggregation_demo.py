# Databricks notebook source
# MAGIC %md
# MAGIC ### Spark Aggregate Functions

# COMMAND ----------

# MAGIC %md
# MAGIC ### Funciones simples de agregacion

# COMMAND ----------

from pyspark.sql.functions import count, countDistinct, sum, min, max, avg, rank, dense_rank, desc
from pyspark.sql.window import Window

# COMMAND ----------

# MAGIC %run "../includes/configuration"

# COMMAND ----------

movies_df = spark.read.parquet(f"{silver_folder_path}/movies")

# COMMAND ----------

movies_df.select(count("*")).show()

# COMMAND ----------

movies_df.select(count(movies_df.year_release_date)).show()

# COMMAND ----------

movies_df.select(countDistinct("year_release_date")).show()

# COMMAND ----------

movies_df.select(sum("budget")).display()

# COMMAND ----------

movies_df.filter(movies_df.year_release_date == 2016) \
    .select(sum("budget"), count("movie_id")) \
    .display()

# COMMAND ----------

# MAGIC %md
# MAGIC ### Group By

# COMMAND ----------

movies_df.groupBy("year_release_date") \
    .sum("budget") \
    .display(5)

# COMMAND ----------

movie_group_by_df = movies_df.groupBy("year_release_date") \
    .agg(
        sum("budget").alias("total_budget"),
        avg("budget").alias("avg_budget"), 
        min("budget").alias("min_budget"), 
        max("budget").alias("max_budget"),
        count("movie_id").alias("total_movies"))


# COMMAND ----------

# MAGIC %md
# MAGIC ### Window Functions

# COMMAND ----------

movie_rank = Window.partitionBy("year_release_date").orderBy(desc("budget"))
movie_dense_rank = Window.partitionBy("year_release_date").orderBy(desc("budget"))

movies_df \
    .select("title","budget","year_release_date") \
    .filter("year_release_date is not null") \
    .withColumn("rank", rank().over(movie_rank)) \
    .withColumn("dense_rank", dense_rank().over(movie_dense_rank)) \
    .display()

# COMMAND ----------


