# Databricks notebook source
dbutils.widgets.text("p_msg", "", "parámetro de entrada")

# COMMAND ----------

v_msg = dbutils.widgets.get("p_msg")

# COMMAND ----------

dbutils.widgets.help()

# COMMAND ----------

print("soy el hijo del notebook: Utilities Introduction, " + v_msg)

# COMMAND ----------

dbutils.notebook.exit("Ejecucion con exitos.")
