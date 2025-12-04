# Databricks notebook source
# MAGIC %md
# MAGIC ### Acceder a ADLS mediante Service Principal
# MAGIC 1. "Registrar la aplicacion" en Azure Entra ID / Service Principal
# MAGIC 2. Generar un secreto (contraseña) para la aplicación
# MAGIC 3. Configurar Spark con APP / Client Id, Directory / Tenand Id y Secret
# MAGIC 4. Asignar el Role "Storage Blob Data Contributor" al Data Lake

# COMMAND ----------

client_id = dbutils.secrets.get(scope="movie-history-secret-scope", key="client-id")
tenant_id = dbutils.secrets.get(scope="movie-history-secret-scope", key="tenant-id")
client_secret = dbutils.secrets.get(scope="movie-history-secret-scope", key="client-secret")

# COMMAND ----------

spark.conf.set("fs.azure.account.auth.type.moviehistory2store.dfs.core.windows.net", "OAuth")
spark.conf.set("fs.azure.account.oauth.provider.type.moviehistory2store.dfs.core.windows.net", "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider")
spark.conf.set("fs.azure.account.oauth2.client.id.moviehistory2store.dfs.core.windows.net", client_id)
spark.conf.set("fs.azure.account.oauth2.client.secret.moviehistory2store.dfs.core.windows.net", client_secret)
spark.conf.set("fs.azure.account.oauth2.client.endpoint.moviehistory2store.dfs.core.windows.net", f"https://login.microsoftonline.com/{tenant_id}/oauth2/token")

# COMMAND ----------

display(dbutils.fs.ls("abfss://demo@moviehistory2store.dfs.core.windows.net"))

# COMMAND ----------

display(spark.read.option("header", True).csv("abfss://demo@moviehistory2store.dfs.core.windows.net/movie.csv"))
