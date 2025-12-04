# Databricks notebook source
from pyspark.sql.functions import current_timestamp, desc

# COMMAND ----------

# MAGIC %run "../includes/configuration"

# COMMAND ----------

movies_df = spark.read.parquet(f"{silver_folder_path}/movies").filter("year_release_date >= 2010")

# COMMAND ----------

countries_df = spark.read.parquet(f"{silver_folder_path}/countries")

# COMMAND ----------

production_countries_df = spark.read.parquet(f"{silver_folder_path}/production_countries")

# COMMAND ----------

movie_company_df = spark.read.parquet(f"{silver_folder_path}/movie_company")

# COMMAND ----------

productions_companies_df = spark.read.parquet(f"{silver_folder_path}/productions_companies")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Join de "production_country" y "country"

# COMMAND ----------

country_production_country_df = countries_df \
    .join(production_countries_df, countries_df.country_id == production_countries_df.country_id, "inner") \
    .select(countries_df.country_name, production_countries_df.movie_id)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Join de "movie_company" y "production_company"

# COMMAND ----------

movies_company_production_company_df = movie_company_df \
    .join(productions_companies_df, movie_company_df.company_id == productions_companies_df.company_id, "inner") \
    .select(productions_companies_df.company_name, movie_company_df.movie_id)


# COMMAND ----------

# MAGIC %md
# MAGIC #### Join entre "movies_df" con "country_production_country_df" y "movies_company_production_company_df"

# COMMAND ----------

# MAGIC %md
# MAGIC - Filtrar las peliculas donde su fecha de lanzamiento es mayor o igual a 2010

# COMMAND ----------

movies_filter_df = movies_df.filter(movies_df.year_release_date >= 2010)

# COMMAND ----------

results_movies_country_prod_company_df = movies_filter_df \
    .join(country_production_country_df, movies_filter_df.movie_id == country_production_country_df.movie_id, "inner") \
    .join(movies_company_production_company_df, movies_filter_df.movie_id == movies_company_production_company_df.movie_id, "inner")
    

# COMMAND ----------

# MAGIC %md
# MAGIC - Crear la columna "created_date"

# COMMAND ----------

results_df = results_movies_country_prod_company_df \
    .select("title", "budget", "revenue", "duration_time","release_date", "country_name", "company_name") \
    .withColumn("created_date", current_timestamp())

# COMMAND ----------

results_order_by_df = results_df.orderBy(results_df.title.asc())

# COMMAND ----------

results_order_by_df.write.mode("overwrite").parquet(f"{gold_folder_path}/results_country_prod_company")

# COMMAND ----------

df = spark.read.parquet(f"{gold_folder_path}/results_country_prod_company")
display(df)
