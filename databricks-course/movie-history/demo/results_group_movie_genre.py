# Databricks notebook source
from pyspark.sql.functions import sum, dense_rank, desc
from pyspark.sql.window import Window

# COMMAND ----------

# MAGIC %run "../includes/configuration"

# COMMAND ----------

movies_df = spark.read.parquet(f"{silver_folder_path}/movies") 

# COMMAND ----------

genres_df = spark.read.parquet(f"{silver_folder_path}/genre")

# COMMAND ----------

movies_genres_df = spark.read.parquet(f"{silver_folder_path}/movies_genre")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Join entre "genres" y "movies_genres"

# COMMAND ----------

genres_mov_gen_df = genres_df \
    .join(movies_genres_df, genres_df.genre_id == movies_genres_df.genre_id, "inner") \
    .select(genres_df.genre_name, movies_genres_df.movie_id)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Join entre "movies_df" y "genres_mov_gen_df"

# COMMAND ----------

# MAGIC %md
# MAGIC - filtrar las peliculas donde su fecha de lanzamiento sea igual o mayor a 2015

# COMMAND ----------

movies_filter_df = movies_df.filter(movies_df.year_release_date >= 2015)

# COMMAND ----------

results_movies_genres_df = movies_filter_df \
    .join(genres_mov_gen_df, movies_filter_df.movie_id == genres_mov_gen_df.movie_id, "inner")

# COMMAND ----------

results_df = results_movies_genres_df.select("year_release_date", "genre_name", "budget", "revenue")

# COMMAND ----------

results_group_by_df = results_df \
    .groupBy("year_release_date", "genre_name") \
    .agg(
        sum("budget").alias("total_budget"),
        sum("revenue").alias("total_revenue")
    )

# COMMAND ----------

results_dense_rank = Window.partitionBy("year_release_date").orderBy(desc("total_budget"),desc("total_budget"))
final_df = results_group_by_df \
    .withColumn("dense_rank", dense_rank().over(results_dense_rank))

# COMMAND ----------

final_df.write.mode("overwrite").parquet(f"{gold_folder_path}/results_group_movie_genre")

# COMMAND ----------

spark.read.parquet(f"{gold_folder_path}/results_group_movie_genre").show(10)
