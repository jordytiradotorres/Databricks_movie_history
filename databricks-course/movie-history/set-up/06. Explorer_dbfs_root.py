# Databricks notebook source
# MAGIC %md
# MAGIC ### Explorar DBFS root
# MAGIC 1. Mostrar los directorios en el almacenamiento DBFS
# MAGIC 2. Mostrar el contenido de un directorio DBFS dentro del root
# MAGIC
# MAGIC   * con DBFS
# MAGIC   * sin DBFS
# MAGIC
# MAGIC 3. Mostrar el contenido del sitema de archivos local
# MAGIC 4. Interartuar con el explorador de archivos DBFS
# MAGIC 5. Cargar archivo en el FileStore

# COMMAND ----------

# MAGIC %fs
# MAGIC ls dbfs:/

# COMMAND ----------

dbutils.fs.ls("/")

# COMMAND ----------

# MAGIC %fs
# MAGIC ls dbfs:/databricks-datasets

# COMMAND ----------

dbutils.fs.ls("/databricks-datasets")

# COMMAND ----------

# MAGIC %fs
# MAGIC ls file:/

# COMMAND ----------

dbutils.fs.ls("/FileStore")

# COMMAND ----------

# MAGIC %fs
# MAGIC ls dbfs:/
