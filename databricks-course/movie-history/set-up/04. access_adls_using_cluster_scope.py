# Databricks notebook source
# MAGIC %md
# MAGIC ### Acceder a ADLS mediante Ámbito de Cluster
# MAGIC 1. Establecer la configuración de Spark "fs.azure.account.key" en el cluster
# MAGIC 2. Listar archivos del contenedor demo
# MAGIC 3. Leer datos del archivo "movie.csv"

# COMMAND ----------

dbutils.secrets.listScopes()

# COMMAND ----------

display(dbutils.fs.ls("abfss://demo@moviehistory2.dfs.core.windows.net"))

# COMMAND ----------

display(spark.read.csv("abfss://demo@moviehistory2.dfs.core.windows.net/movie.csv"))
