-- Databricks notebook source
-- MAGIC %md
-- MAGIC ### Scalar Functions (Funciones Escalares)

-- COMMAND ----------

USE movie_silver;

-- COMMAND ----------

SELECT *, CONCAT(title, ' - ', release_date) AS title_with_release_date
FROM movies;

-- COMMAND ----------

SELECT *, SPLIT(name, " ")[0] as forename, get(SPLIT(name, " "), 2) as sorename 
FROM persons;

-- COMMAND ----------

SELECT *, current_timestamp()
FROM movies;

-- COMMAND ----------

SELECT *, date_format(release_date, "dd-MM-yyyy")
FROM movies;

-- COMMAND ----------

SELECT *, date_add(release_date, 1)
FROM movies;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Aggregate Functions (Funciones de agregacion)

-- COMMAND ----------

SELECT COUNT(1)
FROM movies;

-- COMMAND ----------

SELECT MAX(release_date)
FROM movies;

-- COMMAND ----------

SELECT 
  year_release_date, 
  COUNT(1) AS total_count, 
  SUM(budget) AS sum_budget,
  MAX(budget) AS max_budget,
  MIN(budget) AS min_budget,
  AVG(budget) AS avg_budget
FROM movies
GROUP BY year_release_date
HAVING COUNT(1) > 150
ORDER BY year_release_date;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Window Functions (Funciones de ventana)

-- COMMAND ----------

SELECT title, year_release_date, release_date,
  RANK() OVER(PARTITION BY year_release_date ORDER BY release_date) AS rank
FROM movies
WHERE year_release_date IS NOT NULL
ORDER BY release_date;
