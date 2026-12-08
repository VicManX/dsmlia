UNALM - PDE Data Science, ML e IA | Caso Práctico N° 1

# Evaluación de Riesgo Crediticio (Clasificación Supervisada)

**Descripción General:** Este conjunto de datos sintéticos (`dataset_riesgo_crediticio_10k.csv`) consta de 10,000 registros simulate el perfil financiero y morosidad de solicitantes de préstamos de consumo en el mercado crediticio peruano. El objetivo es entrenar un modelo supervisado de clasificación binaria para predecir si un cliente incurrirá en incumplimiento de pago (Default = 1).

## 1. Estructura de Variables del Dataset

| Variable | Tipo | Rango / Categorías | Descripción Técnica y de Negocio |
|---|---|---|---|
| `id_cliente` | Entero | 10001 - 20000 | Identificador único correlativo de la solicitud. |
| `ingreso_mensual_pen` | Continuo | S/ 1,025 - S/ 12,000 | Ingreso neto mensual expresado en Soles (PEN). Normalizado con sueldo mínimo. |
| `edad` | Entero | 21 - 65 años | Edad biológica del solicitante al momento de la evaluación. |
| `ratio_endeudamiento` | Continuo | 0.10 - 0.85 (10% - 85%) | Proporción del ingreso mensual comprometido en cuotas de deuda actual. |
| `linea_credito_solicitada` | Continuo | S/ 2,000 - S/ 30,000 | Monto de crédito solicitado a la entidad financiera. |
| `historico_morosidad_6m` | Entero | 0 - 6 atrasos | Número de veces que incurrió en atrasos (>30 días) en los últimos 6 meses. |
| `reporte_infocorp` | Categórico | Normal, CPP, Deficiente | Calificación en la Central de Riesgos (CPP: Con Problemas Potenciales). |
| `region` | Categórico | Lima, Arequipa, La Libertad, Piura, Cusco, Junín, Lambayeque, Ancash | Región geográfica del domicilio fiscal del solicitante. |
| `tipo_empleo` | Categórico | Dependiente, Independiente, Informal | Situación laboral declarada y sustentada. |
| **`target_default`** | **Binario (Target)** | 0 (Buen pagador), 1 (Default >90 días) | **Variable Objetivo.** Proporción desbalanceada (~18.5% en Default). |

<sub>UNALM - PDE Data Science, Machine Learning e Inteligencia Artificial — Página 1 de 2</sub>

---

## 2. Requerimientos Prácticos del Laboratorio

1. **Preprocesamiento de Datos:** Construir un `ColumnTransformer` en Scikit-Learn que aplique `StandardScaler` a variables numéricas continuas y `OneHotEncoder(drop='first')` a categóricas.
2. **Manejo de Desbalance de Clases:** Evaluar el impacto de aplicar SMOTE en el subconjunto de entrenamiento (`X_train`) versus el ajuste de umbrales (Threshold Tuning). Recuerde que SMOTE nunca debe aplicarse sobre el conjunto de prueba (`X_test`).
3. **Modelamiento Comparativo:** Entrenar e iterar al menos 3 algoritmos: Regresión Logística, Random Forest Classifier y XGBoost Classifier. Realizar 5-Fold Stratified Cross-Validation.
4. **Evaluación de Negocio:** Seleccionar el modelo en base al área bajo la curva ROC-AUC y optimizar el F1-Score/Recall para la clase 1, minimizando la tasa de Falsos Negativos (pérdida directa de capital).

> **Nota Metodológica del Programa:** Un Falso Negativo (aprobar un crédito a un cliente que entra en Default) cuesta en promedio 14 veces más que un Falso Positivo (rechazar a un buen pagador). Se requiere fundamentar la selección del modelo priorizando la minimización del costo acumulado del negocio.

<sub>UNALM - PDE Data Science, Machine Learning e Inteligencia Artificial — Página 2 de 2</sub>
