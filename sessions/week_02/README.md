# Semana 02 — Python para análisis de datos y Análisis Exploratorio de Datos

## Objetivos

- Usar librerías de Python para analizar datos de forma univariada, bivariada
  y multivariada.
- Repasar los fundamentos de Python: tipos de datos, operadores, variables,
  estructuras de control y colecciones.
- Manipular datos con NumPy y pandas.
- Aplicar los pasos del Análisis Exploratorio de Datos (EDA) y conocer el EDA
  automatizado con YData Profiling.

## Temas

1. **Introducción a Python:** tipos de datos, operadores relacionales,
   lógicos y aritméticos, keywords, variables, instalación de librerías con
   `pip`, estructuras de control y colecciones de datos.
2. **Librerías:** NumPy, pandas, Matplotlib y Seaborn.
3. **Análisis Exploratorio de Datos (EDA):** análisis descriptivo, ajuste de
   tipos, datos ausentes, datos atípicos y correlación.
4. **Taller:** EDA sobre la calidad del aire de Castilla y León y sobre el
   dataset Titanic con YData Profiling.

## Apuntes

- **Python:** lenguaje interpretado, de tipado dinámico, orientado a objetos y
  multiplataforma. En Data Science destaca por su comunidad y por su
  ecosistema (NumPy, pandas, Matplotlib, Seaborn, scikit-learn).
- **Colecciones:** `list` (mutable y ordenada), `tuple` (inmutable), `dict`
  (pares clave-valor) y `set` (elementos únicos).
- **NumPy:** arreglos `ndarray` n-dimensionales y operaciones vectorizadas
  eficientes.
- **pandas:** `Series` (una dimensión con índice) y `DataFrame` (tabla con
  filas y columnas etiquetadas). Sirve para leer, filtrar, agrupar, combinar
  y limpiar datos.
- **Pasos del EDA:**

  ```mermaid
  flowchart LR
      DB["Datos brutos"] --> P1["1. Análisis descriptivo"]
      P1 --> P2["2. Ajuste de tipos de variables"]
      P2 --> P3["3. Datos ausentes"]
      P3 --> P4["4. Datos atípicos"]
      P4 --> P5["5. Correlación de variables"]
      P5 --> C["Conclusiones"]
  ```

  - *Datos ausentes:* se eliminan las variables o filas con muchos `NaN`, o se
    imputa con la media, la mediana o el valor anterior o posterior.
  - *Datos atípicos:* se detectan con el rango intercuartílico (`Q1 - 1.5·IQR`,
    `Q3 + 1.5·IQR`), boxplots e histogramas. Se reduce su influencia o se
    eliminan.
  - *Correlación:* los coeficientes cercanos a 1 o a -1 indican información
    redundante.
- **EDA automatizado:** YData Profiling genera un informe completo en segundos,
  pero sus resultados hay que interpretarlos con criterio.

## Material de la sesión

Transcripción de los PDF de la sesión. Los diagramas están en Mermaid y las
salidas de código, como texto.

| Material | Contenido |
|---|---|
| [s2_pde_dsmlia.md](material/s2_pde_dsmlia.md) | Presentación de la sesión |
| [analisis_exploratorio_de_datos.md](material/analisis_exploratorio_de_datos.md) | Guía de EDA paso a paso (calidad del aire) |
| [limpieza_de_datos.md](material/limpieza_de_datos.md) | Limpieza de datos con pandas |
| [outliers.md](material/outliers.md) | Qué son los outliers y cómo detectarlos |
| [numpy.md](material/numpy.md) | Introducción a NumPy |
| [pandas.md](material/pandas.md) | Introducción a pandas |
| [resumen_numpy_pandas.md](material/resumen_numpy_pandas.md) | Resumen práctico de NumPy y pandas |

## Desarrollo

- [eda_calidad_aire.ipynb](eda_calidad_aire.ipynb): EDA completo del dataset
  *Calidad del aire (por días)* de Datos Abiertos de Castilla y León. Incluye
  la carga de datos, distribuciones, ajuste de tipos, ausentes, atípicos,
  correlación y EDA automático.
- [figures/reporte_calidad_aire.html](figures/reporte_calidad_aire.html):
  informe de YData Profiling que genera el notebook.
- `main.ipynb`: notebook para ejemplos adicionales.

## Dudas o pendientes

- [ ] Repetir el taller de YData Profiling con el dataset Titanic.

## Recursos

- [Documentación de YData Profiling](https://docs.profiling.ydata.ai/latest/)
- [Datos Abiertos de Castilla y León: calidad del aire](https://datosabiertos.jcyl.es/)
- *R for Data Science*, Wickham y Grolemund (2017).
- *Python Data Science Handbook*, Jake VanderPlas (2.ª edición, 2023).

## Tareas relacionadas

- [Assignment 02](../../assignments/assignment_02/README.md): Análisis
  exploratorio de datos del Titanic.
