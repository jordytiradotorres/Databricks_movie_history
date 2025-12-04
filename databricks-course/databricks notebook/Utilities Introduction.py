# Databricks notebook source
dbutils.help()

# COMMAND ----------

dbutils.fs.help()

# COMMAND ----------

dbutils.fs.help("rm")

# COMMAND ----------

# MAGIC %fs
# MAGIC ls /databricks-datasets

# COMMAND ----------

dbutils.fs.ls("/databricks-datasets")

# COMMAND ----------

for folder_name in dbutils.fs.ls("/databricks-datasets"):
    print(folder_name.path)

# COMMAND ----------

dbutils.notebook.help()

# COMMAND ----------

dbutils.notebook.run("./Utilities-Child", 15, {"p_msg": "Ejecucion desde el notebook padre."})
