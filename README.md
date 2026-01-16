# Databricks Movie History 🎬

Un proyecto integral de análisis y procesamiento de datos de películas utilizando **Databricks**, que implementa una arquitectura **medallion** (Bronze → Silver → Gold) para transformar datos crudos en insights analíticos sobre presupuestos, ingresos, géneros y compañías productoras.

## 📋 Tabla de Contenidos

- [Descripción General](#descripción-general)
- [Características](#características)
- [Tecnologías](#tecnologías)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Requisitos Previos](#requisitos-previos)
- [Instalación y Configuración](#instalación-y-configuración)
- [Guía de Uso](#guía-de-uso)
- [Módulos Principales](#módulos-principales)
- [Flujo de Datos](#flujo-de-datos)
- [Consultas SQL Disponibles](#consultas-sql-disponibles)

## 🎯 Descripción General

**Databricks Movie History** es una plataforma de inteligencia de datos que procesa información detallada sobre películas, géneros, países, actores, compañías productoras y lenguajes. El proyecto utiliza **Apache Spark** y **Databricks** para construir un data warehouse analítico escalable que permite:

- 💰 Análisis de presupuestos y ingresos por película
- 🎬 Visualizaciones de rentabilidad por compañía productora
- 🌍 Comparativas de éxito cinematográfico por país
- 🎭 Análisis de géneros, actores y lenguajes
- 📊 Reportes ejecutivos y dashboards interactivos

## ✨ Características

### 📥 Ingesta de Datos Multimodal
- **Múltiples formatos**: CSV, JSON, Parquet, Delta
- **13 fuentes de datos**: películas, géneros, idiomas, países, actores, compañías
- **Validación automática** durante la carga
- **Trazabilidad completa** de las transformaciones
- **Manejo de relaciones complejas** (many-to-many)

### 🏗️ Arquitectura Medallion
- **Bronze**: Almacenamiento raw de todos los datos sin procesar
- **Silver**: Datos limpios, validados y estructurados
- **Gold**: Datos optimizados para análisis y reporting
- **Transacciones ACID** con Delta Lake
- **Versionado** de datos y auditoría completa

### 📊 Análisis Avanzado
- **Presupuestos vs Ingresos**: Análisis de rentabilidad
- **Visualizaciones SQL**: Gráficos interactivos
- **Agregaciones complejas**: Por país, género, compañía
- **Consultas optimizadas** para rendimiento
- **Dashboards ejecutivos** listos para Business Intelligence

### ⚡ Rendimiento y Escalabilidad
- **Procesamiento distribuido** con Apache Spark
- **Delta Lake** para operaciones rápidas y transaccionales
- **Particionamiento** inteligente de datos
- **Índices optimizados** para consultas ágiles
- **Almacenamiento en capas** para costos optimizados

## 🔧 Tecnologías

| Tecnología | Descripción | Uso |
|-----------|-------------|-----|
| **Databricks** | Plataforma analytics unificada | Infraestructura principal |
| **Apache Spark (PySpark)** | Motor de procesamiento distribuido | ETL y transformaciones |
| **Databricks SQL** | SQL engine optimizado | Análisis y reporting |
| **Delta Lake** | Formato transaccional de datos | Almacenamiento confiable |
| **Python 3.8+** | Lenguaje de programación | Scripts y notebooks |
| **SQL** | Lenguaje de consultas | Análisis y creación de tablas |
| **Azure Data Lake Storage** | Almacenamiento en la nube | Sistema de archivos distribuido |
| **MLflow** | Gestión de modelos ML | Tracking de experimentos |

## 📁 Estructura del Proyecto

```yaml
databricks-course/
└── movie-history/
│
├── 📥 ingestion/ # Capa de Ingesta de Datos (13 fuentes)
│ ├── 00.ingestion_all_notebooks.py # Ejecutar todas las ingestas
│ ├── 01.ingestion_file_movie.py # Datos de películas
│ ├── 02.ingestion_file_language.py # Idiomas/lenguajes
│ ├── 03.ingestion_file_genre.py # Géneros cinematográficos
│ ├── 04.ingestion_file_country.py # Países
│ ├── 05.ingestion_file_person.py # Actores/Personas
│ ├── 06.ingestion_file_movies_genre.py # Relación película-género
│ ├── 07.ingestion_file_movie_cast.py # Elenco de películas
│ ├── 08.ingestion_file_language_role.py # Roles de idioma
│ ├── 09.ingestion_folder_production_company.py # Compañías productoras
│ ├── 10.ingestion_folder_movie_company.py # Relación película-compañía
│ ├── 11.ingestion_folder_movie_language.py # Relación película-idioma
│ ├── 12.ingestion_folder_production_country.py # Relación compañía-país
│ └── 13.Create_silver_database.sql # Crear DB Silver
│
├── 📦 bronze/ # Capa Bronze (Datos Crudos)
│ └── 01.create_bronze_tables.sql # Crear tablas raw de todas las fuentes
│
├── ⚙️ transformation/ # Transformaciones y Limpieza
│ ├── 01.results_movie_genre_language.py # Relación película-género-idioma
│ ├── 02.results_country_prod_company.py # Relación país-compañía
│ ├── 03.results_group_movie_genre.py # Agregación por género
│ ├── 04.results_group_movie_country.py # Agregación por país
│ ├── 05.create_gold_database.sql # Crear DB Gold
│ └── 06.results_movie.py # Consolidación de películas
│
├── 📊 analysis/ # Análisis y Reportes SQL
│ ├── 01.budget_revenue_country.sql # Presupuesto/ingresos por país
│ ├── 02.budget_revenue_production_company.sql # Presupuesto/ingresos por compañía
│ ├── 03.budget_revenue_country_visualization.sql # Visualización país
│ └── 04.budget_revenue_production_company_visual... # Visualización compañía
│
├── 🎓 demo/ # Demos y Ejemplos Prácticos
│ ├── Python Demos
│ │ ├── 01.filter_demo.py # Ejemplos de filtrado
│ │ ├── 02.join_demo.py # Ejemplos de joins
│ │ ├── 03.join_ejercicio.py # Ejercicios de joins
│ │ ├── 04.aggregation_demo.py # Agregaciones con Spark
│ │ ├── 05.sql_temp_view_demo.py # Vistas temporales SQL
│ │ ├── 06.sql_demo.py # Ejemplos SQL en Python
│ │ └── 11.delta_lake_demo.py # Operaciones Delta Lake
│ │
│ ├── SQL Demos
│ │ ├── 07.sql_objects_demo.sql # Objetos SQL
│ │ ├── 08.sql_dml_demo.sql # DML (INSERT, UPDATE, DELETE)
│ │ ├── 09.sql_functions_demo.sql # Funciones SQL
│ │ └── 10.sql_join_demo.sql # Join patterns
│ │
│ └── Resultados
│ ├── results_group_movie_country.py # Resultados por país
│ └── results_group_movie_genre.py # Resultados por género
│
├── 🔧 includes/ # Configuración Compartida
│ ├── common_functions.py # Funciones reutilizables
│ └── configuration.py # Configuración global del proyecto
│
├── 🚀 set-up/ # Configuración Inicial
│ ├── 01.access_adls_using_access_key.py # Acceso ADLS con clave
│ ├── 02.access_adls_using_token_secret.py # Acceso ADLS con token
│ ├── 03.access_adls_using_services_principal.py # Acceso con service principal
│ ├── 04.access_adls_using_cluster_scope.py # Acceso con scope de cluster
│ ├── 05.Explore_secrets_utility.py # Explorar secretos Databricks
│ ├── 06.Explore_dbfs_root.py # Explorar sistema de archivos
│ ├── 07.mount_adls_using_services_principal.py # Montar ADLS
│ └── 08.mount_container_for_project.py # Montar contenedor del proyecto
│
├── 🛠️ utils/ # Utilidades Auxiliares
│ ├── 01.prepara_for_incremental_load.sql # Preparar carga incremental
│ └── 02.mail_error.ipynb # Notificaciones por email
│
└── 📄 requirements.txt # Dependencias del proyecto
```

## 📋 Requisitos Previos

### Software Requerido
- **Databricks Workspace** con runtime 10.4 LTS o superior
- **Python 3.8+** en ambiente local (opcional)
- **Azure Storage Account** (si usas ADLS)
- **Credenciales de acceso** a recursos Azure
- **Git** para control de versiones

### Acceso y Permisos
- Credenciales de Databricks (token PAT)
- Acceso a Azure Data Lake Storage Gen2
- Permisos para crear bases de datos y tablas
- Credenciales o service principal para ADLS

### Librerías Python

```text
pyspark>=3.0.0
pandas>=1.3.0
numpy>=1.21.0
matplotlib>=3.4.0
plotly>=5.0.0
requests>=2.26.0
pyyaml>=5.4.0
python-dotenv>=0.19.0
```

## 🚀 Instalación y Configuración

### 1. Clonar el Repositorio

```bash
git clone https://github.com/jordytiradotorres/Databricks_movie_history.git
cd Databricks_movie_history/databricks-course/movie-history
```

### 2. Configurar Acceso a Almacenamiento (Set-Up)

Ejecuta en orden en Databricks:

# Opción 1: Usando Access Key
%run ./set-up/01.access_adls_using_access_key

# Opción 2: Usando Service Principal (Recomendado)
%run ./set-up/03.access_adls_using_services_principal

# Verificar acceso
%run ./set-up/06.Explore_dbfs_root

# Montar contenedor
%run ./set-up/08.mount_container_for_project

### 3. Crear Infraestructura Base (Bronze Layer)

# Crear tablas bronze
%run ./bronze/01.create_bronze_tables

### 4. Cargar Datos (Ingestion)

# Opción A: Cargar todo de una vez
%run ./ingestion/00.ingestion_all_notebooks

# Opción B: Cargar por módulo individual
%run ./ingestion/01.ingestion_file_movie
%run ./ingestion/02.ingestion_file_language
%run ./ingestion/03.ingestion_file_genre
# ... etc

### 5. Crear Capa Silver y Transformar

# Crear base de datos Silver
%run ./ingestion/13.Create_silver_database

# Ejecutar transformaciones
%run ./transformation/01.results_movie_genre_language
%run ./transformation/02.results_country_prod_company

### 6. Crear Capa Gold para Análisis

# Crear base de datos Gold
%run ./transformation/05.create_gold_database

# Consolidar datos finales
%run ./transformation/06.results_movie

### 🎮 Guía de Uso

Flujo de Ejecución Principal

```text
1. Set-Up (una sola vez)
   └─ Configurar acceso a ADLS

2. Bronze (una sola vez)
   └─ Crear tablas raw

3. Ingestion (datos crudos)
   └─ Cargar desde fuentes

4. Silver (datos limpios)
   └─ Crear y transformar

5. Gold (datos análisis)
   └─ Crear tablas optimizadas

6. Analysis (consultas)
   └─ Ejecutar análisis SQL
```

### Ejecutar Demos

# Demo de filtrado básico
%run ./demo/01.filter_demo

# Demo de joins
%run ./demo/02.join_demo

# Demo de agregaciones
%run ./demo/04.aggregation_demo

# Demo SQL
%run ./demo/06.sql_demo

# Demo Delta Lake
%run ./demo/11.delta_lake_demo

### Consultas de Análisis Principales

-- Presupuesto y ingresos por país
%run ./analysis/01.budget_revenue_country

-- Presupuesto y ingresos por compañía productora
%run ./analysis/02.budget_revenue_production_company

-- Visualizaciones interactivas
%run ./analysis/03.budget_revenue_country_visualization

### 🔄 Módulos Principales

- 📥 Ingestion (13 fuentes de datos)

# Archivos del Proyecto de Ingestión de Datos

| Archivo | Descripción |
|---------|-------------|
| `00.ingestion_all_notebooks` | Orquesta todas las ingestas |
| `01.ingestion_file_movie` | Datos principales de películas |
| `02.ingestion_file_language` | Idiomas disponibles |
| `03.ingestion_file_genre` | Géneros cinematográficos |
| `04.ingestion_file_country` | Países |
| `05.ingestion_file_person` | Actores, directores, productores |
| `06.ingestion_file_movies_genre` | Relación película ↔ género (N:M) |
| `07.ingestion_file_movie_cast` | Elenco de películas |
| `08.ingestion_file_language_role` | Roles de idioma |
| `09.ingestion_folder_production_company` | Compañías productoras |
| `10.ingestion_folder_movie_company` | Relación película ↔ compañía |
| `11.ingestion_folder_movie_language` | Relación película ↔ idioma |
| `12.ingestion_folder_production_country` | Relación compañía ↔ país |

### ⚙️ Transformation (Limpieza y Consolidación)

# Archivos de Resultados y Procesamiento

| Archivo | Propósito |
|---------|-----------|
| `01.results_movie_genre_language` | Consolidar película-género-idioma |
| `02.results_country_prod_company` | Consolidar país-compañía |
| `03.results_group_movie_genre` | Agregar por género |
| `04.results_group_movie_country` | Agregar por país |
| `05.create_gold_database` | Crear capa Gold |
| `06.results_movie` | Tabla final de películas |

### 📊 Flujo de Datos

```yaml
Fuentes Externas (APIs, CSV, JSON)
           ↓
    ┌──────────────────────┐
    │   INGESTION Layer    │ (13 notebooks)
    │  ├─ Validación       │
    │  └─ Trazabilidad     │
    └──────────────────────┘
           ↓
    ┌──────────────────────┐
    │   BRONZE Layer       │ (Raw Data)
    │  ├─ Tablas raw       │
    │  └─ Sin transformar  │
    └──────────────────────┘
           ↓
    ┌──────────────────────┐
    │ TRANSFORMATION Layer │ (Limpieza)
    │  ├─ Joins complejos  │
    │  ├─ Agregaciones     │
    │  └─ Enriquecimiento  │
    └──────────────────────┘
           ↓
    ┌──────────────────────┐
    │   SILVER Layer       │ (Datos preparados)
    │  ├─ Limpios          │
    │  └─ Validados        │
    └──────────────────────┘
           ↓
    ┌──────────────────────┐
    │    GOLD Layer        │ (Para análisis)
    │  ├─ Optimizadas      │
    │  ├─ Indexadas        │
    │  └─ Para BI/Report   │
    └──────────────────────┘
           ↓
    ┌──────────────────────┐
    │   ANALYSIS Layer     │ (Insights)
    │  ├─ SQL Queries      │
    │  ├─ Dashboards       │
    │  └─ Reportes        │
    └──────────────────────┘
```

### 📚 Consultas SQL Disponibles

#### Análisis Financiero

- Budget vs Revenue por País: ROI por ubicación geográfica
- Rentabilidad por Compañía: Ingresos promedio y total
- Visualizaciones Interactivas: Gráficos de presupuesto e ingresos

#### Agregaciones Complejas

- Películas por género
- Películas por país
- Actores más recurrentes
- Compañías productoras más activas
