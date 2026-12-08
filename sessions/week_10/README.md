# Semana 10 — Ingeniería de Datos y el Ecosistema Cloud

> *Garbage in, garbage out.* Las semanas anteriores entrenaron modelos sobre
> datos ya preparados. Esta semana el foco es **cómo se preparan**: por qué el
> procesamiento vive en la nube, cómo se reparte el cómputo con Spark, cómo se
> orquesta con Airflow y cómo la arquitectura **Medallion** (Bronze, Silver,
> Gold) convierte un dato crudo en una métrica confiable.

## Objetivos de aprendizaje

Al terminar la semana, el estudiante será capaz de:

1. Mapear los servicios equivalentes de AWS, Google Cloud y Azure para
   almacenamiento, procesamiento y data warehouse.
2. Distinguir ETL de ELT y explicar por qué la nube favorece el segundo.
3. Explicar la topología driver-worker de Spark, la evaluación perezosa y el
   costo de un *shuffle*.
4. Diseñar las tres capas Medallion: Bronze inmutable, Silver con un contrato
   de calidad explícito y Gold con dimensiones declaradas y certificadas.
5. Usar un formato de tabla con transacciones ACID (Delta Lake): historial,
   *time travel* e idempotencia.
6. Describir un DAG de orquestación con dependencias, reintentos y compuertas
   de calidad.

## Ruta de la semana

```mermaid
flowchart LR
    T["0. Teoría<br>material/s10_pde_dsmlia.md"] --> L["1. Laboratorio guiado<br>main.ipynb"]
    L --> R["2. Notebooks del<br>docente"]
    R --> E["3. Ejercicios<br>propuestos"]
    classDef paso fill:#94F8FD,stroke:#1B1B2D,color:#13121D
    class L paso
```

| Orden | Actividad | Material | Resultado esperado |
|---:|---|---|---|
| 0 | Estudiar la teoría de la sesión | [material/s10_pde_dsmlia.md](material/s10_pde_dsmlia.md) | Vocabulario: data lake, data warehouse, lakehouse, ELT, OLAP, driver/worker, DAG, Bronze/Silver/Gold, ACID |
| 1 | Ejecutar el laboratorio guiado | [main.ipynb](main.ipynb) | Lakehouse local con Delta, Silver con cuarentena, Spark, Gold certificada y DAG |
| 2 | Revisar los notebooks del docente | [Databricks](material/s10_proceso_ingesta_arquitectura_medallion.ipynb) y [Colab](material/s10_laboratorio_pipeline_nube_medallion.ipynb) | Identificar por qué dan Silver y Gold distintas con el mismo archivo |
| 3 | Resolver los ejercicios | Final de [main.ipynb](main.ipynb) | Lotes nuevos, *time travel*, zona horaria, particionado y Gold corregida |

Esta semana **no tiene tarea**.

## Temas

1. El Data Science en la nube: elasticidad, separación de almacenamiento y
   cómputo, servicios serverless.
2. Equivalencias entre AWS, Google Cloud y Azure; Databricks como plataforma
   transversal.
3. Motores OLAP columnares: BigQuery (serverless) y Redshift (clúster).
4. Del ETL clásico al ELT moderno.
5. Apache Spark: cómputo distribuido en memoria.
6. Apache Airflow: orquestación con DAGs como código.
7. El Lakehouse y la arquitectura Medallion.
8. Caso: retail peruano con POS y ERP desconectados.

## Apuntes

- **ELT.** Se carga el dato crudo barato en el lago y se transforma después
  con cómputo elástico. El dato original nunca se pierde, así que una
  transformación equivocada se puede rehacer.
- **Las capas Medallion son contratos.**
  - **Bronze** registra lo que llegó, con metadatos de linaje, y solo agrega
    (append-only).
  - **Silver** aplica reglas con nombre: deduplicación por llave de negocio,
    tipos, valores centinela y nulos. Lo que no pasa va a cuarentena con su
    motivo.
  - **Gold** declara sus dimensiones y métricas, y se certifica contra Silver
    antes de publicarse.
- **Delta Lake** agrega a Parquet un registro de transacciones. Cada escritura
  es una versión; se puede leer cualquier versión anterior (*time travel*) y
  una escritura que falla no deja la tabla a medias.
- **Spark** es perezoso: construye un plan y lo optimiza antes de ejecutar. Los
  *Exchange* del plan son *shuffles*, el paso caro. Con poco dato, Spark une
  las particiones y no gana nada frente a pandas.
- **Orquestar** es decidir el orden y **qué no se ejecuta**. Una compuerta de
  calidad que falla debe detener las tareas siguientes. Los reintentos son para
  fallas transitorias, no para reglas de calidad.
- **Lecciones del laboratorio.**
  - Con el mismo `df_bronze.csv`, el notebook de Databricks deja 10,000 filas
    en Silver y el de Colab, 9,849. El de Databricks conserva 150 montos −99
    (un valor centinela) y subestima las ventas en S/ 14,850.
  - La Gold del notebook de Databricks agrupa por la primera columna de texto,
    que es `raw_transaction_id`: resultan 10,000 filas de una transacción cada
    una.

## Archivos de trabajo

| Archivo | Ubicación | Origen |
|---|---|---|
| Teoría transcrita | [material/s10_pde_dsmlia.md](material/s10_pde_dsmlia.md) | `S10_PDE_DSMLIA.pdf` (diapositivas en imagen, transcritas) |
| Notebook del docente: Databricks | [material/s10_proceso_ingesta_arquitectura_medallion.ipynb](material/s10_proceso_ingesta_arquitectura_medallion.ipynb) | `S10_Proceso_Ingesta_Arquitectura_Medallion.ipynb`, con el usuario y los identificadores de Databricks reemplazados por marcadores |
| Notebook del docente: Colab | [material/s10_laboratorio_pipeline_nube_medallion.ipynb](material/s10_laboratorio_pipeline_nube_medallion.ipynb) | `S10_laboratorio_sesion10_pipeline_nube_medallion.ipynb`, sin cambios |
| Dato crudo | [data/sample/df_bronze.csv](../../data/sample/df_bronze.csv) | `df_bronze.csv` del docente (sintético) |
| Laboratorio guiado | [main.ipynb](main.ipynb) | Elaboración propia |
| Figuras del laboratorio | [figures/laboratorio/](figures/laboratorio/) | Generadas por `main.ipynb` |

El docente compartió además cuatro PDF de referencia sobre Spark (*The Data
Scientist's Guide to Apache Spark*, la hoja de referencia de PySpark SQL de
DataCamp, *Learning Spark, 2nd Edition* y *A Gentle Introduction to Apache
Spark*). Son obras de terceros y no se copian al repositorio.

## Desarrollo

`main.ipynb` se ejecuta de principio a fin desde esta carpeta en **menos de un
minuto**. Requiere pandas, pyarrow, `deltalake`, DuckDB y matplotlib (probado
con deltalake 1.7, DuckDB 2.0 y pyarrow 26). La sección 4 es opcional y
necesita además PySpark y Java 17 o superior con `JAVA_HOME` configurado
(probado con PySpark 4.3 y OpenJDK 17); si no están, se salta. Las tablas se
escriben en `lakehouse/`, que Git ignora y que se borra al inicio de cada
ejecución.

| Sección | Contenido |
|---|---|
| 1 | Perfil del dato crudo: duplicados, centinela −99, nulos, cadencia sintética |
| 2 | Bronze append-only en Delta con dos cargas, historial y *time travel* |
| 3 | Silver como contrato con cuarentena y comparación con las dos versiones del docente |
| 4 | Spark local: la lógica del docente tal cual, el contrato en PySpark, el plan y la equivalencia con pandas |
| 5 | Gold certificada (tres tablas) y consultas OLAP con DuckDB |
| 6 | CSV frente a Parquet |
| 7 | Ejecutor de DAG con reintentos y compuerta de calidad |
| 8–9 | Conclusiones y ejercicios |

| Resultado | Valor |
|---|---|
| Bronze tras dos cargas / versión 0 | 20,400 / 10,200 filas |
| Silver / cuarentena / duplicados descartados | 9,849 / 151 / 10,400 |
| Ventas totales: Silver de Databricks / Silver con contrato | S/ 2,402,174 / S/ 2,417,024 |
| Filas de la Gold "automática" del docente | 10,000 (una por transacción) |
| Gold de Spark idéntica a la de pandas | Sí |
| Participación de Lima en las ventas | 41.4 % |
| Parquet frente a CSV (mismo Silver) | 19 % del tamaño |
| DAG con umbral de cuarentena de 1 % | Silver falla, Gold omitida |

<img src="figures/laboratorio/01_gold_region_canal_diario.png" width="720" alt="Ventas por región y canal, y ventas diarias de la capa Gold">

## Dudas o pendientes

- [ ] Resolver los ejercicios propuestos al final de `main.ipynb`.
- [ ] Repetir el pipeline en Databricks Free Edition con la Gold corregida.

## Recursos

- [Databricks: arquitectura Medallion](https://www.databricks.com/glossary/medallion-architecture)
- [Delta Lake: documentación](https://docs.delta.io/)
- [delta-rs (`deltalake` para Python)](https://delta-io.github.io/delta-rs/)
- [Apache Spark: guía de PySpark](https://spark.apache.org/docs/latest/api/python/)
- [Apache Airflow: conceptos de DAG](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html)
- [DuckDB](https://duckdb.org/docs/)

## Tareas relacionadas

- Ninguna esta semana.
