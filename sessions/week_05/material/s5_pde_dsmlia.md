# S5_PDE_DSMLIA — Machine Learning Supervisado: Construyendo el Motor Predictivo

> Transcripción de `S5_PDE_DSMLIA.pdf` (sesión 05). El PDF no contiene texto extraíble: el texto se transcribió desde cada diapositiva, los diagramas se redibujaron en Mermaid y las tablas se pasaron a Markdown. Se conservan como imagen las diapositivas cuyo valor es visual (1, 2, 4, 6, 9, 13, 14 y 15).

---

## Diapositiva 1 — Portada

**MACHINE LEARNING SUPERVISADO: CONSTRUYENDO EL MOTOR PREDICTIVO**
SESIÓN 05 / PROGRAMA DE ESPECIALIZACIÓN EN DATA SCIENCE E IA.
Del dato histórico a la predicción accionable.

<img src="../figures/s5_pde_dsmlia/slide_01.jpg" width="720" alt="Diapositiva 01">

```mermaid
flowchart LR
    subgraph IN["INPUT ARRAYS"]
        X1["X₁: Feature Vector 1<br/>[Numerical Data]"]
        X2["X₂: Feature Vector 2<br/>[Categorical Data]"]
        XN["Xₙ: Feature Vector N<br/>[Temporal Data]"]
    end
    subgraph CORE["PREDICTIVE ENGINE CORE"]
        PRE["DATA PREPROCESSING UNIT<br/>(cleaning, normalization, scaling)"]
        TRAIN["MODEL TRAINING CORE<br/>(algorithm selection, parameter optimization)<br/>J(θ) = 1/m Σ [h_θ(x⁽ⁱ⁾) − y⁽ⁱ⁾]²"]
        FEAT["FEATURE EXTRACTION & MAPPING LAYER"]
        HYP["HYPERPARAMETER TUNING MATRIX"]
        VAL["VALIDATION & EVALUATION MODULE<br/>(cross-validation, error metrics)"]
    end
    OUT["OUTPUT TERMINAL<br/>Ŷ: PREDICTED VALUE [TARGET VARIABLE]<br/>Confidence interval: 95%<br/>Actionable insight ready"]
    X1 -- "data flow path" --> PRE
    X2 -- "signal conduit" --> PRE
    XN -- "data flow path" --> PRE
    PRE --> TRAIN --> FEAT --> HYP --> VAL
    VAL -- "successful optimization" --> TRAIN
    VAL -- "prediction signal" --> OUT
```

---

## Diapositiva 2 — El Gran Salto Analítico: Del Retrovisor al Radar

<img src="../figures/s5_pde_dsmlia/slide_02.jpg" width="720" alt="Diapositiva 02">

| Retrovisor | Radar |
|---|---|
| **Analítica Descriptiva:** ¿Qué pasó y por qué? (Sesión 04). Enfoque reactivo. | **Analítica Predictiva:** ¿Qué va a pasar y cómo nos anticipamos? (Sesión 05). Enfoque proactivo. |

> El **Machine Learning Supervisado** transforma los **datos históricos** en **reglas matemáticas** para anticipar el futuro.

---

## Diapositiva 3 — Anatomía del Aprendizaje Supervisado

**Programación Tradicional**

```mermaid
flowchart LR
    D["Datos"] --> C["[Computadora]"]
    R["Reglas<br/>(Código)"] --> C
    C --> A["Respuestas"]
```

**Machine Learning Supervisado**

```mermaid
flowchart LR
    DX["Datos (X)"] --> ALG["[Algoritmo]"]
    EY["Etiquetas<br/>Históricas (Y)"] --> ALG
    ALG --> RF["Reglas<br/>(Función Predictiva)"]
```

**Conceptos Clave:**

- X (Features) son las características o variables independientes.
- Y (Target) es la etiqueta o variable objetivo que queremos predecir.
- El algoritmo aprende bajo la guía de un 'maestro' presentándole un dataset dataset con respuestas correctas.

---

## Diapositiva 4 — Transformando la Economía Peruana con Modelos Predictivos

<img src="../figures/s5_pde_dsmlia/slide_04.jpg" width="720" alt="Diapositiva 04">

| Sector | Aplicación | Impacto |
|---|---|---|
| **Banca y Finanzas** | Scoring de Riesgo Crediticio y Detección de Fraude. | Reducción de la tasa de morosidad (NPL) y automatización de aprobaciones. |
| **Retail y Consumo Masivo** | Forecasting de Demanda y Optimización de Precios. | Reducción de quiebres de stock en Lima y Provincias. |
| **Minería e Industria** | Mantenimiento Predictivo de Maquinaria Pesada. | Prevención de fallas catastróficas y ahorro en tiempos de inactividad. |

---

## Diapositiva 5 — El Espectro de Algoritmos: Poder vs. Interpretabilidad

Eje vertical: *Interpretabilidad y Transparencia (Baja a Alta)*. Eje horizontal: *Complejidad y Poder Predictivo (Bajo a Alto)*.

```mermaid
quadrantChart
    title Poder vs. Interpretabilidad
    x-axis "Complejidad y Poder Predictivo: Bajo" --> "Alto"
    y-axis "Interpretabilidad y Transparencia: Baja" --> "Alta"
    "Regresión Lineal y Logística": [0.2, 0.85]
    "Árboles de Decisión": [0.5, 0.55]
    "Random Forest y Gradient Boosting": [0.8, 0.2]
```

| Familia | Ubicación | Texto de la diapositiva |
|---|---|---|
| **Regresión Lineal y Logística** | Alta interpretabilidad, baja complejidad | Modelos Fundacionales - Ideales para inferencia y cumplimiento regulatorio. |
| **Árboles de Decisión** | Zona media | La Lógica Humana. |
| **Random Forest y Gradient Boosting (XGBoost, LightGBM)** | Alta complejidad, baja interpretabilidad | El Poder de la Multitud - Ideales para máxima precisión. |

> No existe el 'mejor' algoritmo; la elección depende de la necesidad del negocio: ¿explicar la decisión o maximizar la precisión?

---

## Diapositiva 6 — Los Fundacionales: Regresión Lineal y Logística

<img src="../figures/s5_pde_dsmlia/slide_06.jpg" width="720" alt="Diapositiva 06">

| Regresión Lineal | Regresión Logística |
|---|---|
| Predicción de valores continuos (Números).<br/>Ejemplo: Predecir el volumen de ventas del próximo mes. | Predicción de probabilidades y clasificación binaria (Clases).<br/>Ejemplo: Predecir si un cliente hará churn (Sí/No). |

---

## Diapositiva 7 — La Lógica Humana: Árboles de Decisión

**Árbol de Decisión (Ejemplo de Crédito)**

```mermaid
flowchart TD
    A{"¿Ingreso > S/ 3,000?"}
    A -- No --> B{"¿Historial de<br/>Mora = 0?"}
    A -- Sí --> C{"¿Años de<br/>Empleo > 2?"}
    B -- No --> R1["RECHAZADO"]
    B -- Sí --> A1["APROBADO"]
    C -- No --> R2["RECHAZADO"]
    C -- Sí --> A2["APROBADO"]
    classDef rech stroke:#c0504d,stroke-width:2px
    classDef apro stroke:#4f9a6e,stroke-width:2px
    class R1,R2 rech
    class A1,A2 apro
```

**Cómo funciona:**
El algoritmo divide el espacio de datos matemáticamente usando umbrales (splits) que maximizan la ganancia de información.

**Pros:**
100% transparentes, no requieren escalado previo.

**Contras:**
Propensos a memorizar el ruido (Overfitting).

---

## Diapositiva 8 — El Poder de la Multitud: Ensembles y Boosting

**Bagging (Random Forest)** — *Votación Democrática en Paralelo*

```mermaid
flowchart TD
    B1["Bloque de Datos"] --> T1["Árbol de Decisión"]
    B2["Bloque de Datos"] --> T2["Árbol de Decisión"]
    B3["Bloque de Datos"] --> T3["Árbol de Decisión"]
    T1 --> U["Urna de Votación ✓"]
    T2 --> U
    T3 --> U
```

**Gradient Boosting (XGBoost)** — *Aprendizaje Secuencial de Errores*

```mermaid
flowchart LR
    A1["Árbol de<br/>Decisión 1"] --> E1["Cálculo<br/>de Error"] --> A2["Árbol de<br/>Decisión 2<br/>(Error)"] --> E2["Cálculo<br/>de Error"] --> A3["Árbol de<br/>Decisión 3<br/>(Error)"] --> P["Predicción<br/>Final"]
```

> Contexto de la Industria: XGBoost y LightGBM son actualmente los algoritmos tabulares dominantes y ganadores en Kaggle.

---

## Diapositiva 9 — El Dilema del Aprendizaje: Balance Sesgo-Varianza

<img src="../figures/s5_pde_dsmlia/slide_09.jpg" width="720" alt="Diapositiva 09">

| Underfitting (Alto Sesgo) | Overfitting (Alta Varianza) | Punto Óptimo (Generalización) |
|---|---|---|
| Modelo demasiado simple. Falla en entrenamiento y predicción. | Modelo que memoriza el ruido en lugar de aprender. Falla miserablemente en el mundo real. | Equilibrio perfecto. Predice con precisión sobre datos nuevos. |

---

## Diapositiva 10 — La Prueba de Fuego: K-Fold Cross Validation

| Iteración | Bloque 1 | Bloque 2 | Bloque 3 | Bloque 4 | Bloque 5 |
|---|---|---|---|---|---|
| Iteración 1 | Entrenamiento | Entrenamiento | Entrenamiento | Entrenamiento | **Validación** |
| Iteración 2 | Entrenamiento | Entrenamiento | Entrenamiento | **Validación** | Entrenamiento |
| Iteración 3 | Entrenamiento | Entrenamiento | **Validación** | Entrenamiento | Entrenamiento |
| Iteración 4 | Entrenamiento | **Validación** | Entrenamiento | Entrenamiento | Entrenamiento |
| Iteración 5 | **Validación** | Entrenamiento | Entrenamiento | Entrenamiento | Entrenamiento |

**El Concepto:**
Nunca evaluar al modelo con los mismos datos que usó para entrenar.

**Por qué es crucial:**
Garantiza que las métricas de rendimiento no sean un espejismo estadístico, asegurando que el modelo sobrevivirá a los datos crudos del mundo real.

---

## Diapositiva 11 — Matriz Diagnóstica de Métricas de Evaluación

| Regresión | Clasificación |
|---|---|
| **Métricas de Regresión** (Basadas en distancia al error) | **Métricas de Clasificación** (Basadas en acertar la clase) |
| **RMSE (Root Mean Squared Error):** Penaliza severamente los errores grandes. | **Accuracy:** Porcentaje de aciertos totales. (Engañoso en clases desbalanceadas). |
| **MAE (Mean Absolute Error):** Interpretación directa en la unidad original. | **F1-Score:** Balance armónico entre Precisión y Recall. |
| | **ROC-AUC:** Capacidad de distinguir entre clases independientemente del umbral. |

> **REGLA DE ORO:** Si prevés fraude o riesgo crediticio (datasets desbalanceados), usa F1-Score o ROC-AUC. NUNCA uses Accuracy.

---

## Diapositiva 12 — La Línea de Ensamblaje: Pipelines en Scikit-Learn

```mermaid
flowchart LR
    IN["Entrada:<br/>Raw Data<br/>(X_train)"] --> P
    subgraph P["Paso 1: Preprocesamiento (fit_transform)"]
        direction LR
        I["Imputación<br/>de nulos"] --> O["One-Hot<br/>Encoding"] --> S["StandardScaler"]
    end
    P --> T["Paso 2: Entrenamiento (fit)<br/>Algoritmo: XGBoostClassifier"]
    T --> OUT["Salida:<br/>Predicciones<br/>(predict)"]
```

> **Seguridad Arquitectónica:** Usar un Pipeline empaquetado evita el Data Leakage (fuga de información), garantizando que el conjunto de validación nunca contamine el escalado de los datos de entrenamiento.

---

## Diapositiva 13 — Caso Práctico: Riesgo Crediticio en el Sector Financiero Peruano

<img src="../figures/s5_pde_dsmlia/slide_13.jpg" width="720" alt="Diapositiva 13">

**Contexto de Negocio:**
Una entidad financiera en Perú (Caja Municipal) necesita predecir qué clientes caerán en impago (Default) en los (Default) en los próximos 90 días.

**El Dataset:**
Contiene variables demográficas, historial de pagos, ratios deuda/ingreso y líneas de crédito. Es un dataset altamente desbalanceado, con solo un 4% de tasa de default.

**El Objetivo:**
Construir un modelo predictivo supervisado que minimice los Falsos Negativos (aprobar a alguien que no va a pagar), utilizando la métrica ROC-AUC como norte crítico.

---

## Diapositiva 14 — Ejecución de la Arquitectura de Solución

```mermaid
flowchart TD
    D["Datos de Clientes"] --> S["SMOTE<br/>(Balanceo)"] --> X["XGBoost"] --> T["Threshold<br/>Tuning"]
```

**Matriz de Confusión**

| | |
|---|---|
| **Verdaderos Positivos** (Fraudes detectados) | Falsos Positivos |
| Falsos Negativos | Verdaderos Negativos |

> **S/ 2.5M** en capital salvado este trimestre por impagos prevenidos.

> **Conclusión Técnica:** El modelo XGBoost, validado con 5-Fold CV y evaluado por ROC-AUC, supera en un 30% la precisión de las reglas manuales tradicionales del banco.

<img src="../figures/s5_pde_dsmlia/slide_14.jpg" width="720" alt="Diapositiva 14">

---

## Diapositiva 15 — Conclusión y la Siguiente Frontera Analítica

<img src="../figures/s5_pde_dsmlia/slide_15.jpg" width="720" alt="Diapositiva 15">

> **Síntesis de la sesión:**
> Un modelo predictivo supervisado es tan poderoso como la calidad humana de sus etiquetas históricas.

¿Pero qué sucede cuando tenemos terabytes de datos de clientes, pero ninguna etiqueta que nos diga quién es quién?
Bienvenidos al mundo del Machine Learning No Supervisado y Clustering.
