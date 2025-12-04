-- Databricks notebook source
-- MAGIC %md
-- MAGIC ### Join

-- COMMAND ----------

USE movie_silver;

-- COMMAND ----------

DESCRIBE movies;

-- COMMAND ----------

CREATE OR REPLACE TEMP VIEW v_movies_2011 AS
SELECT movie_id, title, budget, revenue, year_release_date, release_date
FROM movies
WHERE year_release_date = 2011;

-- COMMAND ----------

SELECT * FROM v_movies_2011

-- COMMAND ----------

CREATE OR REPLACE TEMP VIEW v_production_countries AS
SELECT *
FROM production_countries;

-- COMMAND ----------

SELECT * FROM v_production_countries;

-- COMMAND ----------

CREATE OR REPLACE TEMP VIEW v_countries AS
SELECT country_id, country_name
FROM countries;

-- COMMAND ----------

SELECT * FROM v_countries;

-- COMMAND ----------

SELECT VM.title, VM.budget, VM.revenue, VM.year_release_date, VM.release_date, VC.country_name
FROM v_movies_2011 AS VM
INNER JOIN v_production_countries AS VPC
ON VM.movie_id = VPC.movie_id
INNER JOIN v_countries AS VC
ON VPC.country_id = VC.country_id;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Left Join

-- COMMAND ----------

SELECT VM.title, VM.budget, VM.revenue, VM.year_release_date, VM.release_date, VC.country_name
FROM v_movies_2011 AS VM
LEFT JOIN v_production_countries AS VPC
ON VM.movie_id = VPC.movie_id
LEFT JOIN v_countries AS VC
ON VPC.country_id = VC.country_id;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Right Join

-- COMMAND ----------

SELECT VM.title, VM.budget, VM.revenue, VM.year_release_date, VM.release_date, VC.country_name
FROM v_movies_2011 AS VM
RIGHT JOIN v_production_countries AS VPC
ON VM.movie_id = VPC.movie_id
RIGHT JOIN v_countries AS VC
ON VPC.country_id = VC.country_id;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Full Join

-- COMMAND ----------

SELECT VM.title, VM.budget, VM.revenue, VM.year_release_date, VM.release_date, VC.country_name
FROM v_movies_2011 AS VM
FULL JOIN v_production_countries AS VPC
ON VM.movie_id = VPC.movie_id
FULL JOIN v_countries AS VC
ON VPC.country_id = VC.country_id;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Semi Join

-- COMMAND ----------

SELECT VM.title, VM.budget, VM.revenue, VM.year_release_date, VM.release_date
FROM v_movies_2011 AS VM
INNER JOIN v_production_countries AS VPC ON VM.movie_id = VPC.movie_id
SEMI JOIN v_countries AS VC ON VPC.country_id = VC.country_id;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Anti Join

-- COMMAND ----------

SELECT VM.title, VM.budget, VM.revenue, VM.year_release_date, VM.release_date
FROM v_movies_2011 AS VM
INNER JOIN v_production_countries AS VPC ON VM.movie_id = VPC.movie_id
ANTI JOIN v_countries AS VC ON VPC.country_id = VC.country_id;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Cross Join

-- COMMAND ----------

SELECT VM.title, VM.budget, VM.revenue, VM.year_release_date, VM.release_date, VC.country_name
FROM v_movies_2011 AS VM
CROSS JOIN v_countries AS VC;
