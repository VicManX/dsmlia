# Tarea 07. Caso práctico N° 2: Predicción de fuga de clientes (churn) con redes neuronales

## Información

- **Fecha de asignación:** Semana 07
- **Fecha de entrega:** Diciembre de 2026
- **Estado:** Entregado

## Objetivo

Construir un **Perceptrón Multicapa (MLP)** en Keras/TensorFlow que prediga si un
abonado de una operadora de telecomunicaciones peruana cancelará el servicio
(`target_churn = 1`), verificar con las curvas de aprendizaje que no hay
sobreajuste y traducir sus probabilidades a una decisión de retención. El
enunciado completo está en [enunciado.md](enunciado.md).

## Requisitos del enunciado

1. `StandardScaler` en las variables numéricas y One-Hot Encoding en las
   categóricas.
2. Arquitectura:
   - capa oculta 1 con 64 a 128 neuronas ReLU y `Dropout(0.3)`;
   - capa oculta 2 con 32 neuronas ReLU y `BatchNormalization()`;
   - salida de 1 neurona sigmoide.
3. `Adam(learning_rate=0.001)`, `BinaryCrossentropy`, 50 épocas y
   `EarlyStopping(patience=5, monitor='val_loss')`.
4. Curvas *Loss vs Val_Loss* y *Accuracy vs Val_Accuracy* para diagnosticar
   sobreajuste.

## Datos

- **Archivo:** `dataset_churn_telecom_10k.csv` del docente, copiado en
  [`data/sample/dataset_churn_telecom_10k.csv`](../../data/sample/dataset_churn_telecom_10k.csv).
  Son 10,000 abonados × 10 campos, con 26.50 % de fuga.
- No hay nulos ni duplicados. `id_socio` se excluye de los predictores.

## Ejecución

`main.ipynb` se ejecuta de principio a fin desde esta carpeta (unos 4 minutos
en CPU). El entorno está descrito en [`environment.yml`](environment.yml)
(conda) y [`requirements.txt`](requirements.txt) (pip): Python 3.12 con pandas,
NumPy, matplotlib, seaborn, scikit-learn 1.10, TensorFlow 2.22 y Keras 3.16.
Las figuras se guardan en [`figures/`](figures/).

```bash
conda env create -f environment.yml
conda activate dsmlia
jupyter nbconvert --to notebook --execute --inplace main.ipynb
```

**En Google Colab** basta con abrir el notebook: TensorFlow ya viene instalado
y el notebook busca el CSV junto al notebook, en `/content` o en Drive; si no
lo encuentra, abre el cuadro para subirlo. Por eso la carpeta de entrega
incluye el CSV.

| Sección | Contenido |
|---|---|
| 1. Datos y calidad | Contraste con el diccionario; `cargos_totales` ≈ antigüedad × cargo (r = 0.9986) |
| 2. EDA vs. target | Tasa de fuga por categoría y distribución de numéricas por clase |
| 3. Partición y preprocesamiento | 60/20/20 estratificado; `ColumnTransformer` ajustado solo con train |
| 4. Línea base | Modelo nulo y regresión logística |
| 5. MLP del enunciado | Arquitectura, compilación y entrenamiento con `EarlyStopping` |
| 6. Curvas de aprendizaje | Diagnóstico de overfitting re-evaluando train en modo inferencia |
| 7. Experimentos de diseño | 128 neuronas, sin Dropout/BN y sin escalado |
| 8. Evaluación en test | Matriz de confusión, ROC y Precision-Recall frente a la logística |
| 9. Umbral de negocio | Función `evaluar_umbrales_optimos` de la sesión con costos supuestos |
| 10. Interpretación | Importancia por permutación y chequeo de separabilidad lineal |
| 11 y 12. Conclusiones | Recomendación, limitaciones y extensiones |

## Resultados

**Entrenamiento:** EarlyStopping detuvo el entrenamiento en la época 22 de 50 y
restauró los pesos de la época 17 (`val_loss` 0.0128).

<img src="figures/03_curvas_aprendizaje.png" width="900" alt="Curvas de pérdida y accuracy de train y validación">

| Diagnóstico de overfitting | Loss | Accuracy |
|---|---:|---:|
| Train según `history` (Dropout activo) | 0.0331 | 98.80 % |
| Train en modo inferencia | 0.0141 | 99.63 % |
| Validación en modo inferencia | 0.0128 | 99.65 % |

**Experimentos de diseño (validación):**

| Variante | Parámetros | `val_loss` | Accuracy |
|---|---:|---:|---:|
| **Enunciado (64 neuronas)** | 3,201 | **0.0128** | **99.65 %** |
| 128 neuronas | 6,209 | 0.0159 | 99.30 % |
| Sin Dropout ni BatchNormalization | 3,073 | 0.0203 | 99.05 % |
| Sin `StandardScaler` | 3,201 | 0.1008 | 95.55 % |

**Prueba final (2,000 clientes, 530 se van):**

| Política | ROC-AUC | Recall | FN | FP | Costo supuesto (S/) |
|---|---:|---:|---:|---:|---:|
| **MLP @ 0.30 (umbral elegido en validación)** | 0.9999 | **99.4 %** | **3** | **4** | **3,550** |
| MLP @ 0.50 | 0.9999 | 97.9 % | 11 | 2 | 11,750 |
| Regresión logística @ 0.50 | 0.9998 | 98.3 % | 9 | 5 | 9,950 |
| Ofrecer retención a todos | n/a | 100 % | 0 | 1,470 | 147,000 |
| No hacer nada | n/a | 0 % | 530 | 0 | 556,500 |

Costos supuestos: S/ 1,050 por fuga no detectada (12 meses de cargo promedio) y
S/ 100 por oferta de retención innecesaria.

## Conclusiones

1. **El MLP del enunciado funciona y no sobreajusta.** En modo inferencia,
   train y validación coinciden (pérdida 0.014 y 0.013). La curva de train
   aparece por encima de la de validación solo porque Dropout está activo
   durante el entrenamiento.
2. **No supera a la regresión logística.** Una frontera lineal clasifica mal 2
   de 10,000 clientes y hay exactamente 2,650 positivos: el target sintético es
   casi linealmente separable, igual que en la [tarea 05](../assignment_05/).
   Con estos datos, la logística es preferible en producción.
3. **El escalado es lo que más importa:** sin él la pérdida de validación es 8
   veces peor. Dropout y BatchNormalization ayudan poco, y 128 neuronas no
   mejoran a 64.
4. **El umbral aporta el mayor valor de negocio:** 0.30 reduce el costo en test
   en 70 % frente a 0.5.
5. **Factores de fuga:**
   - contrato Mes a Mes;
   - poca antigüedad;
   - tickets de soporte;
   - cargo mensual alto.

   El uso de datos no influye.

<img src="figures/07_interpretacion.png" width="900" alt="Importancia por permutación del MLP y coeficientes de la logística">

## Entregables

La carpeta [`entrega/`](entrega/) contiene lo que se sube al campus, con el
nombre que pide el docente:

- `tarea7_porrasvictor.ipynb`: copia ejecutada de `main.ipynb`.
- `dataset_churn_telecom_10k.csv`: los datos, para que el notebook corra en
  Colab sin ajustar rutas.
- `environment.yml` y `requirements.txt`: el entorno.

- [x] Notebook ejecutado: [`main.ipynb`](main.ipynb)
- [x] Carpeta de entrega: [`entrega/`](entrega/)
- [ ] Subir la carpeta `entrega/` al campus
