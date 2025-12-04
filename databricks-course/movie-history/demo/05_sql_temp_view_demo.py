# Databricks notebook source
# MAGIC %md
# MAGIC ### Acceso al Dataframe mediante SQL

# COMMAND ----------

# MAGIC %md
# MAGIC #### Local Temp View
# MAGIC 1. Crear vista(view) temporal en la base de datos
# MAGIC 2. Acceder a la vista(view) desde la celda SQL
# MAGIC 3. Acceder a la vista(view) desde la celda Python
# MAGIC 5. Acceder a la vista(view) desde otro notebook

# COMMAND ----------

# MAGIC %run "../includes/configuration"

# COMMAND ----------

results_movie_genre_language_df = spark.read.parquet(f"{gold_folder_path}/results_movie_genre_language")

# COMMAND ----------

results_movie_genre_language_df.createOrReplaceTempView("v_movie_genre_language")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM v_movie_genre_language
# MAGIC WHERE vote_average > 7.5;

# COMMAND ----------

results_movie_genre_language_df_2 = spark.sql("SELECT * FROM v_movie_genre_language WHERE vote_average > 7.5").show(10)

# COMMAND ----------

# MAGIC %md
# MAGIC #### Global Temp View
# MAGIC
# MAGIC ##### Objetivos
# MAGIC 1. Crear vista(view) temporal global del Dataframe
# MAGIC 2. Acceder a la vista(view) desde la celda SQL
# MAGIC 3. Acceder a la vista(view) desde la celda Python
# MAGIC 5. Acceder a la vista(view) desde otro notebook

# COMMAND ----------

results_movie_genre_language_df.createOrReplaceGlobalTempView("gv_movie_genre_language")

# COMMAND ----------

# MAGIC %sql
# MAGIC show tables in global_temp

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from global_temp.gv_movie_genre_language

# COMMAND ----------

spark.sql("SELECT * FROM global_temp.gv_movie_genre_language").display()
