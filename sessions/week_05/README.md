# Semana 05 — Machine Learning Supervisado

> *Del dato histórico a la predicción accionable.* Hasta la semana 04 el curso
> respondió **qué pasó y por qué** (analítica descriptiva). Desde esta semana
> se responde **qué va a pasar y cómo anticiparse** (analítica predictiva): el
> aprendizaje supervisado convierte datos históricos etiquetados en una
> función que predice la etiqueta de casos nuevos.

## Objetivos de aprendizaje

Al terminar la semana, el estudiante será capaz de:

1. Distinguir la programación tradicional (reglas → respuestas) del
   aprendizaje supervisado (datos + etiquetas → reglas), e identificar
   *features* (X) y *target* (y) en un problema de negocio.
2. Ubicar los algoritmos en el espectro **poder predictivo vs.
   interpretabilidad** (regresión lineal y logística, árboles, Random Forest y
   Gradient Boosting) y elegir según la necesidad del negocio.
3. Diagnosticar **underfitting y overfitting** comparando el desempeño en
   entrenamiento y en validación.
4. Evaluar modelos con **K-Fold Cross Validation estratificada** y con la
   métrica adecuada (ROC-AUC, PR-AUC, F1, recall; nunca *accuracy* en clases
   desbalanceadas).
5. Construir **pipelines** de scikit-learn (`ColumnTransformer` + modelo) que
   eviten la fuga de información.
6. Tratar el **desbalance de clases** con SMOTE y con ajuste de umbral, y
   elegir el umbral según el **costo de cada tipo de error**.

## Ruta de la semana

```mermaid
flowchart LR
    T["0. Teoría<br>material/s5_pde_dsmlia.md"] --> L["1. Laboratorio guiado<br>main.ipynb"]
    L --> R["2. Comparar con el<br>notebook del docente"]
    R --> A["3. Tarea 05<br>Caso riesgo crediticio"]
    classDef paso fill:#94F8FD,stroke:#1B1B2D,color:#13121D
    class L,A paso
```

| Orden | Actividad | Material | Resultado esperado |
|---:|---|---|---|
| 0 | Estudiar la teoría de la sesión | [material/s5_pde_dsmlia.md](material/s5_pde_dsmlia.md) | Vocabulario: X/y, sesgo–varianza, K-Fold, métricas, pipeline |
| 1 | Ejecutar el laboratorio guiado | [main.ipynb](main.ipynb) | 3 modelos + baseline con CV, curvas ROC/PR, umbral, SMOTE y curva de sesgo–varianza |
| 2 | Revisar el notebook original | [material/s5_evaluacion_predictiva_mora_crediticia.ipynb](material/s5_evaluacion_predictiva_mora_crediticia.ipynb) | Identificar qué agrega el laboratorio (baseline, umbral, PR-AUC, sobreajuste) |
| 3 | Resolver la tarea | [assignment_05](../../assignments/assignment_05/) | Modelo seleccionado por ROC-AUC y costo (FN = 14 × FP) |

**¿Por qué en este orden?** El laboratorio usa datos **sintéticos con una
ecuación conocida**: como se sabe qué variables causan el default y cuál es el
mejor ROC-AUC posible (oráculo), se puede verificar si cada técnica funciona.
La tarea aplica el mismo flujo a un dataset más rico (10,000 solicitudes, 8
variables) donde la verdad no se conoce y hay que decidir con un criterio de
costo.

## Temas

1. Del retrovisor al radar: analítica descriptiva vs. predictiva.
2. Anatomía del aprendizaje supervisado: features, target y función predictiva.
3. Aplicaciones en la economía peruana: banca (scoring, fraude), retail
   (forecasting) y minería (mantenimiento predictivo).
4. Espectro de algoritmos: regresión lineal y logística, árboles de decisión,
   bagging (Random Forest) y boosting (XGBoost, LightGBM).
5. Balance sesgo–varianza.
6. K-Fold Cross Validation.
7. Métricas de regresión (RMSE, MAE) y de clasificación (accuracy, F1,
   ROC-AUC).
8. Pipelines en scikit-learn y *data leakage*.
9. Caso práctico: riesgo crediticio con SMOTE, XGBoost y ajuste de umbral.

## Apuntes

- **Supervisado = aprender de respuestas correctas.** En la programación
  tradicional el humano escribe las reglas; en ML supervisado el algoritmo las
  infiere de pares (X, y). Por eso *un modelo es tan bueno como sus
  etiquetas* (diapositiva 15).
- **Regresión vs. clasificación.** Si y es un número (ventas) se usa
  regresión y métricas de distancia (RMSE penaliza errores grandes; MAE se lee
  en la unidad original). Si y es una clase (default sí/no) se usa
  clasificación y métricas de acierto de clase.
- **Regresión logística.** Modela $\log\frac{p}{1-p} = \beta_0 + \beta^\top x$.
  $e^{\beta_j}$ es un *odds ratio*: cuánto se multiplican las chances por cada
  unidad de $x_j$. Es el estándar regulatorio en banca por su transparencia.
- **Árboles.** Dividen el espacio con umbrales que maximizan la ganancia de
  información; no necesitan escalado, pero un árbol profundo memoriza ruido.
- **Ensambles.** *Bagging* (Random Forest) promedia muchos árboles entrenados
  en paralelo sobre muestras distintas → reduce varianza. *Boosting*
  (XGBoost) entrena árboles en secuencia, cada uno corrigiendo el error del
  anterior → reduce sesgo; requiere controlar profundidad y tasa de
  aprendizaje.
- **Sesgo–varianza en la práctica.** Si train y validación son bajos y
  parecidos: underfitting (más complejidad o mejores variables). Si train es
  alto y validación mucho menor: overfitting (regularizar, menos profundidad,
  más datos).
- **K-Fold estratificado.** Cada observación se usa una vez para validar y
  K−1 veces para entrenar; la estratificación mantiene la proporción de la
  clase minoritaria en cada fold. La desviación entre folds dice si una
  diferencia entre modelos es real.
- **Métricas en desbalance.** Con 19 % de morosos, "aprobar a todos" logra
  81 % de *accuracy*. ROC-AUC mide la capacidad de **ordenar** por riesgo
  (independiente del umbral); PR-AUC se enfoca en la clase minoritaria;
  recall = morosos detectados / morosos totales; F1 equilibra precisión y
  recall.
- **Pipeline y leakage.** Todo lo que "aprende" de los datos (medias del
  escalado, categorías del one-hot, SMOTE) debe ajustarse solo con el
  entrenamiento de cada fold. Un `Pipeline` lo garantiza.
- **SMOTE.** Genera ejemplos sintéticos de la clase minoritaria por
  interpolación entre vecinos. Solo en entrenamiento (con
  `imblearn.pipeline.Pipeline`), nunca en validación ni test. Sube el recall a
  umbral 0.5, pero descalibra las probabilidades.
- **Umbral de decisión.** El modelo da $\hat p$; el negocio decide a partir de
  qué $\hat p$ rechaza. Con costos $c_{FN}$ y $c_{FP}$ y probabilidades
  calibradas, el umbral óptimo es $t^* = c_{FP}/(c_{FP}+c_{FN})$. Con
  FN = 14 × FP, $t^* \approx 0.067$, muy lejos de 0.5.
- **Observación sobre el material.** La diapositiva 13 habla de "solo un 4 %
  de tasa de default"; el notebook del docente produce ~19 % y el dataset de la
  tarea 18.5 %. El ejercicio 1 del laboratorio explora el caso de 4 %.

## Archivos de trabajo

| Archivo | Ubicación | Origen |
|---|---|---|
| Teoría transcrita | [material/s5_pde_dsmlia.md](material/s5_pde_dsmlia.md) | `S5_PDE_DSMLIA.pdf` (diapositivas en imagen, transcritas) |
| Notebook del docente | [material/s5_evaluacion_predictiva_mora_crediticia.ipynb](material/s5_evaluacion_predictiva_mora_crediticia.ipynb) | `S5_Evaluacion_Predictiva_de_Mora_Crediticia.ipynb`, sin cambios |
| Laboratorio guiado | [main.ipynb](main.ipynb) | Reescritura comentada y ampliada del notebook del docente |
| Figuras del laboratorio | [figures/laboratorio/](figures/laboratorio/) | Generadas por `main.ipynb` |
| Dataset de la tarea | [`data/sample/dataset_riesgo_crediticio_10k.csv`](../../data/sample/dataset_riesgo_crediticio_10k.csv) | `dataset_riesgo_crediticio_10k.csv` |

## Desarrollo

`main.ipynb` se ejecuta de principio a fin desde esta carpeta. Requiere
pandas, NumPy, matplotlib, seaborn, scikit-learn, **xgboost** e
**imbalanced-learn**:

```bash
pip install scikit-learn xgboost imbalanced-learn seaborn
```

| Sección | Contenido |
|---|---|
| 1 | Datos sintéticos con ecuación logit conocida y ROC-AUC del oráculo |
| 2 | EDA orientado al target |
| 3 | Partición estratificada, `ColumnTransformer` y leakage |
| 4 | 5-fold CV: baseline, logística, Random Forest y XGBoost |
| 5 | Matrices de confusión, curvas ROC y precisión–recall en test |
| 6 | Efecto del umbral sobre recall, precisión y F1 |
| 7 | Importancia de variables en los tres modelos |
| 8 | SMOTE dentro del pipeline |
| 9 | Curva de sesgo–varianza (profundidad de Random Forest) |
| 10 | Conclusiones y ejercicios |

<img src="figures/laboratorio/07_sesgo_varianza.png" width="640" alt="Curva de sesgo-varianza">

## Dudas o pendientes

- [ ] Resolver los ejercicios propuestos al final de `main.ipynb`.

## Recursos

- [scikit-learn: Pipelines y ColumnTransformer](https://scikit-learn.org/stable/modules/compose.html)
- [scikit-learn: Ajuste del umbral de decisión](https://scikit-learn.org/stable/modules/classification_threshold.html)
- [imbalanced-learn: SMOTE](https://imbalanced-learn.org/stable/over_sampling.html)
- [XGBoost: documentación](https://xgboost.readthedocs.io/)

## Tareas relacionadas

- [Tarea 05 — Caso Práctico N° 1: riesgo crediticio](../../assignments/assignment_05/)
