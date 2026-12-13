# Tarea 05. Caso práctico N° 1: Evaluación de riesgo crediticio

## Información

- **Fecha de asignación:** Semana 05
- **Fecha de entrega:** Diciembre de 2026
- **Estado:** Entregado

## Objetivo

Entrenar un clasificador supervisado que prediga si un solicitante de crédito de
consumo caerá en **default** (mora > 90 días) y elegir el modelo que **minimice
el costo acumulado del negocio**, sabiendo que un falso negativo (aprobar a un
moroso) cuesta **14 veces** más que un falso positivo (rechazar a un buen
pagador). El enunciado completo está en [enunciado.md](enunciado.md).

## Requisitos del enunciado

1. `ColumnTransformer` con `StandardScaler` (numéricas) y
   `OneHotEncoder(drop='first')` (categóricas).
2. Comparar **SMOTE** sobre `X_train` contra **ajuste de umbral**; nunca SMOTE
   sobre `X_test`.
3. Regresión Logística, Random Forest y XGBoost con **5-Fold Stratified CV**.
4. Selección por **ROC-AUC** y optimización de F1/Recall de la clase 1,
   minimizando falsos negativos y el costo acumulado.

## Datos

- **Archivo:** `dataset_riesgo_crediticio_10k.csv` del docente, copiado en
  [`data/sample/dataset_riesgo_crediticio_10k.csv`](../../data/sample/dataset_riesgo_crediticio_10k.csv)
  (10,000 solicitudes × 10 campos, 18.50 % de default).
- Sin nulos ni duplicados; `id_cliente` se excluye de los predictores.

## Ejecución

`main.ipynb` se ejecuta de principio a fin desde esta carpeta (unos 5 minutos,
casi todos en la búsqueda de hiperparámetros). El entorno está descrito en
[`environment.yml`](environment.yml) (conda) y [`requirements.txt`](requirements.txt)
(pip): Python 3.12 con pandas, NumPy, matplotlib, seaborn, scikit-learn 1.10,
xgboost 3.4 e imbalanced-learn 0.14. Las figuras se guardan en
[`figures/`](figures/).

```bash
conda env create -f environment.yml
conda activate dsmlia
jupyter nbconvert --to notebook --execute --inplace main.ipynb
```

**En Google Colab** basta con abrir el notebook: instala lo que falte y busca
el CSV junto al notebook, en `/content` o en Drive; si no lo encuentra, abre el
cuadro para subirlo. Por eso la carpeta de entrega incluye el CSV.

| Sección | Contenido |
|---|---|
| 1. Datos y calidad | Contraste con el diccionario de la guía, 5 hallazgos |
| 2. EDA vs. target | Tasa de default por categoría y distribución de numéricas por clase |
| 3. Partición y preprocesamiento | 80/20 estratificado y `ColumnTransformer` |
| 4. Modelamiento comparativo | Grilla de hiperparámetros, 6 configuraciones (3 algoritmos × con/sin SMOTE) y chequeo de separabilidad |
| 5. SMOTE vs. umbral | Costo 14·FN + FP con probabilidades *out-of-fold*, estrategias A a D |
| 6. Selección | Filtro por ROC-AUC + mínimo costo; umbral de máximo F1 vs. mínimo costo |
| 7. Evaluación final | Test usado una sola vez; comparación con aprobar a todos, rechazar a todos y una regla manual |
| 8. Interpretación | Importancia por permutación y coeficientes estandarizados |
| 9. Conclusiones | Recomendación y limitaciones |

## Resultados

**Validación cruzada (5-fold, train):**

| Configuración | ROC-AUC CV | Umbral de mínimo costo | FN | FP | Costo OOF |
|---|---:|---:|---:|---:|---:|
| **Regresión Logística** | **0.9999** | **0.33** | **0** | **64** | **64** |
| Regresión Logística + SMOTE | 0.9999 | 0.54 | 2 | 38 | 66 |
| XGBoost | 0.9984 | 0.16 | 3 | 286 | 328 |
| Random Forest | 0.9958 | 0.215 | 13 | 390 | 572 |

**Prueba final (2,000 clientes, usado una sola vez):**

| Política | Recall | FN | FP | Costo (14·FN + FP) |
|---|---:|---:|---:|---:|
| **Regresión Logística @ 0.33** | **100 %** | **0** | **11** | **11** |
| Regresión Logística @ 0.5 | 98.1 % | 7 | 1 | 99 |
| Regla manual (Deficiente o ≥ 2 atrasos) | 64.6 % | 131 | 189 | 2,023 |
| Aprobar a todos | 0 % | 370 | 0 | 5,180 |

<img src="figures/05_evaluacion_final_test.png" width="900" alt="Matrices de confusión y costo en test">

## Conclusiones

1. **El target es casi linealmente separable.** Una logística casi sin
   regularización comete 11 errores en 8,000 clientes de train y hay exactamente
   1,850 morosos (18.50 %): el target sintético se generó con un puntaje lineal
   casi sin ruido. Por eso todas las métricas están cerca de 1.
2. **La regresión logística es el mejor modelo** (ROC-AUC 0.9999), por encima
   de XGBoost y Random Forest, que solo aproximan la frontera oblicua con cortes
   paralelos a los ejes.
3. **El ajuste de umbral supera a SMOTE.** SMOTE mejora el costo con umbral 0.5,
   pero el umbral elegido por costo es mejor en los tres algoritmos, y una vez
   ajustado el umbral SMOTE no aporta.
4. **Optimizar F1 no es minimizar el costo.** En la logística, el umbral de
   máximo F1 (0.45) deja 11 morosos aprobados (costo 169); el de mínimo costo
   (0.33) no deja ninguno (costo 64).
5. **Recomendación:** regresión logística sin SMOTE con umbral 0.33, con
   seguimiento mensual de recall, tasa de rechazo y costo, y recalibración del
   umbral si cambian los costos o la tasa de default.

**Limitación principal:** el ahorro de 99.8 % frente a aprobar a todos se debe
a un target casi sin ruido; en una cartera real el ROC-AUC de un scoring es
bastante menor.

## Entregables

La carpeta [`entrega/`](entrega/) contiene lo que se sube al campus, con el
nombre que pide el docente:

- `tarea5_porrasvictor.ipynb`: copia ejecutada de `main.ipynb`.
- `dataset_riesgo_crediticio_10k.csv`: los datos, para que el notebook corra en
  Colab sin ajustar rutas.
- `environment.yml` y `requirements.txt`: el entorno.

- [x] Notebook ejecutado: [`main.ipynb`](main.ipynb)
- [x] Carpeta de entrega: [`entrega/`](entrega/)
- [ ] Subir la carpeta `entrega/` al campus
