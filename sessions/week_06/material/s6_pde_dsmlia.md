# S6_PDE_DSMLIA — Machine Learning No Supervisado

> Transcripción de `S6_PDE_DSMLIA.pdf` (sesión 06). El PDF no contiene texto extraíble: el texto se transcribió desde cada diapositiva, los diagramas se redibujaron en Mermaid y las tablas se pasaron a Markdown. Se conservan como imagen las diapositivas cuyo valor es visual (1, 2, 5, 6, 7, 9, 10, 11, 14 y 15).

---

## Diapositiva 1 — Portada

<img src="../figures/s6_pde_dsmlia/slide_01.jpg" width="720" alt="Diapositiva 01">

**Machine Learning No Supervisado**

Descubriendo lo Invisible: Clustering, Segmentación y Reducción de Dimensionalidad

---

## Diapositiva 2 — El Dilema de la Etiqueta: Cuando los Datos Deben Hablar por Sí Mismos

<img src="../figures/s6_pde_dsmlia/slide_02.jpg" width="720" alt="Diapositiva 02">

**Sesión 05 - El Retrovisor**

| ID Cliente | Edad | Historial de Crédito | Saldo Pendiente | Transac­ciones | Riesgo | Y: Default / Churn |
|---|---|---|---|---|---|---|
| 100001 | 56 | No | $33.5K | 14 | No | **Sí** |
| 100002 | 44 | No | $50.2K | 13 | Sí | **No** |
| 100003 | 54 | No | $48.3K | 12 | No | **Sí** |
| 100004 | 46 | No | $21.2K | 9 | Sí | **No** |
| 100005 | 30 | No | $13.1K | 8 | No | **No** |

> **Aprendizaje Supervisado:** Predecimos lo conocido guiados por una etiqueta histórica.

**Sesión 06 - El Universo Oscuro**

> **Aprendizaje No Supervisado:** ¿Qué sucede cuando tenemos terabytes de transacciones, y absolutamente ninguna etiqueta?

**El Machine Learning No Supervisado es el arte matemático de descubrir estructuras, arquetipos y reglas ocultas en un universo de datos sin categorizar.**

---

## Diapositiva 3 — Apliicaciones Estratégicas en el Mercado Peruano

| Retail y E-commerce | Banca y Finanzas | Telecomunicaciones |
|---|---|---|
| Hiper-personalización de catálogos y sistemas de recomendación basados en la afinidad de canastas de compra. | Detección de anomalías algorítmicas y fraude financiero sin depender de tipologías previas (lavado de activos). | Identificación de micro-nichos de comportamiento para estrategias proactivas de retención y prevención de churn. |

---

## Diapositiva 4 — El Ecosistema No Supervisado

```mermaid
flowchart TD
    D["Datos Masivos"] --> R["1. Comprimir el Ruido<br/><b>Reducción de Dimensionalidad</b><br/>Simplificamos el espacio de características<br/>(PCA, t-SNE) para aislar la señal matemática."]
    D --> C["2. Dibujar las Constelaciones<br/><b>Clustering</b><br/>Agrupamos matemáticamente esa señal en<br/>arquetipos distintos y accionables<br/>(K-Means, Jerárquico, DBSCAN)."]
```

---

## Diapositiva 5 — Comprimiendo la Señal: Análisis de Componentes Principales (PCA)

<img src="../figures/s6_pde_dsmlia/slide_05.jpg" width="720" alt="Diapositiva 05">

*Projection Room — Máxima Varianza Retenida*

**El Concepto**
Una transformación lineal que proyecta datos de alta dimensionalidad hacia un espacio menor, maximizando la varianza (la información retenida).

**La Utilidad**
Comprime espacios masivos (ej. de 50 variables a 3) eliminando el ruido y la colinealidad antes de agrupar.

**El Foco**
Preserva la estructura global de los datos.

---

## Diapositiva 6 — El Mapa de Relaciones: t-SNE

<img src="../figures/s6_pde_dsmlia/slide_06.jpg" width="720" alt="Diapositiva 06">

*t-SNE (Despliegue No Lineal)*

**El Concepto**
t-Distributed Stochastic Neighbor Embedding. Algoritmo no lineal que preserva los vecindarios locales (puntos cercanos en 3D se mantienen cercanos en 2D).

**La Utilidad**
Es la herramienta definitiva para la visualización en 2D o 3D de segmentos complejos de clientes.

**La Regla de Oro**
t-SNE se usa para exploración gráfica y entendimiento humano; PCA es preferido para feature engineering.

---

## Diapositiva 7 — La Anatomía del Clustering Perfecto

<img src="../figures/s6_pde_dsmlia/slide_07.jpg" width="720" alt="Diapositiva 07">

¿Qué hace que un segmento matemático sea valioso para el negocio?
Todo algoritmo busca optimizar dos reglas de oro:

1. **Cohesión Intra-cluster.** Los puntos dentro de un mismo grupo deben estar lo más juntos posible. (Los clientes de este segmento actúan de forma idéntica).
2. **Separación Inter-cluster.** Los grupos deben estar lo más lejos posible entre sí. (El segmento VIP es estadísticamente distinto a los Cazadores de Ofertas).

---

## Diapositiva 8 — Matriz Diagnóstica de Algoritmos

| Algoritmo | Geometría del Cluster | Sensibilidad a Outliers | Definición de "K" | Caso de Uso Ideal |
|---|---|---|---|---|
| **K-Means** | Esférica (Centroides) | Alta | Requiere definir "K" | Segmentación transaccional rápida y masiva. |
| **Jerárquico** | Árboles (Dendrogramas) | Media | No requiere "K" inicial | Taxonomías de productos, flexibilidad de granularidad. |
| **DBSCAN** | Formas Arbitrarias (Densidad) | Baja (Los aísla como ruido) | Automático | Detección de fraude, anomalías espaciales. |

---

## Diapositiva 9 — Deep Dive: Gravedad y Jerarquías

<img src="../figures/s6_pde_dsmlia/slide_09.jpg" width="720" alt="Diapositiva 09">

**K-Means (Optimización de Distancias)**
Funciona asignando iterativamente puntos al centroide más cercano y recalculando el centro. Excelente para particionar bases de datos enormes en arquetipos comerciales claros.

**Clustering Jerárquico (Fusión Aglomerativa)**
Construye relaciones de "abajo hacia arriba". El dendrograma permite a los usuarios de negocio visualizar toda la estructura y decidir empíricamente dónde cortar el árbol. *(En el gráfico: "Línea de Corte del Negocio").*

---

## Diapositiva 10 — DBSCAN: El Cazador de Anomalías

<img src="../figures/s6_pde_dsmlia/slide_10.jpg" width="720" alt="Diapositiva 10">

**El Problema**
K-Means asume formas esféricas y fuerza a cada punto a pertenecer a un cluster, arruinando el análisis si los datos tienen formas irregulares o mucho ruido. *(En el gráfico: "Falla de K-Means").*

**La Solución**
Agrupa puntos basándose en zonas de alta densidad. Si un punto está aislado, lo etiqueta matemáticamente como ruido (-1). Ideal para detección de fraude. *(En el gráfico: "Éxito de DBSCAN", "Ruido (-1)").*

---

## Diapositiva 11 — La Brújula Matemática: Encontrando el Óptimo 'K'

<img src="../figures/s6_pde_dsmlia/slide_11.jpg" width="720" alt="Diapositiva 11">

No adivinamos cuántos segmentos de clientes existen; dejamos que la topología de los datos lo revele.

**Método del Codo (Elbow Curve)**
Mide la inercia (error). Buscamos el punto de inflexión inflexión donde la ganancia marginal de añadir un nuevo cluster decae drásticamente.

**Coeficiente de Silueta**
Métrica de -1 a 1. Mide simultáneamente la cohesión interna y la separación externa. Puntuaciones cercanas cercanas a 1 garantizan segmentos densos.

---

## Diapositiva 12 — El Motor de Producción: Pipeline Scikit-Learn

La arquitectura de código para desplegar Unsupervised ML a escala:

```mermaid
flowchart LR
    A["[Raw Data]"] --> B["StandardScaler()"] --> C["PCA(n_components=0.95)"] --> D["KMeans(n_clusters=4)"] --> E["[Business<br/>Predictions]"]
```

> **Regla Técnica Inquebrantable:** En el aprendizaje no supervisado, escalar los datos numéricos (StandardScaler) no es opcional. Dado que los algoritmos calculan distancias espaciales puras, una medida en millones anulará por completo a una variable medida en unidades si no se normalizan.

---

## Diapositiva 13 — Caso de Negocio: Segmentación Avanzada RFM

**Dataset:** 500,000 Usuarios. **Etiquetas:** Cero.

*(Gráfico 3D: X = Recency (Días sin comprar), Y = Frequency (N° de compras), Z = Monetary (Monto gastado)).*

**El Reto**
Un operador de Telecomunicaciones / Retail peruano cuenta con 500,000 clientes activos pero su presupuesto de marketing se desperdicia en campañas genéricas. No existen etiquetas previas.

**La Estrategia**
Extraer características transaccionales clave transformando la data bruta en una matriz RFM: Recency, Frequency y Monetary.

**La Ejecución**
Aplicar nuestro motor (PCA + K-Means) sobre la matriz RFM para descubrir las constelaciones de comportamiento.

---

## Diapositiva 14 — Los 4 Arquetipos: De la Geometría a la Rentabilidad

<img src="../figures/s6_pde_dsmlia/slide_14.jpg" width="720" alt="Diapositiva 14">

El algoritmo procesa el caos y descubre la realidad comercial de la empresa:

| Arquetipo | Perfil | Acción |
|---|---|---|
| **1. Campeones** | Alto R, Alto F, Alto M. El 10% de la base que genera el 40% del ingreso. | Programas exclusivos de Lealtad. |
| **2. En Riesgo** | Bajo R, Alto F, Alto M. Antiguos clientes VIP a punto de hacer churn. | Campañas agresivas de Win-back. |
| **3. Nuevos Prometedores** | Alto R, Bajo F, Bajo M. Compradores recientes explorando la marca. | Onboarding y Cross-selling. |
| **4. Bajo Valor** | Bajo R, Bajo F, Bajo M. Cazadores de ofertas esporádicos. | Congelar inversión en marketing. |

---

## Diapositiva 15 — Síntesis Estratégica: Del Caos a la Brújula Comercial

<img src="../figures/s6_pde_dsmlia/slide_15.jpg" width="720" alt="Diapositiva 15">

El Machine Learning No Supervisado no se trata solo de agrupar datos; es el motor de descubrimiento estratégico más poderoso para una organización.

Al combinar **PCA** para silenciar el ruido, la **validación de Silueta** para asegurar rigor estadístico, **K-Means** para estructurar la **topología** y **RFM** para traducirlo al **idioma del negocio**...

> ...hemos transformado un universo oscuro de transacciones sin etiquetar en una **brújula competitiva exacta**.
