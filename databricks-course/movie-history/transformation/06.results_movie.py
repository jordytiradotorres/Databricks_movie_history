# Databricks notebook source
# MAGIC %md
# MAGIC ### Crear la tabla results_movie en la capa "gold"

# COMMAND ----------

dbutils.widgets.text("p_file_date", "2024-12-30")
v_file_date = dbutils.widgets.get("p_file_date")

# COMMAND ----------

spark.sql("""
          CREATE TABLE IF NOT EXISTS movie_gold.results_movie (
              year_release_date INT,
              country_name STRING,
              company_name STRING,
              budget FLOAT,
              revenue FLOAT,
              movie_id INT,
              country_id INT,
              company_id INT,
              created_date DATE,
              updated_date DATE
          )
          USING DELTA
          """)

# COMMAND ----------

spark.sql(f"""
            CREATE OR REPLACE TEMP VIEW v_results_movie
            AS
            SELECT M.year_release_date, C.country_name, PCO.company_name, 
                M.budget, M.revenue, M.movie_id, C.country_id, PCO.company_id
            FROM movie_silver.movies AS M
            INNER JOIN movie_silver.production_countries AS PC ON M.movie_id = PC.movie_id
            INNER JOIN movie_silver.countries AS C ON C.country_id = PC.country_id
            INNER JOIN movie_silver.movie_company AS MC ON M.movie_id = MC.movie_id
            INNER JOIN movie_silver.productions_companies AS PCO ON MC.company_id = PCO.company_id
            WHERE M.file_date = '{v_file_date}'
            """)

# COMMAND ----------

spark.sql("""
            MERGE INTO movie_gold.results_movie tgt -- donde se va a almacenar
            USING v_results_movie src -- vista o tabla de origen
            ON (tgt.movie_id = src.movie_id AND tgt.country_id = src.country_id AND tgt.company_id = src.company_id)
            WHEN MATCHED THEN -- cuando exista una coincidencia, vamos a actualizar los valores
            UPDATE SET
                tgt.year_release_date = src.year_release_date,
                tgt.country_name = src.country_name,
                tgt.company_name = src.company_name,
                tgt.budget = src.budget,
                tgt.revenue = src.revenue,
                tgt.updated_date = current_timestamp
            WHEN NOT MATCHED THEN -- cuando no exista coincidencia, voy a establecer un orden
            INSERT (year_release_date, country_name, company_name, budget, revenue, movie_id, country_id, company_id, created_date)
            VALUES (src.year_release_date, src.country_name, src.company_name, src.budget, src.revenue, src.movie_id, src.country_id, src.company_id, current_timestamp)
            """)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(1) FROM v_results_movie

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(1) FROM movie_gold.results_movie
