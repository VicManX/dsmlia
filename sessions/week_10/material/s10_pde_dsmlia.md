# Sesión 10: Ingeniería de Datos y el Ecosistema Cloud

> Transcripción de `S10_PDE_DSMLIA.pdf` (15 diapositivas). Las diapositivas son imágenes. El texto se transcribió literalmente, los diagramas se rehicieron en Mermaid o en tablas y las ilustraciones se conservan como imagen. La marca de agua "Gemini Notebook" de cada pie se omite.

---

## Diapositiva 1 — Portada

<img src="../figures/s10_pde_dsmlia/slide_01.jpg" width="720">

SESIÓN 10 / DATA SCIENCE & MACHINE LEARNING

**Ingeniería de Datos y el Ecosistema Cloud**

Arquitecturas masivas, procesamiento distribuido y la construcción del paradigma Lakehouse mediante capas Medallion.

**INCLUYE CASO PRÁCTICO END-TO-END – RETAIL PERÚ**

---

## Diapositiva 2 — ¿Por qué el Data Science moderno vive exclusivamente en la nube?

<img src="../figures/s10_pde_dsmlia/slide_02.jpg" width="720">

| Escalabilidad Elástica | Cómputo Distribuido | Servicios Serverless |
|---|---|---|
| Adiós a los servidores on-premise estáticos. La nube permite aprovisionar cientos de nodos bajo demanda en segundos y apagarlos al terminar, pagando solo por los recursos consumidos. | Separación absoluta del almacenamiento y el cómputo. Capacidad de procesar petabytes de registros en paralelo sin cuellos de botella en memoria RAM. | Foco en el despliegue de modelos y el análisis de negocio. Cero mantenimiento de infraestructura física, delegando el parcheo al proveedor cloud. |

---

## Diapositiva 3 — El Mapa del Ecosistema Cloud: Equivalencias Tecnológicas

| | AWS | Google Cloud | Azure |
|---|---|---|---|
| **Enfoque Estratégico** | Pionero, ecosistema enterprise más robusto | Líder nativo en Data Analytics e IA | Integración corporativa profunda con stack Microsoft |
| **Almacenamiento (Data Lake)** | Amazon S3 | Google Cloud Storage (GCS) | Azure Data Lake Storage (ADLS Gen2) |
| **Procesamiento Big Data / Spark** | Amazon EMR | Cloud Dataproc | **Azure Databricks / HDInsight** |
| **Data Warehouse Masivo** | Amazon Redshift | BigQuery | Azure Synapse Analytics |

**Databricks opera transversalmente en las tres nubes como plataforma Lakehouse agnóstica.**

---

## Diapositiva 4 — Motores Analíticos a Escala de Petabytes

<img src="../figures/s10_pde_dsmlia/slide_04.jpg" width="720">

```mermaid
flowchart LR
    B["<b>Google BigQuery</b><br/>- Arquitectura: 100% Serverless puro.<br/>- Fuerte: Consultas SQL ultra-rápidas, auto-escalado<br/>invisible sin necesidad de gestionar la<br/>infraestructura de clusters subyacente."]
    O(("OLAP (Lectura Columnar Masiva)<br/>Análisis matemático sobre millones<br/>de registros en milisegundos."))
    R["<b>Amazon Redshift</b><br/>- Arquitectura: Basado en clusters de nodos dedicados.<br/>- Fuerte: Máximo rendimiento para queries SQL<br/>sumamente complejos, uniones (joins) masivas<br/>y control absoluto sobre el hardware."]
    I["insights"]
    B --> O
    R --> O
    O --> I
```

---

## Diapositiva 5 — La Evolución de las Tuberías de Datos: Del ETL clásico al ELT moderno

<img src="../figures/s10_pde_dsmlia/slide_05.jpg" width="720">

```mermaid
flowchart LR
    subgraph A["Vía A: El Pasado (ETL)"]
        A1["Sistemas<br/>Fuente"] --> A2["Servidor de<br/>Transformación<br/>⚠ Cuello de botella<br/>en memoria RAM"] --> A3["Data<br/>Warehouse"]
    end
    subgraph B["Vía B: El Estándar Cloud (ELT)"]
        B1["Sistemas<br/>Fuente"] --> B2["Data Lake<br/>(Cloud Storage)"] --> B3["Transformación Masiva<br/>(En la Nube)"]
    end
```

**Flexibilidad total y retención del dato crudo. Extraemos barato al Storage y transformamos aprovechando el cómputo infinito del Data Warehouse.**

---

## Diapositiva 6 — Apache Spark: Rompiendo los límites del cómputo tradicional

<img src="../figures/s10_pde_dsmlia/slide_06.jpg" width="720">

**El Problema:** Tablas de 100 millones de registros colapsan Pandas y servidores de un solo núcleo (Out-of-Memory).

```mermaid
flowchart TB
    D["Driver Node<br/>(Director)"]
    W1["Worker Nodes<br/>(Obreros)"]
    W2["Worker Nodes<br/>(Obreros)"]
    W3["Worker Nodes<br/>(Obreros)"]
    W4["Worker Nodes<br/>(Obreros)"]
    D <--> W1
    D <--> W2
    D <--> W3
    D <--> W4
```

*Driver-Worker topology*

- **Cómputo en Memoria:** Macro-cerebro in-memory operando sobre múltiples máquinas físicas.
- **Procesamiento Paralelo:** El Driver recibe la consulta (SQL/Python) y despacha tareas particionadas a los Workers.
- **Ecosistema:** Programable en PySpark o Scala, nativo en AWS EMR y Databricks.

---

## Diapositiva 7 — Apache Airflow: El Director de Orquesta de la Fábrica de Datos

<img src="../figures/s10_pde_dsmlia/slide_07.jpg" width="720">

```mermaid
flowchart LR
    E((Extract)) --> X((" "))
    T((Transform A)) --> X
    L((Load)) --> X
    X --> R1((Load))
    X --> R2((Report))
```

*Directed Acyclic Graph (DAG).* Los rótulos de los nodos de la ilustración son apenas legibles; se transcriben como aparecen.

| | |
|---|---|
| **Director de Orquesta** | Airflow coordina cuándo, cómo y en qué orden estricto se ejecutan las extracciones, limpiezas y reportes. |
| **Infrastructure as Code** | Las tuberías no se diseñan arrastrando cajas; se programan en código Python para garantizar control de versiones y reproducibilidad absoluta. |
| **Tolerancia a Fallos** | La Tarea B jamás iniciará si la Tarea A falla. Monitoreo visual, alertas proactivas y reintentos automáticos. |

---

## Diapositiva 8 — El Patrón de Diseño Lakehouse: Arquitectura Medallion

<img src="../figures/s10_pde_dsmlia/slide_08.jpg" width="720">

**El Paradigma Lakehouse:** Une lo mejor de dos mundos: La escalabilidad y costo del Data Lake (almacenamiento crudo) con el rigor, calidad y garantías transaccionales ACID de un Data Warehouse.

**Marco Lógico:** Garantiza que la información se refine progresivamente, evitando que los analistas consuman datos sucios y que los ingenieros pierdan el historial original.

```mermaid
flowchart BT
    B["Bronze"] --> S["Silver"] --> G["Gold"]
    G -.- V["Aumento de Calidad<br/>y Valor de Negocio"]
```

---

## Diapositiva 9 — Capa Bronze (Zona de Ingesta Raw)

<img src="../figures/s10_pde_dsmlia/slide_09.jpg" width="720">

Fuentes ilustradas: API, CRM, Logs, SQL.

**Estado del Dato:** Crudo, exacto y sin alteraciones respecto al sistema de origen.

**Propósito y Reglas:**
- **Histórico Inmutable:** Una vez que la data entra, nunca se borra ni se modifica (Append-only). Actúa como la caja negra del avión.
- **Seguro de vida:** Si un script de transformación falla, la información original está asegurada aquí para reprocesar desde cero.

**Formatos Óptimos:** Almacenamiento en S3 o GCS bajo formatos particionados como Parquet, Delta Lake o Apache Iceberg.

---

## Diapositiva 10 — Capa Silver (Zona de Refinamiento)

<img src="../figures/s10_pde_dsmlia/slide_10.jpg" width="720">

**Estado del Dato:** Limpio, filtrado, estandarizado y consolidado.

**Propósito y Reglas:**
- **Unificación:** Deduplicación de clientes (Master Data Management), resolución de nulos y estandarización de zonas horarias.
- **Consistencia:** "Av. Larco" y "Avenida Larco" se convierten en el mismo valor exacto.

**Usuario Principal:** El taller del Data Scientist. Al proveer una visión integrada, es la capa predilecta para realizar Feature Engineering exploratorio y entrenar modelos de Inteligencia Artificial.

---

## Diapositiva 11 — Capa Gold (Zona de Consumo de Negocio)

<img src="../figures/s10_pde_dsmlia/slide_11.jpg" width="720">

**Estado del Dato:** Agregaciones certificadas y listas para responder preguntas directivas (Business-Ready).

**Propósito y Reglas:**
- Modelado Dimensional: Estructuras clásicas (Esquema Estrella) altamente optimizadas para BigQuery o Redshift.
- Única Fuente de Verdad: Métricas finales garantizadas (ej. 'Ventas por sucursal por día'). Cero ambigüedades.

**Acceso Estricto (Zero-Trust):** Gobernanza corporativa. Es la única capa que tienen permitido consultar las herramientas de BI (Power BI, Tableau) y los reportes financieros del C-Suite.

---

## Diapositiva 12 — Caso de Estudio: El Reto en el Retail Peruano

<img src="../figures/s10_pde_dsmlia/slide_12.jpg" width="720">

**Contexto:** Cadena nacional de supermercados expandiéndose agresivamente en provincias.

**Status Quo:** POS Cajas ✕ ERP Logístico — CONEXIÓN CORTADA.

| | |
|---|---|
| **La Fricción Operativa (Silos)** | Los Puntos de Venta (POS) y el ERP Logístico no conversan. El cruce manual de datos genera 48 horas de retraso en inventarios. |
| **El Impacto Financiero** | Falsos positivos de stock. La gerencia de Lima ve inventario en el sistema, pero las góndolas en provincias están vacías, perdiendo ventas y fidelidad (Quiebre de Stock). |

---

## Diapositiva 13 — Blueprint Industrial: Arquitectura de la Solución End-to-End

<img src="../figures/s10_pde_dsmlia/slide_13.jpg" width="720">

```mermaid
flowchart LR
    subgraph O["1. Orígenes"]
        P["POS<br/>Transaccional"]
        E["ERP<br/>Logístico"]
    end
    S3["AWS S3 / GCS<br/><b>2. Ingesta ELT (Capa Bronze)</b><br/>Carga automatizada de datos crudos."]
    SP["Apache Spark<br/><b>3. Procesamiento (Capa Silver)</b><br/>Spark limpia y deduplica, orquestado<br/>diariamente por DAGs en Airflow."]
    G["BigQuery / Redshift<br/><b>4. Lakehouse (Capa Gold)</b><br/>Almacenamiento dimensional (Kimball)<br/>cruzando ventas vs. despachos."]
    C["<b>5. Consumo</b><br/>BI y Analítica Ejecutiva."]
    AF{{"Apache Airflow"}}
    P --> S3
    E --> S3
    S3 --> SP --> G --> C
    AF -.-> SP
    AF -.-> C
```

---

## Diapositiva 14 — Impacto del Negocio y Transformación Operativa

<img src="../figures/s10_pde_dsmlia/slide_14.jpg" width="720">

Tablero ilustrado: **Latencia: 1 hr** · **Ventas Totales: S/ 45.2M** · **Tasa Quiebre: 3.5%**

| | |
|---|---|
| **Reducción de Latencia** | Destrucción del retraso de 48 horas. La arquitectura elástica permitió procesar batches automatizados cada hora, brindando visibilidad total del stock durante el mismo día de ventas. |
| **Fiabilidad y Gobierno** | La Capa Gold estableció una única fuente de verdad certificada, erradicando para siempre las discrepancias entre el reporte de la tienda y el del almacén central. |
| **ROI Operativo** | Reducción drástica de la tasa de quiebre de stock. La gerencia en Lima identifica faltantes en provincias de manera proactiva gracias al BI conectado directamente al Data Warehouse. |

---

## Diapositiva 15 — Conclusión y la Siguiente Frontera

<img src="../figures/s10_pde_dsmlia/slide_15.jpg" width="720">

> "Garbage in, Garbage out. Sin una arquitectura de datos corporativa sólida, tuberías inquebrantables y capas certificadas, desplegar modelos de Inteligencia Artificial es matemáticamente imposible."

```mermaid
flowchart BT
    I["Ingeniería de<br/>Datos y Cloud ✔"] --> A["Analítica<br/>Predictiva (IA)"]
```

**Puente a la Sesión 11**

Con la Capa Gold fluyendo en tiempo real, el análisis retrospectivo está completo.

Usaremos estos datos limpios para aplicar **Forecasting de Series de Tiempo.**

Ya no avisaremos del quiebre de stock hoy; predeciremos matemáticamente cuándo ocurrirá la próxima semana.
