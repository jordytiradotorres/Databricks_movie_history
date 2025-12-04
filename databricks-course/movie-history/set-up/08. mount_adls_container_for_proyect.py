# Databricks notebook source
# MAGIC %md
# MAGIC ### Mount(Montar) ADLS para el proyecto

# COMMAND ----------

def mount_adls(storage_account_name, container_name):
    # Obtener secret key de Key Vault
    client_id = dbutils.secrets.get(scope="movie-history-secret-scope", key="client-id")
    tenant_id = dbutils.secrets.get(scope="movie-history-secret-scope", key="tenant-id")
    client_secret = dbutils.secrets.get(scope="movie-history-secret-scope", key="client-secret")

    # Establecer configuraciones de Spark
    configs = {"fs.azure.account.auth.type": "OAuth",
          "fs.azure.account.oauth.provider.type": "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider",
          "fs.azure.account.oauth2.client.id": client_id,
          "fs.azure.account.oauth2.client.secret": client_secret,
          "fs.azure.account.oauth2.client.endpoint": f"https://login.microsoftonline.com/{tenant_id}/oauth2/token"}
    
    # Desmontar(unmount) el montaje(mount) si ya existe
    if any(mount.mountPoint == f"/mnt/{storage_account_name}/{container_name}" for mount in dbutils.fs.mounts()):
          dbutils.fs.unmount(f"/mnt/{storage_account_name}/{container_name}")

    
    # Montar el contenedor del Storage Account
    dbutils.fs.mount(
    source = f"abfss://{container_name}@{storage_account_name}.dfs.core.windows.net/",
    mount_point = f"/mnt/{storage_account_name}/{container_name}",
    extra_configs = configs)

    # Listar los Mounts
    display(dbutils.fs.mounts())



# COMMAND ----------

# MAGIC %md
# MAGIC ### Montar(mount) al contenedor Bronze

# COMMAND ----------

mount_adls("moviehistory2store", "bronze")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Montar(mount) al contenedor Silver

# COMMAND ----------

mount_adls("moviehistory2store", "silver")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Montar(mount) al contenedor Gold

# COMMAND ----------

mount_adls("moviehistory2store", "gold")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Montar(mount) al contenedor demo

# COMMAND ----------

mount_adls("moviehistory2store", "demo")
