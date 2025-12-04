# Databricks notebook source
# MAGIC %run "../includes/configuration"

# COMMAND ----------

movies_df = spark.read.parquet(f"{silver_folder_path}/movies")

# COMMAND ----------

# movies_filteres_df = movies_df.filter("year_release_date = 2007")
# movies_filteres_df = movies_df.filter(movies_df["year_release_date"] = 2007)
movies_filteres_df = movies_df.filter(movies_df.year_release_date == 2008)

# COMMAND ----------

# movies_filteres_df = movies_df.filter((movies_df.year_release_date == 2007) & (movies_df.vote_average > 7))
movies_filteres_df = movies_df.filter("year_release_date = 2008 and vote_average > 7")

# COMMAND ----------

movies_filteres_df.show(5)
