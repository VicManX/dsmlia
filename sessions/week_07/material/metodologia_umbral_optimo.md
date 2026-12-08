UNALM PDE — DATA SCIENCE, MACHINE LEARNING E INTELIGENCIA ARTIFICIAL

# Metodología Paso a Paso: Determinación del Umbral Óptimo (Threshold Tuning)

Guía metodológica, estadística y de negocio para optimizar la frontera de decisión probabilística en clasificación supervisada.

## 1. JUSTIFICACIÓN Y FUNDAMENTO TEÓRICO

En problemas de clasificación supervisada con datasets desbalanceados (ej. riesgo crediticio con 18% de mora, detección de fraude o diagnóstico médico), el umbral de decisión predeterminado de `t = 0.50` genera evaluaciones altamente deficientes, derivando en un *Recall* excesivamente bajo. La optimización del umbral (*Threshold Tuning*) evalúa la distribución continua de probabilidades fuera de muestra para fijar el corte de decisión según la métrica técnica u objetivo financiero del negocio.

## 2. FLUJO METODOLÓGICO DE 5 PASOS

```mermaid
flowchart TD
    P1["1. Generación de Probabilidades<br/>Continuas Out-of-Sample"] --> P2["2. Barrido Fino del Umbral<br/>(Grid Search de t)"]
    P2 --> P3["3. Cómputo de Matriz de Confusión<br/>y Métricas Derivadas"]
    P3 --> P4["4. Selección del Criterio<br/>de Optimización"]
    P4 --> P5["5. Despliegue y Sistema de<br/>Matriz de Enrutamiento"]
```

**1. Generación de Probabilidades Continuas Out-of-Sample**
Entrenar el algoritmo y extraer las probabilidades continuas `y_proba = P(Y=1|X) ∈ [0, 1]` únicamente sobre el conjunto de validación o prueba (Test set). **Regla:** Nunca calibrar umbrales sobre el conjunto de entrenamiento.

**2. Barrido Fino del Umbral (Grid Search de t)**
Definir un rango de evaluación iterativo para la frontera probabilística en el intervalo `t ∈ [0.01, 0.99]` con un paso infinitesimal de `Δt = 0.01` (99 evaluaciones secuenciales).

**3. Computo de Matriz de Confusión y Métricas Derivadas**
Para cada umbral *t*, binarizar las predicciones (`y_pred = (y_proba ≥ t)`) y calcular los cuatro cuadrantes: Verdaderos Positivos (TP), Falsos Positivos (FP), Verdaderos Negativos (TN) y Falsos Negativos (FN).

**4. Selección del Criterio de Optimización**
Evaluar los resultados bajo una de las dos vertientes metodológicas estructuradas:

| A. Enfoque Técnico Estadístico | B. Enfoque Financiero (Matriz de Costos) |
|---|---|
| **Máximo F1-Score:** Punto de equilibrio armónico entre Precisión y Recall. | **Costo Falso Negativo (C_FN):** Pérdida de capital (ej. S/. 3,500 en mora). |
| **Índice J de Youden (Curva ROC):** Maximiza la diferencia entre Sensibilidad y Falsos Positivos. | **Costo Falso Positivo (C_FP):** Costo de oportunidad (ej. S/. 250 margen no ganado). |
| `J(t) = Sensibilidad(t) - FPR(t)` | `Costo_Total(t) = (FN(t) · C_FN) + (FP(t) · C_FP)` |
| `t_opt = argmax [ 2 · (Prec · Rec) / (Prec + Rec) ]` | `t_opt = argmin [ Costo_Total(t) ]` |

**5. Despliegue y Sistema de Matriz de Enrutamiento**
Implementar el umbral óptimo seleccionado en producción o estructurar un esquema de *doble umbral* (Banda de Automatización Directa para certidumbres altas vs. Banda de Auditoría Humana para certidumbres intermedias).

<sub>Guía Metodológica de Machine Learning — UNALM PDE — Página 1 de 2</sub>

---

## 3. ALGORITMO DE IMPLEMENTACIÓN ESTÁNDAR EN PYTHON

> El código del PDF aparece en una sola línea continua; aquí se restituyen los saltos de línea y la indentación.

```python
import numpy as np
import pandas as pd

def evaluar_umbrales_optimos(y_real, y_proba, costo_fn=3500, costo_fp=250):
    umbrales = np.linspace(0.01, 0.99, 99)
    registros = []
    for t in umbrales:
        y_pred = (y_proba >= t).astype(int)
        TP = np.sum((y_real == 1) & (y_pred == 1))
        FP = np.sum((y_real == 0) & (y_pred == 1))
        FN = np.sum((y_real == 1) & (y_pred == 0))
        TN = np.sum((y_real == 0) & (y_pred == 0))
        recall = TP / (TP + FN) if (TP + FN) > 0 else 0
        precision = TP / (TP + FP) if (TP + FP) > 0 else 0
        f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        costo_total = (FN * costo_fn) + (FP * costo_fp)
        registros.append({'Umbral': round(t, 2),
                          'Precision': round(precision, 4),
                          'Recall': round(recall, 4),
                          'F1_Score': round(f1, 4),
                          'Costo_PEN': costo_total})
    df = pd.DataFrame(registros)
    optimo_f1 = df.loc[df['F1_Score'].idxmax()]
    optimo_costo = df.loc[df['Costo_PEN'].idxmin()]
    return optimo_f1, optimo_costo
```

## 4. MATRIZ COMPARATIVA DE UMBRALES Y MÉTRICAS

| Configuración de Umbral | Recall (Sensibilidad) | Precision | Falsos Negativos (FN) | Falsos Positivos (FP) | Impacto de Negocio |
|---|---|---|---|---|---|
| Umbral Conservador (t = 0.50) | Bajo (26% - 31%) | Alto (70% - 74%) | Muy Alto (Pérdidas severas) | Bajo | Rechazo innecesario de la métrica de riesgo; fugas de capital en mora. |
| Umbral Óptimo F1 (t ≈ 0.35) | Balanceado (60% - 70%) | Moderado (55% - 65%) | Controlado | Moderado | Punto de equilibrio técnico ideal para clasificación estandarizada. |
| Umbral Financiero (t ≈ 0.22) | Alto (75% - 85%) | Aceptable (40% - 50%) | Mínimo | Incrementado | **Minimiza la pérdida económica total** en cartera crediticia. |

<sub>Guía Metodológica de Machine Learning — UNALM PDE — Página 2 de 2</sub>
