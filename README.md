# DSMLIA

Repositorio de trabajo para el curso de DSMLIA. Reúne las sesiones de clase,
los apuntes, las tareas, los datos y el código reutilizable del curso.

## Acceso rápido

- [Información del curso](course/)
- [Sesiones y apuntes](sessions/)
- [Tareas](assignments/)
- [Examen final](examen_final/)
- [Datos](data/)
- [Guías de ayuda](help/)

## Seguimiento del curso

| Semana | Tema | Sesión | Tarea | Estado |
|-------:|------|--------|-------|--------|
| 01 | Introducción a Data Science y Business Analytics | [week_01](sessions/week_01/) | [assignment_01](assignments/assignment_01/) | En curso |
| 02 | Python para análisis de datos y Análisis Exploratorio de Datos (EDA) | [week_02](sessions/week_02/) | [assignment_02](assignments/assignment_02/) | En curso |
| 04 | Visualización de Datos y Storytelling (Power BI, Plotly, Streamlit) | [week_04](sessions/week_04/) | [assignment_04](assignments/assignment_04/) | En curso |
| 05 | Machine Learning Supervisado (clasificación, validación cruzada, desbalance) | [week_05](sessions/week_05/) | [assignment_05](assignments/assignment_05/) | En curso |
| 06 | Machine Learning No Supervisado (clustering, PCA, segmentación RFM) | [week_06](sessions/week_06/) | — | En curso |
| 07 | Deep Learning e IA Avanzada (redes neuronales, CNN, RNN/LSTM, Keras) | [week_07](sessions/week_07/) | [assignment_07](assignments/assignment_07/) | En curso |
| 08 | Procesamiento del Lenguaje Natural y LLMs (embeddings, Transformers, RAG) | [week_08](sessions/week_08/) | — | En curso |
| 09 | IA Generativa aplicada a negocios (prompts, agentes, guardrails, RAG con cita) | [week_09](sessions/week_09/) | — | En curso |
| 10 | Ingeniería de datos y ecosistema cloud (Spark, Airflow, Lakehouse Medallion) | [week_10](sessions/week_10/) | — | En curso |
| 11 | Analítica predictiva y decisiones (forecasting, A/B testing, XAI con SHAP) | [week_11](sessions/week_11/) | — | En curso |

Estados sugeridos: `Pendiente`, `En curso` y `Completado`.

## Estructura

```text
dsmlia/
├── course/       # Programa, cronograma y referencias generales
├── sessions/     # Material y apuntes organizados por semana
├── assignments/  # Una carpeta autocontenida por cada entrega
├── examen_final/ # Preguntas y desarrollo del examen final
├── data/         # Datos originales, procesados y muestras pequeñas
├── help/         # Guías de trabajo y referencia
├── src/          # Código reutilizable entre sesiones y tareas
└── tests/        # Pruebas para el código reutilizable
```

Las carpetas de cada semana y tarea se crean solo cuando sean necesarias. En
`sessions/_template/` y `assignments/_template/` hay una base para iniciarlas.

## Convenciones

- Usar nombres en minúsculas, sin espacios ni tildes.
- Numerar con cero inicial: `week_01`, `assignment_01`.
- Usar `main.ipynb` como notebook principal de cada semana o tarea.
- Crear notebooks adicionales solo cuando el trabajo realmente lo requiera.
- Conservar los datos originales sin modificaciones en `data/raw/`.
- Llevar a `src/` solo el código que sea realmente reutilizable.
- No guardar credenciales, archivos `.env`, entornos virtuales ni datos grandes
  en Git.

## Flujo semanal

1. Copiar `sessions/_template/` como `sessions/week_XX/`.
2. Registrar el tema y los apuntes de la semana en su `README.md`.
3. Desarrollar los ejemplos y prácticas de la semana en `main.ipynb`.
4. Si hay una entrega, copiar `assignments/_template/` como
   `assignments/assignment_XX_name/`.
5. Actualizar la tabla de seguimiento de este archivo.
