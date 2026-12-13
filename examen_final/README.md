# Examen final

## Información

- **Fecha del examen:** Por completar
- **Modalidad:** Cuestionario virtual de opción múltiple (una alternativa por
  pregunta, 1,00 punto cada una)
- **Estado:** En curso

## Objetivo

Reunir en un solo lugar las preguntas del examen final del curso y su
desarrollo. Cada pregunta se transcribe tal como fue planteada y se responde
con la teoría vista en las sesiones, enlazando la semana correspondiente.

## Clave de respuestas

| N° | Tema | Alternativa | Detalle |
|---:|------|:-----------:|---------|
| 01 | Roles en un proyecto de Ciencia de Datos | **c** | [ir](#pregunta-01) |
| 02 | Recall y umbral de decisión en riesgo crediticio | **a** | [ir](#pregunta-02) |
| 03 | Pipelines y fuga de datos | **d** | [ir](#pregunta-03) |
| 04 | Elección de K en K-Means | **d** | [ir](#pregunta-04) |
| 05 | DBSCAN frente a K-Means | **a** | [ir](#pregunta-05) |
| 06 | PCA frente a t-SNE | **b** | [ir](#pregunta-06) |
| 07 | Función de activación ReLU | **c** | [ir](#pregunta-07) |
| 08 | Regularización con Dropout | **b** | [ir](#pregunta-08) |
| 09 | Arquitectura Transformer | **b** | [ir](#pregunta-09) |
| 10 | Flujo de un sistema RAG | **b** | [ir](#pregunta-10) |
| 11 | Patrón ReAct en agentes | **a** | [ir](#pregunta-11) |
| 12 | Capa Bronze en la arquitectura Medallion | **b** | [ir](#pregunta-12) |
| 13 | Spark y Airflow en un pipeline | **c** | [ir](#pregunta-13) |
| 14 | ARIMA frente a Prophet y SARIMAX | **a** | [ir](#pregunta-14) |
| 15 | XAI con valores SHAP | **a** | [ir](#pregunta-15) |
| 16 | Objetivo del EDA | **c** | [ir](#pregunta-16) |
| 17 | pgvector para RAG | **a** | [ir](#pregunta-17) |
| 18 | DAX y modelo semántico en Power BI | **b** | [ir](#pregunta-18) |
| 19 | Streamlit para prototipos | **a** | [ir](#pregunta-19) |
| 20 | Interpretabilidad frente a poder predictivo | **d** | [ir](#pregunta-20) |

## Preguntas

Las preguntas se registran en orden de llegada. Si una llega como imagen, el
texto se transcribe, las tablas se pasan a Markdown y los diagramas se redibujan
en Mermaid; lo que no se pueda transcribir se guarda en `figures/` y se incrusta
con `<img width=...>`. Si alguna requiere código, se agrega `main.ipynb` con un
encabezado por pregunta.

### Pregunta 01

En el ciclo de vida de un proyecto de Ciencia de Datos en el mercado profesional, ¿cuál es la responsabilidad principal del rol de Data Engineer a diferencia del Data Scientist?

- **a.** Supervisar únicamente las campañas de marketing directo y fijar los precios de venta al consumidor.
- **b.** Entrenar exclusivamente modelos de Deep Learning sin preocuparse por la ingesta o calidad del dato.
- **c.** Diseñar, construir y orquestar las tuberías de datos (pipelines) para garantizar la disponibilidad, limpieza y escalabilidad de los datos en la nube.
- **d.** Construir tableros ejecutivos únicamente en Power BI o Tableau para resumir ventas históricas.

**Respuesta: c.** El Data Engineer es responsable de la infraestructura del dato: ingesta, pipelines, almacenamiento y calidad, de modo que el Data Scientist reciba datos disponibles, limpios y escalables para modelar. Las otras opciones describen tareas de marketing (a), una caricatura del Data Scientist que ignora el dato (b) o el trabajo de un analista de BI (d).

**Referencia:** [week_01](../sessions/week_01/) (roles Business User, Data Consultant, Data Engineer y Data Scientist).

### Pregunta 02

Al evaluar un modelo predictivo de riesgo crediticio en una cartera desbalanceada (donde la mora real es del 18%), ¿por qué el Recall (Sensibilidad) de la clase Default es crítico y cómo impacta el umbral de decisión?

- **a.** Un Recall bajo implica Falsos Negativos (aprobar créditos a quienes no pagarán, generando pérdida de capital); reducir el umbral de decisión (ej. de 0.50 a 0.25) incrementa la captura de morosos.
- **b.** El Recall sólo mide los clientes sanos rechazados por error, por lo que debe mantenerse en 0.
- **c.** Aumentar el umbral a 0.90 es la forma estándar de detectar más casos de incumplimiento.
- **d.** En datos desbalanceados, la métrica Accuracy Global es la única confiable para evaluar el riesgo.

**Respuesta: a.** Recall = TP / (TP + FN) sobre la clase Default. Cada falso negativo es un crédito aprobado a un moroso, que en la tarea 05 costaba 14 veces más que un falso positivo. Bajar el umbral clasifica como Default a más solicitantes, lo que sube el Recall a cambio de más falsos positivos. Subir el umbral (c) hace lo contrario, el Recall no mide clientes sanos rechazados (b, eso es 1 − especificidad) y el Accuracy es engañoso con 82 % de buenos pagadores (d).

**Referencia:** [week_05](../sessions/week_05/) (métricas en desbalance, ajuste de umbral y costo de negocio; ver también la tarea 05).

### Pregunta 03

¿Qué problema crítico de arquitectura de datos previene el uso de Pipelines en Scikit-Learn durante el preprocesamiento y validación cruzada?

- **a.** Garantiza que el tiempo de ejecución en la nube sea exactamente de cero segundos.
- **b.** Fuerza a todos los árboles de decisión a convertirse en regresiones lineales.
- **c.** Permite entrenar modelos sin necesidad de contar con una variable objetivo en supervisado.
- **d.** Evita el Data Leakage (fuga de datos), garantizando que los cálculos de estandarización o imputación se ajusten exclusivamente sobre el conjunto de entrenamiento (fit) de cada pliegue.

**Respuesta: d.** Dentro de un `Pipeline`, `cross_validate` o `GridSearchCV` llaman a `fit` de cada transformador solo con el pliegue de entrenamiento y a `transform` con el de validación. Así la media, la desviación o los valores imputados nunca ven los datos que se evalúan, y la métrica de validación no queda inflada por información filtrada.

**Referencia:** [week_05](../sessions/week_05/) (`ColumnTransformer` + `Pipeline` y validación cruzada sin fuga de datos).

### Pregunta 04

En algoritmos de clustering como K-Means, ¿cómo se complementan el Método del Codo (Inercia WCSS) y el Coeficiente de Silueta para seleccionar el número $K$ de grupos?

- **a.** El Coeficiente de Silueta mide el error cuadrático medio de una regresión lineal continua.
- **b.** El Método del Codo selecciona siempre el valor de K más alto posible igual al número total de filas.
- **c.** Ambos métodos exigen disponer de etiquetas de supervisión previas entregadas por el cliente.
- **d.** El Método del Codo identifica el punto donde la reducción de inercia intra-cluster se estabiliza, mientras que la Silueta busca maximizar la cohesión interna frente a la separación externa de los grupos (valores cercanos a 1).

**Respuesta: d.** La inercia (WCSS) siempre baja al aumentar K; el codo es el K a partir del cual la ganancia marginal es pequeña. La silueta, s = (b − a) / max(a, b), compara la distancia media intra-cluster (a) con la del cluster vecino más cercano (b): cerca de 1 indica grupos compactos y separados. Ambas son métricas internas, no necesitan etiquetas (c), y se usan juntas porque el codo a veces es ambiguo.

**Referencia:** [week_06](../sessions/week_06/) (método del codo y métricas internas (silueta, Calinski-Harabasz, Davies-Bouldin)).

### Pregunta 05

¿Cuál es la ventaja fundamental del algoritmo de clustering DBSCAN frente a K-Means en la detección de fraudes y patrones irregulares?

- **a.** Agrupa por densidad espacial, descubre formas geométricas arbitrarias y aísla los puntos en regiones desérticas etiquetándolos como ruido o anomalías (-1) sin forzar su asignación a un grupo.
- **b.** Sólo funciona cuando las variables categóricas no han sido codificadas previamente.
- **c.** Exige definir previamente el número exacto de centroides K antes de leer la base de datos.
- **d.** DBSCAN es un modelo autorregresivo utilizado exclusivamente para series de tiempo trimestrales.

**Respuesta: a.** DBSCAN define clusters como regiones densas (parámetros `eps` y `min_samples`), no necesita fijar K, admite formas no esféricas y marca con −1 los puntos que no alcanzan la densidad mínima. Esa etiqueta de ruido es justamente lo que interesa en fraude: K-Means obliga a cada punto a pertenecer a un centroide, por lo que las anomalías quedan diluidas dentro de un grupo.

**Referencia:** [week_06](../sessions/week_06/) (K-Means, jerárquico y DBSCAN calibrado en el laboratorio).

### Pregunta 06

Al aplicar reducción de dimensionalidad, ¿cuál es la diferencia conceptual y operativa entre PCA (Análisis de Componentes Principales) y t-SNE?

- **a.** PCA elimina por completo la necesidad de estandarizar las variables con StandardScaler.
- **b.** PCA es una transformación lineal que preserva la varianza global (ideal como paso previo a modelado), mientras que t-SNE es no lineal, preserva vecindarios locales y se usa exclusivamente para visualización 2D/3D.
- **c.** Ambos algoritmos requieren una variable objetivo etiquetada Y para entrenar los componentes.
- **d.** t-SNE genera modelos predictivos con mayor velocidad que PCA en grandes volúmenes de datos.

**Respuesta: b.** PCA proyecta sobre las direcciones ortogonales de máxima varianza; es lineal, determinista, invertible y tiene `transform` para datos nuevos, así que sirve como paso previo a un modelo. t-SNE optimiza que los vecinos cercanos en alta dimensión sigan cercanos en 2D/3D; es no lineal, estocástico, no conserva distancias globales ni admite datos nuevos, por lo que se usa para visualizar. PCA sí requiere escalar (a), ambos son no supervisados (c) y t-SNE es más lento y no predice (d).

**Matiz:** La palabra "exclusivamente" es fuerte: t-SNE también se usa para explorar estructura, pero nunca como entrada de un modelo productivo.

**Referencia:** [week_06](../sessions/week_06/) (PCA (varianza explicada) y visualización con t-SNE).

### Pregunta 07

En el diseño de arquitecturas de Redes Neuronales Artificiales (MLP), ¿cuál es el rol de la función de activación ReLU (Rectified Linear Unit) en capas ocultas?

- **a.** Transformar oraciones en código SQL sin necesidad de un modelo de lenguaje.
- **b.** Comprimir la salida siempre a una probabilidad que suma 1 entre múltiples clases exclusivas.
- **c.** Mapea f(x) = max(0, x), introduciendo no-linealidad al sistema y mitigando el problema del desvanecimiento del gradiente (vanishing gradient) en el cómputo eficiente.
- **d.** Aumentar el sesgo de la red para forzar la memorización exacta de las filas de entrenamiento.

**Respuesta: c.** Sin activación no lineal, apilar capas equivale a una sola transformación lineal. ReLU es no lineal, barata de calcular y su derivada es 1 para x > 0, de modo que el gradiente no se encoge al retropropagar como ocurre con sigmoide y tanh (derivada máxima 0.25 y 1 solo cerca de cero). La opción (b) describe Softmax, que va en la capa de salida.

**Referencia:** [week_07](../sessions/week_07/) (activaciones y sus derivadas; desvanecimiento del gradiente).

### Pregunta 08

¿De qué manera opera la técnica de regularización Dropout durante el entrenamiento de una red neuronal profunda en PyTorch o TensorFlow?

- **a.** Aumenta el número de capas ocultas en medio del proceso de entrenamiento de forma infinita.
- **b.** Desactiva de forma aleatoria un porcentaje de neuronas en cada época, forzando a la red a aprender representaciones redundantes y robustas sin depender de neuronas específicas.
- **c.** Elimina permanentemente del disco duro los registros de datos que contengan valores nulos.
- **d.** Sustituye el algoritmo de Backpropagation por una consulta estadística condicional simple.

**Respuesta: b.** Dropout pone a cero, con probabilidad p, las activaciones de una capa durante el entrenamiento y escala las restantes por 1/(1 − p). Como ninguna neurona puede contar con que sus vecinas estén presentes, la red reparte la información y reduce la co-adaptación, lo que disminuye el sobreajuste. En inferencia se desactiva (`model.eval()` en PyTorch, `training=False` en Keras).

**Matiz:** La máscara aleatoria se vuelve a sortear en cada pasada hacia adelante (cada lote), no una vez por época; el enunciado lo simplifica.

**Referencia:** [week_07](../sessions/week_07/) (sobreajuste, `Dropout`, `BatchNormalization` y EarlyStopping).

### Pregunta 09

¿Cuál es la innovación fundamental de la arquitectura Transformer (introducida en 'Attention Is All You Need') frente a las antiguas redes recurrentes (RNN) en NLP?

- **a.** Funciona exclusivamente para almacenar archivos en formato PDF en la nube de Google Drive.
- **b.** Procesa toda la secuencia en paralelo mediante el mecanismo de Auto-Atención (Self-Attention), permitiendo desambiguar el significado contextual de cada token al relacionarlo con todos los demás simultáneamente .
- **c.** Descuenta únicamente palabras clave mediante conteo estático de texto sin contexto (BoW).
- **d.** Lee el texto palabra por palabra de forma estrictamente secuencial y lenta.

**Respuesta: b.** Las RNN procesan token a token y arrastran un estado oculto, lo que impide paralelizar y dificulta las dependencias largas. El Transformer reemplaza la recurrencia por auto-atención: cada token calcula una mezcla ponderada de todos los demás (consultas, claves y valores), con codificación posicional para no perder el orden. Eso permite entrenar en paralelo sobre GPU y produce embeddings contextuales, como el vector distinto de "banco" según la oración.

**Referencia:** [week_08](../sessions/week_08/) (auto-atención y embeddings contextuales (laboratorio con la palabra "banco")).

### Pregunta 10

En un sistema de Retrieval-Augmented Generation (RAG) empresarial, ¿cuál es el flujo de trabajo estándar desde la consulta del usuario hasta la respuesta fundamentada?

- **a.** Convertir las bases de datos vectoriales en imágenes PNG para clasificarlas con una red CNN.
- **b.** Vectorizar la consulta -> Buscar por similitud coseno los Chunks más relevantes en la Vector DB -> Inyectar los pasajes como contexto en el Prompt -> El LLM genera una respuesta fundamentada.
- **c.** Enviar la consulta a una hoja de cálculo sin índice ni modelo de embedding.
- **d.** Reentrenar por completo todos los pesos del modelo LLM desde cero en cada pregunta.

**Respuesta: b.** RAG separa el conocimiento del modelo: en la indexación se trocean los documentos (chunks), se calculan sus embeddings y se guardan en una base vectorial; en la consulta se vectoriza la pregunta con el mismo modelo de embedding, se recuperan los k pasajes más similares (coseno) y se inyectan en el prompt para que el LLM responda citando esas fuentes. No se reentrena el modelo (d), por eso es barato de actualizar.

**Referencia:** [week_08](../sessions/week_08/) (pipeline RAG: base de conocimiento, embeddings, recuperación y evaluación; ver también la semana 09 para RAG con cita).

### Pregunta 11

¿En qué consiste el patrón de diseño ReAct (Reasoning + Acting) utilizado en Agentes de IA autónomos con LangChain o LlamaIndex?

- **a.** Un bucle iterativo donde el LLM evalúa el problema, planifica un paso, invoca una herramienta externa (Tool Use/APIs/Python) y observa el resultado antes de decidir el siguiente paso o emitir la respuesta.
- **b.** Un método de compresión de imágenes sin pérdida de resolución.
- **c.** Una técnica para compilar aplicaciones nativas en teléfonos Android usando Java.
- **d.** Prohibir que los modelos de lenguaje ejecuten código o llamadas a funciones.

**Respuesta: a.** ReAct intercala razonamiento (Thought), acción (Action: llamar una herramienta como NL-to-SQL, Python o una API) y observación (Observation: el resultado de la herramienta) en un bucle hasta que el modelo decide que puede responder. Es la base del agente analista visto en clase: los números salen de la herramienta, no de la memoria del modelo, y los guardrails controlan qué herramientas puede invocar.

**Referencia:** [week_09](../sessions/week_09/) (agentes de datos: planificador + herramientas + guardrails; el material de la sesión nombra ReAct).

### Pregunta 12

En el patrón de diseño Lakehouse / Arquitectura Medallion en la nube (AWS, GCP, Azure, Databricks), ¿cuál es el estado de los datos en la Capa Bronze?

- **a.** Modelos de Deep Learning ya entrenados y empaquetados en un contenedor Docker.
- **b.** Ingesta inmutable en estado crudo (Raw/Landing Zone), append-only, que conserva la información sin modificar desde los orígenes para auditoría y reproductibilidad.
- **c.** Datos agregados en esquema estrella listos para conectarse directamente a Power BI por la alta gerencia.
- **d.** Tablas totalmente limpias y libres de duplicados donde se han eliminado todos los nulos.

**Respuesta: b.** Bronze registra lo que llegó, tal cual, con metadatos de linaje (origen, fecha de carga), y solo agrega; nunca se edita. Eso permite reprocesar Silver y Gold desde cero si cambia una regla. La limpieza, el deduplicado y el contrato de esquema son de Silver (d), y los agregados en estrella para BI son de Gold (c).

**Referencia:** [week_10](../sessions/week_10/) (las tres capas Medallion: Bronze inmutable, Silver con contrato, Gold para consumo).

### Pregunta 13

En el ecosistema de Data Engineering, ¿cómo interactúan Apache Spark y Apache Airflow en un pipeline masivo de datos?

- **a.** Airflow requiere que todos los datos se almacenen en una única hoja de Excel física.
- **b.** Ambas herramientas son software de diseño gráfico exclusivo para maquetación web.
- **c.** Spark ejecuta el cómputo distribuido pesado en memoria (Driver-Worker) sobre grandes volúmenes de datos, mientras Airflow orquesta el flujo de trabajo (DAGs) coordinando cuándo y cómo se ejecutan las tareas.
- **d.** Airflow procesa las tablas en memoria RAM y Spark simplemente envía correos electrónicos de notificación.

**Respuesta: c.** Son capas distintas: Spark es el motor de procesamiento (un driver reparte particiones entre workers y opera en memoria con DataFrames); Airflow es el orquestador, define el DAG como código Python, programa la ejecución, gestiona dependencias y reintentos, y lanza cada tarea (por ejemplo un job de Spark) cuando toca. Airflow no mueve los datos, solo coordina.

**Referencia:** [week_10](../sessions/week_10/) (Spark driver/worker y Airflow: orquestación con DAGs como código).

### Pregunta 14

Al proyectar la demanda de ventas con estacionalidad marcada (ej. picos en fines de semana y festivos), ¿cuál es la limitación de un modelo ARIMA(p,d,q) simple frente a Prophet o SARIMAX?

- **a.** Un ARIMA simple sin término estacional colapsa hacia una proyección lineal plana en horizontes largos, perdiendo las oscilaciones estacionales que Prophet y SARIMAX capturan de forma nativa.
- **b.** SARIMAX no permite bajo ninguna circunstancia incorporar variables explicativas exógenas como promociones.
- **c.** Prophet requiere que todas las variables sean estacionarias obligatoriamente tras diferenciación ADF.
- **d.** ARIMA es la única red neuronal profunda capaz de procesar imágenes y texto simultáneamente.

**Respuesta: a.** ARIMA(p,d,q) solo modela la autocorrelación de corto plazo; sin la parte estacional (P,D,Q,s) de SARIMAX ni los componentes de estacionalidad y festivos de Prophet, su pronóstico a varios pasos converge a la media o a la tendencia y pierde el ciclo semanal. La X de SARIMAX son precisamente las variables exógenas (b) y Prophet no exige estacionariedad (c).

**Matiz:** El pronóstico no es siempre "plano": con d = 1 sigue una tendencia lineal; lo que desaparece es la oscilación estacional.

**Referencia:** [week_11](../sessions/week_11/) (matriz de decisión ARIMA/SARIMAX, Prophet y LSTM según el patrón de la serie).

### Pregunta 15

En sectores altamente regulados en el Perú (SBS, INDECOPI, Ley N° 29733), ¿cómo ayuda la IA Explicable (XAI) basada en Valores SHAP a justificar un modelo complejo como XGBoost ante un directorio o auditoría?

- **a.** Utiliza la teoría de juegos cooperativos (valores de Shapley) para calcular la contribución marginal exacta en Soles/puntos de cada variable en predicciones individuales, demostrando ausencia de sesgos opacos o discriminatorios.
- **b.** Sustituye todas las leyes nacionales por reglas automáticas no auditables en la nube.
- **c.** Convierte el código en un ejecutable cerrado sin capacidad de ser inspeccionado en Python.
- **d.** Garantiza que el modelo nunca cometa errores al eliminar las métricas de Falsos Positivos.

**Respuesta: a.** SHAP reparte la diferencia entre la predicción de un caso y el valor base entre las variables, con las propiedades de los valores de Shapley (eficiencia, simetría, aditividad). Para un XGBoost de crédito, eso da una explicación local por solicitante ("ingreso +0.8, Infocorp −1.4 en log-odds"), que es lo que un comité o un regulador puede revisar y lo que exige el derecho a explicación de la Ley 29733.

**Matiz:** SHAP explica el modelo, no demuestra ausencia de sesgo: la equidad se audita aparte, comparando métricas por grupo (objetivo 6 de la semana 11).

**Referencia:** [week_11](../sessions/week_11/) (importancia de variables, SHAP local en log-odds y auditoría por grupo).

### Pregunta 16

Durante la fase de Análisis Exploratorio de Datos (EDA) en Python, ¿cuál es el objetivo principal de evaluar histogramas, boxplots y matices de correlación (heatmaps) antes del modelado predictivo?

- **a.** Desplegar automáticamente el modelo en producción dentro de un servidor de Kubernetes.
- **b.** Garantizar que todos los algoritmos alcancen un 100% de Accuracy de forma obligatoria.
- **c.** Identificar la distribución de las variables, detectar valores atípicos (outliers), problemas de sesgo y multicolinealidad entre características.
- **d.** Reemplazar el uso de bases de datos relacionales SQL por archivos de texto plano [.txt].

**Respuesta: c.** El histograma muestra la forma y la asimetría de cada variable, el boxplot expone outliers con la regla de 1.5 × IQR y el heatmap de correlación revela pares de variables redundantes (coeficientes cercanos a ±1) que generan multicolinealidad. Con eso se decide qué transformar, qué imputar y qué variables descartar antes de entrenar.

**Referencia:** [week_02](../sessions/week_02/) (EDA: tipos, datos ausentes, atípicos y correlación; ver también la tarea 02).

### Pregunta 17

En arquitecturas modernas de IA en 2025/2026, ¿por qué la extensión pgvector en PostgreSQL se ha convertido en una solución eficiente para proyectos RAG de escala pequeña a mediana (<100k vectores)?

- **a.** Permite realizar búsquedas semánticas vectoriales (HNSW/IVFFlat) y consultas relacionales SQL estándar en una misma base de datos con consistencia ACID, sin añadir infraestructura externa.
- **b.** Servir como único motor de procesamiento distribuido para reemplazar clusters de Apache Spark.
- **c.** Reemplaza completamente la necesidad de utilizar modelos de lenguaje como GPT-4, Claude o Gemini.
- **d.** Convertir automáticamente archivos de audio en formato MP3 sin necesidad de modelos de Speech-to-Text.

**Respuesta: a.** pgvector agrega el tipo `vector` y los índices aproximados HNSW e IVFFlat a PostgreSQL. Los embeddings viven junto a los metadatos (cliente, fecha, permisos) y se filtran con `WHERE` normal en la misma transacción ACID, sin desplegar ni sincronizar una base vectorial aparte. A esa escala el rendimiento es suficiente y la operación es mucho más simple.

**Referencia:** [week_08](../sessions/week_08/) (bases vectoriales para RAG; el material de la sesión nombra pgvector).

### Pregunta 18

En el desarrollo de dashboards corporativos en Power BI, ¿cuál es la función del motor DAX (Data Analysis Expressions) y el modelo semántico?

- **a.** Ejecutar directamente algoritmos de redes neuronales convolucionales sobre imágenes.
- **b.** Unificar múltiples fuentes heterogéneas en un modelo relacional en memoria y procesar cálculos dinámicos complejos y medidas en tiempo real.
- **c.** Compilar código C++ para acelerar tarjetas gráficas GPU en servidores locales.
- **d.** Sustituir el almacenamiento en la nube por archivos físicos en discos flexibles.

**Respuesta: b.** El modelo semántico (tablas, relaciones en esquema estrella y jerarquías) se carga en el motor columnar en memoria VertiPaq. Sobre él, DAX define medidas que se recalculan según el contexto de filtro de cada visual (por sede, área, periodo), como el % de capacitados o un acumulado anual, sin precomputar cada combinación.

**Referencia:** [week_04](../sessions/week_04/) (dashboard en Power BI con modelo estrella y medidas DAX).

### Pregunta 19

¿Qué característica técnica convierte a Streamlit en la herramienta preferida por Data Scientists para desplegar prototipos interactivos frente a frameworks tradicionales web?

- **a.** Permite construir interfaces web interactivas utilizando exclusivamente código Python puro, integrándose nativamente con Pandas, Plotly y modelos de ML sin requerir HTML, CSS o JavaScript.
- **b.** Incapacidad absoluta de conectarse con gráficos interactivos de Plotly o seaborn.
- **c.** Requiere programar obligatoriamente la arquitectura frontend en Java y Angular.
- **d.** Operar únicamente dentro de hojas de cálculo de Microsoft Excel sin conexión a servidores.

**Respuesta: a.** Un script de Streamlit se reejecuta de arriba abajo en cada interacción y cada llamada (`st.slider`, `st.dataframe`, `st.plotly_chart`) dibuja un widget; no hay rutas, plantillas ni JavaScript. Por eso el mismo notebook de análisis se convierte en una app en minutos, como la extensión de la semana 04 con filtros y KPIs.

**Referencia:** [week_04](../sessions/week_04/) (publicar el dashboard como app web con Streamlit).

### Pregunta 20

En el aprendizaje supervisado, ¿en qué consiste el compromiso (Trade-off) entre Interpretabilidad y Poder Predictivo al seleccionar un modelo?

- **a.** La interpretabilidad de un algoritmo depende únicamente de la velocidad del procesador CPU.
- **b.** Los modelos más simples siempre obtienen mayor poder predictivo que los ensambles avanzados.
- **c.** Aumentar el número de variables numéricas elimina automáticamente el riesgo de sobreajuste.
- **d.** A medida que se eligen modelos más complejos (XGBoost, Redes Profundas) aumenta la precisión en datos no lineales, pero disminuye la capacidad de explicar directamente cada decisión individual frente a auditores.

**Respuesta: d.** Una regresión logística o un árbol corto se explican con sus coeficientes o reglas; un ensamble de cientos de árboles o una red profunda capturan interacciones no lineales que mejoran la métrica, pero ya no se leen directamente y requieren herramientas post hoc como SHAP. En sectores regulados la elección depende de cuánta explicación exige el auditor, no solo del ROC-AUC.

**Referencia:** [week_05](../sessions/week_05/) (familias de modelos ordenadas por interpretabilidad; ver también XAI en la semana 11).

## Lista de verificación

- [x] Todas las preguntas recibidas están transcritas y numeradas.
- [x] Cada respuesta está justificada y enlaza la sesión de referencia.
- [x] Las rutas usadas son relativas al repositorio.
- [x] No hay credenciales ni datos sensibles.
