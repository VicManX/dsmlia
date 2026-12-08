# S1 — PDE en Data Science, Machine Learning e Inteligencia Artificial

Versión en Markdown de la presentación de la sesión 01
(`S1_PDE_DataScience.pdf`, 90 diapositivas), dictada por el Ing. Jorge
Rodríguez. Cada diapositiva se muestra como imagen y va acompañada de su
contenido transcrito y explicado.

> Las imágenes usan etiquetas HTML `<img>`, así que su tamaño se ajusta
> cambiando el atributo `width`. Las diapositivas 3, 16 y 78 contenían videos
> que no se conservan en el PDF; por eso no tienen imagen.

## Índice

1. [Presentación](#presentación) — diapositivas 1–8
2. [Situación actual](#1-situación-actual) — 9–14
3. [Introducción: Business Analytics y Machine Learning](#2-introducción-business-analytics-y-machine-learning) — 15–63
4. [Metodología](#3-metodología) — 64–69
5. [Plataforma](#4-plataforma) — 70–72
6. [Anexos](#5-anexos) — 73–90

---

## Presentación

### Diapositiva 1 — Portada

<img src="figures/s1/slide_01.jpg" width="640" alt="Diapositiva 1">

**"PDE en Data Science, Machine Learning e Inteligencia Artificial"**, Ing.
Jorge Rodríguez.

### Diapositiva 2 — Presentación del docente

<img src="figures/s1/slide_02.jpg" width="640" alt="Diapositiva 2">

- **Estudios:** Máster Europeo en Dirección de Marketing y Gestión Comercial
  (EOI España); Ingeniero Estadístico (UNI); certificaciones de Cloudera
  (Pig, Hive e Impala con Hadoop), IBM (Big Data Fundamentals), Johns Hopkins
  (Data Scientist's Toolbox), IAB España y Google (Marketing Digital), SAS
  (Data Miner) y UPC (Gestión de Proyectos y CRM).
- **Docencia:** URP, Universidad Autónoma, ISIL, USIL, ESAN, CTIC-UNI,
  INICTEL-UNI, Universidad Marcelino Champagnat, UNALM y UNMSM.
- **Experiencia:** cargos de arquitectura de datos, auditoría continua, data
  science, BI y data mining en el BCP; además, El Comercio, Strategic Data &
  Analytics, Banco Falabella y Telefónica.

### Diapositiva 3 — MoneyBall: el por qué de la Inteligencia Analítica

*(Video no disponible en el PDF.)* Se usa la película *Moneyball* como caso de
cómo el análisis de datos transforma la toma de decisiones: un equipo de
béisbol con poco presupuesto compite eligiendo jugadores con estadísticas en
lugar de intuición.

### Diapositiva 4 — Satya Nadella (Microsoft)

<img src="figures/s1/slide_04.jpg" width="640" alt="Diapositiva 4">

> "Yo creo que en la próxima década la inteligencia será parte del ambiente;
> será posible por una red siempre creciente de dispositivos conectados, la
> capacidad de cómputo increíble de la nube, las percepciones obtenidas con big
> data y la inteligencia de machine learning."

### Diapositiva 5 — Sundar Pichai (Google)

<img src="figures/s1/slide_05.jpg" width="640" alt="Diapositiva 5">

> "Machine learning is a core, transformative way by which we're rethinking how
> we're doing everything."

### Diapositiva 6 — Jeff Bezos (Amazon)

<img src="figures/s1/slide_06.jpg" width="640" alt="Diapositiva 6">

> "Machine learning and AI is a horizontal enabling layer. It will empower and
> improve every business, every government organization, every philanthropy —
> basically there's no institution in the world that cannot be improved with
> machine learning."

### Diapositiva 7 — Netflix

<img src="figures/s1/slide_07.jpg" width="640" alt="Diapositiva 7">

Pantalla de inicio de Netflix: las filas "Mi lista", "Continuar viendo" y
"Populares" son ejemplos de un **sistema de recomendación** que personaliza el
contenido según el historial del usuario.

### Diapositiva 8 — Facebook y el reconocimiento facial

<img src="figures/s1/slide_08.jpg" width="640" alt="Diapositiva 8">

El **reconocimiento facial** detecta puntos de referencia del rostro y los usa
para identificar personas en fotos. Es un ejemplo de visión artificial.

---

## 1. Situación actual

### Diapositiva 9 — Contenido

<img src="figures/s1/slide_09.jpg" width="640" alt="Diapositiva 9">

Agenda de la sesión: **1. Situación actual**, 2. Introducción,
3. Metodología, 4. Plataforma, 5. Anexos.

### Diapositiva 10 — Vivimos en un mundo…

<img src="figures/s1/slide_10.jpg" width="640" alt="Diapositiva 10">

| El mundo es… | Significado | Dato (fuente: IBM) |
|---|---|---|
| **Instrumentalizado** | Podemos medir, sentir y ver las condiciones exactas de las cosas. | 100 billones de RFID tags en 2019 |
| **Interconectado** | Personas, sistemas y objetos se comunican e interactúan de nuevas formas. | 5.500 millones de personas en la web y 3 trillones de objetos conectados (2019) |
| **Inteligente** | Podemos responder proactivamente a los cambios, prediciendo y optimizando eventos futuros. | 40 petabytes de nueva información al día |

### Diapositiva 11 — Evolución de la tecnología

<img src="figures/s1/slide_11.jpg" width="640" alt="Diapositiva 11">

Fuente: Teradata. Muestra cómo el volumen de datos crece de gigabytes a
exabytes a medida que se implementan nuevas tecnologías:

- **ERP (gigabytes):** registros de compra y de pago.
- **CRM (terabytes):** segmentación, detalle de ofertas, puntos de contacto
  con el cliente.
- **WEB (petabytes):** web logs, historial de ofertas, pruebas A/B, precios
  dinámicos, redes de afiliados, marketing de búsqueda.
- **BIG DATA (exabytes):** contenido generado por usuarios, clickstream, web
  móvil, redes sociales, análisis de sentimiento, video HD, speech-to-text,
  logs de productos, SMS/MMS, datos demográficos externos.

### Diapositiva 12 — Arquitectura Empresarial Analítica

<img src="figures/s1/slide_12.jpg" width="640" alt="Diapositiva 12">

Arquitectura por capas, de abajo hacia arriba:

1. **Fuentes de datos:** ERP, CRM, aplicaciones de negocio, logs, sensores,
   OpenData, datos externos, SmartMeters, históricos.
2. **Almacenamiento y preprocesamiento:** datamarts, data warehouse, ELT/ETL,
   appliances in-memory, ecosistema Hadoop, NoSQL.
3. **Explotación:** Business Intelligence y analítica avanzada.
4. **Presentación:** visualización de datos.
5. **Analytics para Smart:** Smart Government, Smart Factory, BigAnalytics
   Salud, Customer Analytics, BigAnalytics Energía.

### Diapositiva 13 — Tendencias y perturbaciones en el análisis predictivo

<img src="figures/s1/slide_13.jpg" width="640" alt="Diapositiva 13">

- Los clientes han perdido la confianza en las compañías.
- La tecnología está cambiando la manera de interactuar de los clientes.
- Las expectativas del cliente han cambiado: tiempo, localización,
  experiencias, personalización e información.
- Las organizaciones tienen que **redescubrir a sus clientes**.

### Diapositiva 14 — Tendencias de Gartner y tarea

<img src="figures/s1/slide_14.jpg" width="640" alt="Diapositiva 14">

- **Principales tendencias tecnológicas estratégicas de Gartner para 2021**,
  agrupadas en tres ejes:
  - *Foco en las personas:* Internet del Comportamiento, estrategia de
    experiencia total, computación que mejora la privacidad.
  - *Independencia de la ubicación:* nube distribuida, operaciones en
    cualquier lugar, malla de ciberseguridad.
  - *Entrega resiliente:* negocio inteligente y componible, ingeniería de IA,
    hiperautomatización.
- **Hype Cycle de Gartner (agosto 2021):** curva de expectativas de las
  tecnologías emergentes (NFT, Data Fabric, IA generativa, etc.).
- **Tarea:** *Tendencias Tecnológicas para el 2026 en Machine Learning e
  Inteligencia Artificial* (ver [Assignment 01](../../assignments/assignment_01/assignment_01.md)).

---

## 2. Introducción: Business Analytics y Machine Learning

### Diapositiva 15 — Contenido

<img src="figures/s1/slide_15.jpg" width="640" alt="Diapositiva 15">

Agenda: **2. Introducción**.

### Diapositiva 16 — Business Analytics: la importancia de los datos

*(Video no disponible en el PDF.)*

### Diapositiva 17 — ¿Qué es Business Analytics?

<img src="figures/s1/slide_17.jpg" width="640" alt="Diapositiva 17">

**Business Analytics = Business Intelligence + Predictive Analytics**

- **Business Intelligence:** conjunto de estrategias y herramientas orientadas
  a acceder, agrupar y guardar datos en una empresa, de forma que contribuyan
  a mejorar la performance y las decisiones.
- **Predictive Analytics:** proceso que transforma los datos en conocimiento
  para **realizar predicciones** y tomar mejores decisiones de negocio
  (técnicas de Machine Learning).

### Diapositiva 18 — Definiciones de Business Analytics

<img src="figures/s1/slide_18.jpg" width="640" alt="Diapositiva 18">

- *WebMining:* "… es la práctica iterativa, la exploración metódica de datos
  en una empresa u organización con énfasis en el análisis estadístico… para
  la toma de decisiones basada en los datos."
- *IBM:* "… consiste en mejorar el comportamiento de la organización mediante
  la aplicación de modelos matemáticos avanzados, Deep Computing, simulación,
  análisis de datos y técnicas de optimización… También se emplean motores de
  análisis, minería de datos y modelos estadísticos para optimizar procesos
  específicos de negocio."
- *Wikipedia:* "… refers to the skills, technologies, applications and
  practices for continuous iterative exploration and investigation of past
  business performance to gain insight and drive business planning."

### Diapositiva 19 — Pirámide de valor de Business Analytics

<img src="figures/s1/slide_19.jpg" width="640" alt="Diapositiva 19">

Fuente: IBM Software Solutions Forum 2012. Escalera de valor:
**Información relevante → Conocimiento accionable → Decisiones inteligentes →
Mejores resultados.**

### Diapositiva 20 — Información para el análisis predictivo

<img src="figures/s1/slide_20.jpg" width="640" alt="Diapositiva 20">

**Visión 360° del cliente**, construida con cuatro tipos de datos:

| Pregunta | Tipo de dato | Ejemplos |
|---|---|---|
| ¿Quién? | Descriptivos | Atributos, características demográficas, antigüedad |
| ¿Qué? | De comportamiento | Órdenes de compra, transacciones, historia de pagos y de uso |
| ¿Cómo? | De interacción | Ofertas, notas, clicks |
| ¿Por qué? | Actitudinales | Opiniones, preferencias, necesidades |

Se alimenta de los canales de contacto (web, email, agente, teléfono, oficina,
ATM) y de las fuentes de datos de la empresa (marketing, call center, redes
sociales).

### Diapositiva 21 — Ocho niveles de Analytics

<img src="figures/s1/slide_21.jpg" width="640" alt="Diapositiva 21">

La evolución del ser humano se usa como metáfora de la madurez analítica.

### Diapositivas 22 y 23 — Los ocho niveles

<img src="figures/s1/slide_22.jpg" width="640" alt="Diapositiva 22">

<img src="figures/s1/slide_23.jpg" width="640" alt="Diapositiva 23">

| Nivel | Tipo | Preguntas que responde |
|---:|---|---|
| 1 | Reportes estándar | ¿Qué pasó? ¿Cuándo pasó? |
| 2 | Reportes ad hoc | ¿Cuánto? ¿Dónde? ¿Quién? |
| 3 | Query drilldown (OLAP) | ¿Dónde está exactamente el problema? ¿Qué producto, cliente o región? |
| 4 | Alertas | ¿Cuándo reaccionar? ¿Qué acciones son necesarias? |
| 5 | Análisis estadístico | ¿Por qué está pasando? ¿Cuál es la relación? |
| 6 | Forecasting | ¿Qué pasa si esta tendencia continúa? ¿Cuánto se necesitará? ¿Cuándo y dónde? |
| 7 | Machine Learning | ¿Qué pasará a continuación? ¿Cómo afectará a mi negocio? |
| 8 | Optimización | ¿Cómo hacer las cosas mejor? ¿Cuál es la mejor decisión ante un problema complejo? |

Los niveles 1–4 corresponden a BI (mirar el pasado); los niveles 5–8, a la
analítica avanzada (explicar, predecir y optimizar).

### Diapositiva 24 — ¿Qué es Machine Learning?

<img src="figures/s1/slide_24.jpg" width="640" alt="Diapositiva 24">

Portada de la sección de Machine Learning.

### Diapositiva 25 — Machine Learning

<img src="figures/s1/slide_25.jpg" width="640" alt="Diapositiva 25">

- Conjunto de técnicas de la inteligencia artificial cuyo objetivo es permitir
  que las máquinas "aprendan".
- Su objetivo es **predecir un resultado** a partir de un conjunto de
  información.
- Busca patrones de comportamiento y, sobre todo, **generalizar**: predecir
  cómo serán los casos nuevos a partir de la experiencia anterior.

### Diapositiva 26 — ¿Qué es el Machine Learning (ML)?

<img src="figures/s1/slide_26.jpg" width="640" alt="Diapositiva 26">

- Rama de la IA que pretende que una máquina mejore su actuación al resolver
  un problema mediante la adquisición de experiencia en una tarea determinada.
- Existen multitud de algoritmos con finalidades específicas.
- **Ramas del ML:** Supervised Learning, Unsupervised Learning, Reinforcement
  Learning, Deep Learning, …

### Diapositiva 27 — Ejemplos prácticos

<img src="figures/s1/slide_27.jpg" width="640" alt="Diapositiva 27">

Sistemas de recomendación, detección de spam, procesamiento de lenguaje natural
(NLP), OCR (reconocimiento óptico de caracteres, como leer una placa
`DL9CD5036`), visión artificial, diagnósticos médicos, conducción autónoma y
redes neuronales en procesadores (AMD Ryzen).

### Diapositiva 28 — Veamos un ejemplo simple…

<img src="figures/s1/slide_28.jpg" width="640" alt="Diapositiva 28">

Gráfico del **valor de una casa (miles de $)** con varias rectas candidatas
ajustadas a los puntos. El modelo aprende la recta que mejor representa la
relación y la usa para estimar el valor de una casa nueva (línea punteada).

### Diapositiva 29 — ¿Cómo funciona el Machine Learning?

<img src="figures/s1/slide_29.jpg" width="640" alt="Diapositiva 29">

- **Generalización:** capacidad de usar la experiencia adquirida en un
  conjunto de ejemplos y propagarla a nuevos casos y experiencias.
- Hay algoritmos para casi todo: unos buscan patrones de cambio, otros
  clasifican y otros aplican la experiencia.

### Diapositiva 30 — Ejemplo: rentabilidad de clientes

<img src="figures/s1/slide_30.jpg" width="640" alt="Diapositiva 30">

*"Necesito predecir la rentabilidad de mis clientes."* Se modela como una
función:

`rentabilidad = f(edad, estado civil, género, ingreso anual, total de niños,
educación, ocupación, tiene casa, distancia diaria)`

Flujo: datos tabulares → algoritmo → modelo predictivo (Microsoft).

### Diapositiva 31 — Conceptos core

<img src="figures/s1/slide_31.jpg" width="640" alt="Diapositiva 31">

Portada de la sección de conceptos fundamentales.

### Diapositiva 32 — Datos del Titanic

<img src="figures/s1/slide_32.jpg" width="640" alt="Diapositiva 32">

Conjunto de datos de pasajeros del Titanic usado para explicar:

- **Variable dependiente (`y`):** `survived` (sobrevivió o no).
- **Variables independientes (`x₁ … x₁₃`):** clase, nombre, sexo, edad,
  número de familiares, ticket, tarifa, cabina, puerto de embarque, etc.
- **Datos de entrenamiento** (para aprender) y **datos de test** (para evaluar
  el modelo con casos no vistos).

### Diapositiva 33 — Workflow de Machine Learning

<img src="figures/s1/slide_33.jpg" width="640" alt="Diapositiva 33">

Ciclo: **definir objetivo → recolectar data → preparar la data → desarrollar
el modelo → entrenar el modelo → analizar o evaluar → publicar.**

### Diapositiva 34 — Tipos de aprendizaje

<img src="figures/s1/slide_34.jpg" width="640" alt="Diapositiva 34">

- **Supervisado:** regresión (predicción de un valor) y clasificación (por
  ejemplo, SVM sobre dos clases del dataset Wine).
- **No supervisado:** clustering (por ejemplo, DBSCAN).

### Diapositiva 35 — Supervised vs. Unsupervised Learning

<img src="figures/s1/slide_35.jpg" width="640" alt="Diapositiva 35">

| Supervised Learning | Unsupervised Learning |
|---|---|
| Dataset con variables independientes (*features*) y dependientes (*labels*): {(x⁽¹⁾, y⁽¹⁾), …, (x⁽ᵐ⁾, y⁽ᵐ⁾)} | Dataset solo con variables independientes: {x⁽¹⁾, …, x⁽ᵐ⁾} |
| Busca relaciones y predicciones que se ajusten a la realidad. | No hay estructura en los datos de entrada; busca relaciones entre ellos. |
| **Regresión:** la variable predicha es continua. **Clasificación:** la variable predicha es discreta. | Clustering y non-clustering (por ejemplo, asociación). |

### Diapositiva 36 — Supervised Learning

<img src="figures/s1/slide_36.jpg" width="640" alt="Diapositiva 36">

Portada de la sección de aprendizaje supervisado.

### Diapositiva 37 — Regresión

<img src="figures/s1/slide_37.jpg" width="640" alt="Diapositiva 37">

Portada de la subsección de regresión.

### Diapositiva 38 — Linear regression

<img src="figures/s1/slide_38.jpg" width="640" alt="Diapositiva 38">

Ejemplo: **venta de yogur helado (lbs) vs. temperatura máxima (°F)**. La recta
verde es el ajuste lineal: a mayor temperatura, más ventas.

### Diapositiva 39 — Regresión lineal simple

<img src="figures/s1/slide_39.jpg" width="640" alt="Diapositiva 39">

- Dado un set de entrenamiento, se elige un algoritmo de aprendizaje para
  obtener una **hipótesis `h`** que se ajuste lo máximo posible a los datos.
- **Ejemplo:** tamaño de la casa (m²) → precio (k€): 75 → 200, 90 → 280,
  125 → 420, 142 → 450, 163 → 470, 180 → 490.
- **Esquema:** set de entrenamiento → algoritmo de ML → `h`; luego,
  tamaño de la casa (`x`) → `h` → precio (`y`).

### Diapositiva 40 — Regresión lineal multivariable

<img src="figures/s1/slide_40.jpg" width="640" alt="Diapositiva 40">

- Normalmente se trabaja con múltiples variables de interés.
- **Notación:** `m` = número de ejemplos; `n` = número de variables
  independientes; `x⁽ⁱ⁾` = valores del ejemplo `i`; `xⱼ⁽ⁱ⁾` = valor de la
  variable `j` en el ejemplo `i`.
- **Hipótesis:** hθ(x) = θ₀x₀ + θ₁x₁ + … + θₙxₙ = θᵀx (implementación
  vectorial).

### Diapositiva 41 — Feature scaling (estandarización de variables)

<img src="figures/s1/slide_41.jpg" width="640" alt="Diapositiva 41">

- Al añadir variables, sus escalas pueden ser distintas y comparar sus
  parámetros θ puede llevar a error.
- **Ejemplo:** el tamaño de una casa es mucho mayor que el número de
  habitaciones; su parámetro será más pequeño, pero no menos importante.
- **Solución — mean normalization:** x₁ → (x₁ − μ₁) / s₁, donde μ₁ es la
  media y s₁ el rango (máx − mín) de x₁ en los datos de entrenamiento.

### Diapositiva 42 — Algoritmos de regresión

<img src="figures/s1/slide_42.jpg" width="640" alt="Diapositiva 42">

Simple Linear Regression, Multiple Linear Regression, Polynomial Regression,
Support Vector Regression (SVR), Decision Tree Regression y Random Forest
Regression.

### Diapositiva 43 — Clasificación

<img src="figures/s1/slide_43.jpg" width="640" alt="Diapositiva 43">

Portada de la subsección de clasificación.

### Diapositiva 44 — Introducción a la regresión logística

<img src="figures/s1/slide_44.jpg" width="640" alt="Diapositiva 44">

- Dos grandes tipos: **clasificación binaria** (y ∈ {0, 1}) y **multiclase**
  (y ∈ {0, 1, 2, 3, …}).
- La regresión lineal no da buenos resultados para clasificar. Ejemplo:
  ¿un tumor es maligno según su tamaño? Con hθ(x) = θ₀ + θ₁x se predice
  `y = 1` si hθ(x) ≥ 0,5 y `y = 0` si no; un solo punto extremo desplaza el
  umbral y clasifica mal.
- Por eso se necesita una **nueva hipótesis**.

### Diapositiva 45 — Logistic regression

<img src="figures/s1/slide_45.jpg" width="640" alt="Diapositiva 45">

Curva sigmoide que clasifica golondrinas (**africana** o **europea**) según su
velocidad de vuelo (m/s). La línea verde es la frontera de decisión
(≈ 2,5 m/s).

### Diapositiva 46 — Decision forest

<img src="figures/s1/slide_46.jpg" width="640" alt="Diapositiva 46">

Árbol de decisión que clasifica según reglas sucesivas: *¿income < 61K?* →
*¿age < 27?* → *¿age < 38?* Cada hoja asigna una clase. Un *decision forest*
combina muchos árboles.

### Diapositiva 47 — Neural networks and perceptrons

<img src="figures/s1/slide_47.jpg" width="640" alt="Diapositiva 47">

Red neuronal con dos entradas (**latitud** y **longitud**), dos capas ocultas
de neuronas (Σ) y dos salidas (clases). Cada neurona suma sus entradas
ponderadas y aplica una función de activación.

### Diapositiva 48 — Algoritmos de clasificación

<img src="figures/s1/slide_48.jpg" width="640" alt="Diapositiva 48">

Logistic Regression, Support Vector Machine (SVM), Naïve Bayes, Decision Tree
Classification, Random Forest Classification, …

### Diapositiva 49 — Unsupervised Learning

<img src="figures/s1/slide_49.jpg" width="640" alt="Diapositiva 49">

Portada de la sección de aprendizaje no supervisado.

### Diapositiva 50 — Agrupación

<img src="figures/s1/slide_50.jpg" width="640" alt="Diapositiva 50">

Portada de la subsección de agrupación (clustering).

### Diapositiva 51 — Introducción al clustering

<img src="figures/s1/slide_51.jpg" width="640" alt="Diapositiva 51">

- Técnica de ML no supervisado: los ejemplos no tienen etiqueta,
  {x⁽¹⁾, x⁽²⁾, …, x⁽ᵐ⁾}.
- El sistema debe reconocer patrones para agrupar los datos.
- **Aplicaciones:** segmentación de mercado, análisis de redes sociales,
  organización de clusters de ordenadores, análisis de datos astronómicos.

### Diapositivas 52 a 55 — Algoritmo K-Means

<img src="figures/s1/slide_52.jpg" width="640" alt="Diapositiva 52">

<img src="figures/s1/slide_53.jpg" width="640" alt="Diapositiva 53">

<img src="figures/s1/slide_54.jpg" width="640" alt="Diapositiva 54">

<img src="figures/s1/slide_55.jpg" width="640" alt="Diapositiva 55">

1. Elegir **k centroides** al azar.
2. **Asignar** cada punto al centroide más cercano (distancia euclídea).
3. **Mover** cada centroide al centro de los puntos asignados.
4. **Repetir** hasta que los centroides no cambien de posición.

### Diapositiva 56 — Elección del número de clusters K

<img src="figures/s1/slide_56.jpg" width="640" alt="Diapositiva 56">

- No existe un método canónico; suele hacerse manualmente.
- **Método del codo:** graficar la función de coste según el número de
  clusters y elegir el punto donde la tendencia cambia bruscamente (el
  "codo"). Ese punto puede no existir si la función desciende de forma suave
  (gráfico de la derecha).

### Diapositiva 57 — Asociación

<img src="figures/s1/slide_57.jpg" width="640" alt="Diapositiva 57">

Portada de la subsección de reglas de asociación.

### Diapositiva 58 — Preguntas de negocio sobre la cesta de compra

<img src="figures/s1/slide_58.jpg" width="640" alt="Diapositiva 58">

Compra: zumo de naranja, plátanos, detergente para vajillas, limpiacristales,
gaseosa…

- ¿Es típico comprar gaseosa y plátanos? ¿Importa la marca de la gaseosa?
- ¿Cómo afecta la demografía de la vecindad a la compra?
- ¿Aumenta la compra de limpiacristales cuando se compran a la vez detergente
  y zumo de naranja?
- ¿Dónde deberían colocarse los detergentes para maximizar sus ventas?

### Diapositiva 59 — Extracción de asociaciones

<img src="figures/s1/slide_59.jpg" width="640" alt="Diapositiva 59">

Dado un conjunto de transacciones, encontrar reglas que permitan predecir la
ocurrencia de un ítem a partir de otros.

| TID | Ítems |
|---:|---|
| 1 | Bread, Milk |
| 2 | Bread, Diaper, Beer, Eggs |
| 3 | Milk, Diaper, Beer, Coke |
| 4 | Bread, Milk, Diaper, Beer |
| 5 | Bread, Milk, Diaper, Coke |

Reglas de ejemplo: {Diaper} → {Beer}; {Milk, Bread} → {Eggs, Coke};
{Beer, Bread} → {Milk}. **Implicancia no significa causalidad.**

### Diapositiva 60 — Ejemplo: análisis de la cesta de la compra

<img src="figures/s1/slide_60.jpg" width="640" alt="Diapositiva 60">

De 1.000 transacciones: cerveza 50, queso 80, pañales 20, cerveza + queso 15,
queso + pañales 10, cerveza + pañales 10, los tres 5.

| Regla | Soporte | Confianza |
|---|---|---|
| cerveza ⇒ queso | 1,5 % (15/1000) | 30 % (15/50) |
| queso ⇒ pañales | 1 % (10/1000) | 12,5 % (10/80) |
| pañales ⇒ cerveza | 1 % (10/1000) | 50 % (10/20) |
| cerveza y queso ⇒ pañales | 0,5 % (5/1000) | 33,3 % (5/15) |

- **Soporte:** proporción de transacciones que contienen todos los ítems de
  la regla.
- **Confianza:** proporción de transacciones con el antecedente que también
  contienen el consecuente.

### Diapositiva 61 — Lenguajes de programación

<img src="figures/s1/slide_61.jpg" width="640" alt="Diapositiva 61">

R, SQL, Java, Scala, Julia, Python, MATLAB y Apache Spark.

### Diapositiva 62 — Frameworks y librerías

<img src="figures/s1/slide_62.jpg" width="640" alt="Diapositiva 62">

pandas, NumPy, scikit-learn, Spark MLlib, TensorFlow, Keras y Theano.

### Diapositiva 63 — Machine learning está alrededor nuestro

<img src="figures/s1/slide_63.jpg" width="640" alt="Diapositiva 63">

Pronóstico del tiempo, búsqueda web y recomendaciones, predicción de la bolsa
y de temperaturas, y sistemas de reconocimiento de rostros u objetos.

---

## 3. Metodología

### Diapositiva 64 — Contenido

<img src="figures/s1/slide_64.jpg" width="640" alt="Diapositiva 64">

Agenda: **3. Metodología**.

### Diapositiva 65 — Metodología CRISP-DM

<img src="figures/s1/slide_65.jpg" width="640" alt="Diapositiva 65">

- **CR**oss-**I**ndustry **S**tandard **P**rocess for **D**ata **M**ining.
- Metodología para el proceso de minería de datos.
- Valida el proceso, dispone de modelos de referencia (plantillas) y ayuda a
  planear y administrar proyectos.
- Sin propietario; desarrollada por líderes de la industria: IBM, SAS,
  SPSS/ISL, NCR, Daimler-Benz y OHRA.
- Alienta la interoperabilidad de herramientas.
- Neutral para la industria y para la herramienta.
- Enfocada al negocio y al análisis técnico.

### Diapositiva 66 — CRISP-DM: fases

<img src="figures/s1/slide_66.jpg" width="640" alt="Diapositiva 66">

| Fase | Tareas | Entregables principales |
|---|---|---|
| **1. Conocimiento del negocio** | Determinar objetivos de negocio; evaluar la situación; determinar objetivos de data mining; producir el plan del proyecto | Background, criterios de éxito, inventario de recursos, riesgos, costos y beneficios, plan del proyecto |
| **2. Conocimiento de los datos** | Recolectar datos iniciales; describirlos; explorarlos; verificar su calidad | Lista de datos a solicitar, reportes de descripción y exploración, informe de calidad |
| **3. Preparación de los datos** | Seleccionar, limpiar, construir, integrar y formatear datos | Razones de inclusión/exclusión, informe de limpieza, atributos y registros derivados, datos combinados y reformateados |
| **4. Modelamiento** | Seleccionar la técnica; generar el diseño de prueba; construir y evaluar el modelo | Técnicas y presunciones de modelado, diseño de prueba, ajuste de parámetros, modelos y su evaluación |
| **5. Evaluación y análisis de resultados** | Evaluar resultados; revisar el proceso; determinar próximos pasos | Evaluación frente a criterios de negocio, modelos aprobados, lista de acciones, decisión |
| **6. Despliegue o implementación** | Desarrollar el plan; plan de supervisión y mantenimiento; informe final; revisión del proyecto | Plan de despliegue, plan de mantenimiento, informe y presentación final, documentación de la experiencia |

### Diapositiva 67 — Metodología SEMMA

<img src="figures/s1/slide_67.jpg" width="640" alt="Diapositiva 67">

Propuesta por **SAS**: **S**ample, **E**xplore, **M**odify, **M**odel,
**A**ssess (muestrear, explorar, modificar, modelar, evaluar). La imagen
muestra los nodos de SAS Enterprise Miner de cada etapa (por ejemplo, Data
Partition, Variable Selection, Impute, Decision Tree, Neural Network, Model
Comparison, Score).

### Diapositiva 68 — Metodología de Berry y Linoff

<img src="figures/s1/slide_68.jpg" width="640" alt="Diapositiva 68">

Ciclo iterativo de 11 pasos: traducir el problema de negocio en un problema de
minería → seleccionar los datos → conocer los datos → crear el modelo
(dataset) → corregir problemas de los datos → transformar los datos →
construir modelos → evaluar modelos → desplegar modelos → evaluar resultados,
y volver a empezar.

### Diapositiva 69 — Comparación de metodologías

<img src="figures/s1/slide_69.jpg" width="640" alt="Diapositiva 69">

| Berry y Linoff | CRISP-DM | SEMMA |
|---|---|---|
| Traducir problema de negocio en problema de minería | Conocimiento del negocio | — |
| Seleccionar datos | Conocimiento de los datos | Muestreo, exploración |
| Arreglar problema de datos, transformar datos | Preparación de datos | Modificación |
| Construir modelo | Modelamiento | Modelamiento |
| Evaluar modelo | Evaluación (objetivos del negocio) | Evaluación |
| Puesta en operación, evaluar resultados | Despliegue | — |

SEMMA no cubre la comprensión del negocio ni el despliegue: es más técnica.
CRISP-DM y Berry y Linoff cubren el proyecto completo.

---

## 4. Plataforma

### Diapositiva 70 — Contenido

<img src="figures/s1/slide_70.jpg" width="640" alt="Diapositiva 70">

Agenda: **4. Plataforma**.

### Diapositiva 71 — Plataforma analítica

<img src="figures/s1/slide_71.jpg" width="640" alt="Diapositiva 71">

**Plataforma integral de apoyo a la toma de decisiones:**

| Etapa | Herramientas | Funciones | Produce |
|---|---|---|---|
| ETL | DataStage, Oracle | Extracción, transformación, carga | Datos |
| BI | Power BI, Tableau, QlikSense | Estructura, presentación, distribución | Información |
| Analytics | SAS, SPSS, Python y R | Optimización, pronósticos, análisis estadístico | Conocimiento |

- **Soluciones (técnicas de Machine Learning):** segmentación de perfil y
  valor, cross-sell y up-sell, retención, manejo y optimización de campañas,
  análisis y optimización de canales.
- **Objetivos de negocio:** incrementar la base de clientes, el ticket
  promedio y la lealtad; cliente valioso; reducir costos de campañas.
- La plataforma conecta lo **tangible a la tecnología** con lo **tangible al
  negocio**.

### Diapositiva 72 — Cuadrantes mágicos de Gartner

<img src="figures/s1/slide_72.jpg" width="640" alt="Diapositiva 72">

- **Business Intelligence and Analytics Platforms (enero 2022):** líderes
  Microsoft (Power BI), Salesforce (Tableau) y Qlik.
- **Data Science and Machine Learning Platforms (enero 2021):** líderes SAS,
  IBM, Dataiku, MathWorks, TIBCO, Alteryx y Databricks.

---

## 5. Anexos

### Diapositiva 73 — Contenido

<img src="figures/s1/slide_73.jpg" width="640" alt="Diapositiva 73">

Agenda: **5. Anexos**.

### Diapositivas 74 a 77 — Comunidades y portales recomendados

<img src="figures/s1/slide_74.jpg" width="640" alt="Diapositiva 74">

<img src="figures/s1/slide_75.jpg" width="640" alt="Diapositiva 75">

<img src="figures/s1/slide_76.jpg" width="640" alt="Diapositiva 76">

<img src="figures/s1/slide_77.jpg" width="640" alt="Diapositiva 77">

- [KDnuggets](http://www.kdnuggets.com/): noticias y recursos de data mining y
  analytics.
- [Analytics Cono Sur](http://www.analyticsconosur.com/): comunidad
  latinoamericana de analítica.
- [Kaggle](https://www.kaggle.com/): competencias, datasets y notebooks.
- [Analytics Vidhya](https://www.analyticsvidhya.com/): blog, cursos y
  hackathons.

### Diapositiva 78

*(Video no disponible en el PDF.)*

### Diapositiva 79 — Estado actual vs. estado futuro

<img src="figures/s1/slide_79.jpg" width="640" alt="Diapositiva 79">

- **Estado actual (retos de BI/DW):** procesos batch, inflexibles y de alta
  latencia; dependientes de mucho trabajo manual; problemas de rendimiento y
  escalabilidad; datos agregados, en silos y estructurados.
- **Estado futuro:** analítica de Big Data que innova continuamente el
  negocio, con insights en tiempo real y una experiencia de cliente mejorada.
- El camino ("río de Big Data") incorpora volumen, variedad y velocidad: datos
  estructurados, semiestructurados y no estructurados, en batch y en tiempo
  casi real.

### Diapositiva 80 — Big Data: las 4 V

<img src="figures/s1/slide_80.jpg" width="640" alt="Diapositiva 80">

- **Volumen** (escala): 40 zettabytes de datos estimados para 2020; 2,5
  quintillones de bytes creados cada día.
- **Variedad** (formas): 100 millones de videos, 200 mil millones de fotos,
  500 millones de tweets al día.
- **Velocidad** (análisis de datos en movimiento): 1,8 mil millones de
  smartphones; 20 mil millones de conexiones de red.
- **Veracidad** (incertidumbre): 1 de cada 3 líderes no confía en la
  información que usa para decidir; la mala calidad de datos cuesta 3,1
  trillones de dólares al año a la economía de EE. UU.

En el centro, el paradigma **MapReduce** (map → reduce → resultado).

### Diapositiva 81 — Evolución en la analítica

<img src="figures/s1/slide_81.jpg" width="640" alt="Diapositiva 81">

| Dimensión | Enfoque tradicional (pasado) | Enfoque con Big Data (futuro) |
|---|---|---|
| Medición / monitorización | Transacciones registradas | Interacciones contextuales, nuevos dispositivos |
| Almacenamiento | Datos estructurados | Datos semi y no estructurados, gran aumento de capacidad |
| Procesamiento | Control del rendimiento (meses) | Escalabilidad (años) |
| Valor aportado | Reporting y análisis | Análisis en tiempo real, predicción y prescripción |

### Diapositiva 82 — ¿Qué es la Ciencia de Datos?

<img src="figures/s1/slide_82.jpg" width="640" alt="Diapositiva 82">

La ciencia de datos combina técnicas y teorías de muchos campos (matemáticas,
estadística, ingeniería de datos, reconocimiento de patrones y aprendizaje,
computación avanzada, visualización, modelado de la incertidumbre,
almacenamiento de datos e informática de alto rendimiento) para **extraer el
significado de los datos y crear productos de datos**. Diagrama de Venn:
computer science + math and statistics + domain knowledge.

### Diapositiva 83 — ¿Qué es un científico de datos?

<img src="figures/s1/slide_83.jpg" width="640" alt="Diapositiva 83">

Profesional que domina las ciencias matemáticas y la estadística, la
programación (en varios lenguajes), las ciencias de la computación y la
analítica. *Data Science Venn Diagram v2.0:* computer science, math and
statistics, subject matter expertise; la intersección de todo es el
"unicornio".

### Diapositiva 84 — La curiosidad

<img src="figures/s1/slide_84.jpg" width="640" alt="Diapositiva 84">

> "Un científico de datos es una versión adulta de un niño, que no para de
> preguntar ¿Por qué?" — Russ Thompson, Senior Research Scientist en Alexa.

### Diapositiva 85 — Habilidades por rol

<img src="figures/s1/slide_85.jpg" width="640" alt="Diapositiva 85">

Fuente: A.T. Kearney. Nivel requerido (alto, medio, bajo) de cada habilidad
(analítica avanzada, desarrollo de aplicaciones, colaboración, creatividad,
análisis de datos, gestión de bases de datos, conocimiento del dominio,
programación, integración de sistemas, visualización) para los roles de
analista, stakeholder de negocio, **data scientist**, administrador de bases de
datos, diseñador gráfico, investigador, ingeniero de software y administrador
de sistemas. El data scientist es el perfil con más habilidades en nivel alto.

### Diapositiva 86 — El científico de datos moderno

<img src="figures/s1/slide_86.jpg" width="640" alt="Diapositiva 86">

- **Modern Data Scientist:** combina matemáticas y estadística, programación y
  bases de datos, conocimiento del dominio y habilidades blandas, y
  comunicación y visualización.
- **Mapa tipo metro:** ruta de aprendizaje con líneas de fundamentos,
  estadística, programación, machine learning, text mining/NLP, visualización,
  big data, data ingestion, data munging y toolbox.

### Diapositiva 87 — What is Data Science? Roles en el ciclo

<img src="figures/s1/slide_87.jpg" width="640" alt="Diapositiva 87">

Ciclo de un proyecto y quién lo lidera:

1. **Business user / data consultant:** plantea el problema (¿por qué?).
2. **Data consultant / business user:** adquisición de datos.
3. **Data engineer:** preparación de datos (limpieza y transformación).
4. **Data scientist:** análisis exploratorio.
5. **Data scientist:** modelado (KNN, árboles de decisión, Naïve Bayes).
6. **DS / DC / BU:** visualización y comunicación.
7. **DS / DE:** despliegue.
8. **Business user:** uso del modelo.
9. **Data scientist y data engineer:** monitoreo y seguimiento
   (champion–challenger: el modelo vigente compite con modelos nuevos).

### Diapositiva 88 — El resto depende de ti

<img src="figures/s1/slide_88.jpg" width="640" alt="Diapositiva 88">

Aplicaciones posibles: análisis de datos de sensores, modelos de propensión de
compra, análisis de redes sociales, mantenimiento predictivo, optimización de
motores de búsqueda, análisis de churn, exploración de recursos naturales,
pronóstico del clima, resultados de salud, detección de fraude, investigación
en ciencias de la vida, publicidad dirigida, detección de intrusiones en redes
y monitoreo de medidores inteligentes.

### Diapositiva 89 — Cierre

<img src="figures/s1/slide_89.jpg" width="640" alt="Diapositiva 89">

> "Dale a un hombre un pescado y lo alimentarás por un día; enséñale a un
> hombre a pescar y lo alimentarás para toda la vida."

### Diapositiva 90 — Contraportada

<img src="figures/s1/slide_90.jpg" width="640" alt="Diapositiva 90">

"PDE en Data Science, Machine Learning e Inteligencia Artificial", Ing. Jorge
Rodríguez.
