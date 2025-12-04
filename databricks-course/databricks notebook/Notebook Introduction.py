# Databricks notebook source
# MAGIC %md
# MAGIC ### Introduccion a Notebook
# MAGIC ### Interfaz gráfica
# MAGIC ### Comandos mágicos
# MAGIC - %python
# MAGIC - %sql
# MAGIC - %r
# MAGIC - %scala

# COMMAND ----------

message = 'Bienvenido al curso de Databricks y Spark para Data Engineering'

# COMMAND ----------

print(message)

# COMMAND ----------

print("hello world")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Comando mágico SQL

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT 'Hola'

# COMMAND ----------

# MAGIC %md
# MAGIC ### Comando mágico Scala

# COMMAND ----------

# MAGIC %scala
# MAGIC var message = "Hola mundo en scala"
# MAGIC print(message)

# COMMAND ----------

# MAGIC %md
# MAGIC #### Comando mágico %fs

# COMMAND ----------

# MAGIC %fs
# MAGIC ls

# COMMAND ----------

# MAGIC %md
# MAGIC #### Comando mágico SH

# COMMAND ----------

# MAGIC %sh
# MAGIC ps

# COMMAND ----------

# MAGIC %md
# MAGIC #### Comando mágico LSMAGIC

# COMMAND ----------

lsmagic

# COMMAND ----------

# MAGIC %md
# MAGIC #### Información de un comando mágico

# COMMAND ----------

# MAGIC %env?
