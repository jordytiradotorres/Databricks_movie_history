-- Databricks notebook source
USE movie_gold;

-- COMMAND ----------

SELECT * FROM results_movie

-- COMMAND ----------

SELECT country_name,
  count(country_name) AS total_movie,
  sum(budget) AS total_budget,
  sum(revenue) AS total_revenue
FROM results_movie
GROUP BY country_name
ORDER BY total_movie DESC;

-- COMMAND ----------

SELECT country_name,
  count(country_name) AS total_movie,
  sum(budget) AS total_budget,
  CAST(avg(budget) AS DECIMAL(18,2)) AS avg_budget,
  sum(revenue) AS total_revenue,
  CAST(avg(revenue) AS DECIMAL(18,2)) AS avg_revenue
FROM results_movie
GROUP BY country_name
ORDER BY total_movie DESC;

-- COMMAND ----------

SELECT country_name,
  count(country_name) AS total_movie,
  sum(budget) AS total_budget,
  CAST(avg(budget) AS DECIMAL(18,2)) AS avg_budget,
  sum(revenue) AS total_revenue,
  CAST(avg(revenue) AS DECIMAL(18,2)) AS avg_revenue
FROM results_movie
WHERE year_release_date BETWEEN 2010 AND 2015
GROUP BY country_name
ORDER BY total_movie DESC;
