# Semana 11 — Analítica Predictiva y Toma de Decisiones Basada en Datos

> *El algoritmo no decide. Ustedes deciden.* Las semanas anteriores
> construyeron modelos y pipelines. Esta semana el foco es **cómo un modelo se
> convierte en una decisión**: pronosticar la demanda, validar con un
> experimento que el modelo realmente mejora el negocio y explicar cada
> predicción ante un comité o un regulador.

## Objetivos de aprendizaje

Al terminar la semana, el estudiante será capaz de:

1. Traducir un objetivo de negocio (OKR) en un KPI analítico y una regla
   operativa coherentes entre sí, empezando por el recall que exige el
   objetivo.
2. Elegir entre ARIMA/SARIMAX, Prophet y LSTM según el patrón de la serie, el
   horizonte y la interpretabilidad necesaria.
3. Evaluar pronósticos con líneas base, un piso de error y backtest con origen
   móvil, comparando todos los modelos con la misma información.
4. Diseñar un A/B test: tamaño de muestra y potencia, chequeo de SRM,
   intervalos de confianza y los riesgos de mirar el p-valor cada día.
5. Distinguir las medidas de importancia de variables (impureza, *gain*,
   *weight*, permutación, SHAP) y leer una explicación SHAP local en log-odds.
6. Separar explicabilidad de causalidad y de equidad, y auditar las decisiones
   de un modelo por grupo.

## Ruta de la semana

```mermaid
flowchart LR
    T["0. Teoría<br>material/s11_pde_dsmlia.md"] --> L["1. Laboratorio guiado<br>main.ipynb"]
    L --> R["2. Notebooks del<br>docente"]
    R --> E["3. Ejercicios<br>propuestos"]
    classDef paso fill:#94F8FD,stroke:#1B1B2D,color:#13121D
    class L paso
```

| Orden | Actividad | Material | Resultado esperado |
|---:|---|---|---|
| 0 | Estudiar la teoría de la sesión | [material/s11_pde_dsmlia.md](material/s11_pde_dsmlia.md) | Vocabulario: OKR, KPI, umbral, ARIMA, SARIMAX, Prophet, LSTM, A/B test, champion/challenger, XAI, SHAP |
| 1 | Ejecutar el laboratorio guiado | [main.ipynb](main.ipynb) | Pronósticos con líneas base y backtest, A/B con potencia y peeking, XAI de crédito con auditoría |
| 2 | Revisar los notebooks del docente | [Forecasting + XAI](material/s11_notebook1_forecasting_arima_prophet_lstm_xai.ipynb), [A/B + XAI](material/s11_notebook2_ab_testing_experimentacion_xai.ipynb) y [tutorial de series](material/s11_tutorial_series_tiempo_arima_sarimax_prophet_lstm.ipynb) | Identificar qué comparaciones y qué cifras de sus informes no se sostienen |
| 3 | Resolver los ejercicios | Final de [main.ipynb](main.ipynb) | Umbral por costo, feriados, LSTM con calendario, exógenas pronosticadas, prueba secuencial y proxies |

Esta semana **no tiene tarea**.

## Temas

1. De la estrategia a la matemática: OKR, KPI analítico y regla de despliegue.
2. Planeamiento de la demanda: matriz de decisión ARIMA/SARIMAX, Prophet y
   LSTM/DeepAR.
3. Redes LSTM: compuertas de olvido, entrada y salida.
4. Modelos predictivos en negocio: churn, rotación de personal y
   mantenimiento predictivo.
5. Ranking de variables en riesgo crediticio con XGBoost.
6. A/B testing en producción: champion vs challenger.
7. Poder predictivo vs transparencia; XAI con SHAP a nivel de cliente.
8. Arquitectura Medallion como base de la analítica predictiva.
9. Caso: forecasting omnicanal para el quiebre de stock en retail peruano.

## Apuntes

- **El umbral sale del objetivo.** La reducción de churn es aproximadamente
  recall × eficacia de la campaña. Con un modelo calibrado de AUC 0.80, la
  regla "score ≥ 75%" de la diapositiva 2 tiene recall de 12.9% y no alcanza un
  OKR de −15% con ninguna eficacia posible.
- **Toda métrica de pronóstico necesita referencia.**
  - Una **línea base**: el ingenuo (repetir el último valor) o el ingenuo
    estacional (repetir la última semana).
  - Un **piso**: en datos sintéticos, el error del oráculo que conoce la señal
    verdadera.
  - Un **backtest con origen móvil**, que repite la evaluación desde varios
    cortes.
- **Misma información para todos.** Un modelo que pronostica un día con los
  valores reales del test no se compara con otro que pronostica 200 días a
  ciegas. Tampoco se pronostica con los valores futuros de las exógenas, que no
  se conocen al momento de pronosticar.
- **A/B testing.** Se fija el tamaño de muestra antes de empezar. El split
  desigual (90/10) reduce el riesgo, pero exige más muestra. El SRM se revisa
  antes que la conversión. Se reporta el intervalo de confianza de la métrica
  de decisión (ingreso por usuario asignado). Mirar el p-valor cada día y
  detenerse al primer p < 0.05 infla los falsos positivos.
- **Importancia ≠ causalidad ≠ equidad.** La importancia por impureza favorece
  variables continuas. *Gain*, *weight*, *cover*, permutación y SHAP dan
  rankings distintos. SHAP explica el modelo, no el mundo. La equidad se audita
  sobre las decisiones (por ejemplo, con la regla de los cuatro quintos), porque
  una variable sin importancia puede actuar a través de proxies.
- **Lecciones del laboratorio.**
  - En la serie de InkaMarket del notebook 1, SARIMAX con términos de Fourier
    (RMSE 77.0) y Prophet (80.4) llegan al piso del ruido (77.0). ARIMA(2,1,2)
    (463.4) es peor que repetir la última semana (421.1).
  - La LSTM del docente se evalúa a un paso con los datos reales. En igualdad
    de condiciones queda, según la semilla, entre 89.1 y 110.0: el rango de
    ARIMA (103.3) y del ingenuo estacional (109.1). En modo recursivo su error
    es entre 4 y 9 veces el de Prophet.
  - Las plantillas de informe de los notebooks 1 y 2 traen cifras que la
    ejecución no reproduce (detalle en [main.ipynb](main.ipynb), secciones 4 y
    5.1).

## Archivos de trabajo

| Archivo | Ubicación | Origen |
|---|---|---|
| Teoría transcrita | [material/s11_pde_dsmlia.md](material/s11_pde_dsmlia.md) | `S11_PDE_DSMLIA.pdf` (diapositivas en imagen, transcritas) |
| Notebook del docente: forecasting + XAI | [material/s11_notebook1_forecasting_arima_prophet_lstm_xai.ipynb](material/s11_notebook1_forecasting_arima_prophet_lstm_xai.ipynb) | `S11_notebook1_forecasting_arima_prophet_lstm_xai.ipynb`, sin cambios |
| Notebook del docente: A/B testing + XAI | [material/s11_notebook2_ab_testing_experimentacion_xai.ipynb](material/s11_notebook2_ab_testing_experimentacion_xai.ipynb) | `S11_notebook2_ab_testing_experimentacion_xai.ipynb`, sin cambios |
| Tutorial del docente: series de tiempo | [material/s11_tutorial_series_tiempo_arima_sarimax_prophet_lstm.ipynb](material/s11_tutorial_series_tiempo_arima_sarimax_prophet_lstm.ipynb) | `S11_Tutorial_Series_Tiempo_ARIMA_SARIMAX_Prophet_LSTM.ipynb`, sin cambios |
| Dataset de crédito | [data/sample/dataset_riesgo_crediticio_10k.csv](../../data/sample/dataset_riesgo_crediticio_10k.csv) | Del docente (sintético), el mismo de la [tarea 05](../../assignments/assignment_05/) |
| Laboratorio guiado | [main.ipynb](main.ipynb) | Elaboración propia |
| Figuras del laboratorio | [figures/laboratorio/](figures/laboratorio/) | Generadas por `main.ipynb` |

Los notebooks del docente no traen salidas y empiezan con una celda
`!pip install` pensada para Colab. **No la ejecutes en tu entorno local**: en
una máquina con Anaconda, ese `pip` instala en el entorno base (torch con CUDA
pesa varios GB) y puede actualizar numpy a la versión 2, lo que rompe pandas en
ese entorno. Instala las dependencias en un entorno virtual propio.

En el notebook 2, las fórmulas `$\alpha$` y `$\beta$` aparecen rotas (`lpha`,
`eta`). En el archivo original, `\a` y `\b` se guardaron como caracteres de
control. La copia se conserva sin cambios.

## Desarrollo

`main.ipynb` se ejecuta de principio a fin desde esta carpeta en **unos tres
minutos** en CPU (la mayor parte es entrenar la LSTM con seis semillas). Requiere pandas, scikit-learn, statsmodels, Prophet, SHAP,
XGBoost, PyTorch y matplotlib (probado con statsmodels 0.15, Prophet 1.5,
SHAP 0.51, XGBoost 3.2, PyTorch 2.15 para CPU y scikit-learn 1.9). Los datos
de InkaMarket y del checkout de InkaCorp se regeneran con el mismo código y
semilla de los notebooks del docente.

| Sección | Contenido |
|---|---|
| 1 | Del OKR al umbral: recall, precisión y accuracy de un modelo calibrado con AUC 0.80 |
| 2 | Serie de InkaMarket: estacionalidad real, siete pronósticos a 200 días, comparación a un paso y variabilidad de la LSTM por semilla |
| 3 | Backtest con origen móvil y SARIMAX con exógenas futuras vs realistas (macrodatos de EE.UU.) |
| 4 | Importancia por impureza, permutación y SHAP en el Random Forest con rezagos |
| 5 | A/B testing: plantilla vs ejecución, intervalos, potencia del 90/10, SRM, peeking y la "XAI" del notebook 2 |
| 6 | XAI en crédito: cinco importancias, explicación local en log-odds, logística vs XGBoost y auditoría por región |
| 7–8 | Conclusiones y ejercicios |

| Resultado | Valor |
|---|---|
| Recall con la regla "score ≥ 75%" (AUC 0.80) | 12.9 % |
| RMSE a 200 días: oráculo / SARIMAX + Fourier / Prophet / ARIMA(2,1,2) | 77.0 / 77.0 / 80.4 / 463.4 |
| RMSE a 200 días de la LSTM recursiva (6 semillas) | 302 a 721 |
| RMSE a un día: LSTM del docente (6 semillas) / ingenuo estacional / Prophet | 89.1 a 110.0 / 109.1 / 80.4 |
| RMSE medio en backtest (5 orígenes, 28 días): SARIMAX + Fourier / Prophet / ARIMA | 79.5 / 84.1 / 132.3 |
| SARIMAX del PIB: exógenas futuras / sin exógenas / exógenas congeladas | 177.7 / 199.6 / 1,748.1 |
| `day_of_week` en el Random Forest: impureza (RF del docente) / SHAP (la plantilla dice 25 %) | 1.0 % / 4.8 % |
| Δ conversión del A/B (IC95 %) / efecto simulado / repeticiones con Δ ≥ 5.90 pp | +5.90 pp [+4.39, +7.41] / +3.7 pp / 0.3 % de 300 |
| Muestra para 3.2 % vs 4.8 %: 50/50 / 90/10 | 4,663 / 12,953 |
| Falsos positivos en A/A: mirando al final / deteniéndose al primer p < 0.05 | 4.9 % / 24.9 % |
| AUC del modelo de conversión / de la probabilidad real | 0.543 / 0.547 |
| Edad + región en la importancia de XGBoost: *gain* / *weight* / SHAP | 2.2 % / 9.8 % / 1.4 % |
| ROC-AUC crédito: logística / XGBoost | 1.0000 / 0.9992 |
| Cociente de aprobación mínima / máxima por región | 0.88 |

<img src="figures/laboratorio/02_pronostico_200_dias.png" width="900" alt="Pronósticos a 200 días de cinco modelos frente a las ventas reales">

<img src="figures/laboratorio/05_importancias_credito.png" width="900" alt="Tres rankings de importancia del mismo XGBoost de riesgo crediticio">

## Dudas o pendientes

- [ ] Resolver los ejercicios propuestos al final de `main.ipynb`.
- [ ] Repetir la sección 2 con una serie real (por ejemplo, el CO₂ del
      tutorial) y comparar el ranking de modelos.

## Recursos

- [Hyndman y Athanasopoulos, *Forecasting: Principles and Practice* (3.ª ed.)](https://otexts.com/fpp3/)
- [Prophet: documentación](https://facebook.github.io/prophet/)
- [statsmodels: SARIMAX](https://www.statsmodels.org/stable/generated/statsmodels.tsa.statespace.sarimax.SARIMAX.html)
- [SHAP: documentación](https://shap.readthedocs.io/)
- [scikit-learn: importancia por permutación](https://scikit-learn.org/stable/modules/permutation_importance.html)
- [Evan Miller, *How Not To Run an A/B Test*](https://www.evanmiller.org/how-not-to-run-an-ab-test.html)
- Kohavi, Tang y Xu, *Trustworthy Online Controlled Experiments* (Cambridge University Press, 2020).

## Tareas relacionadas

- Ninguna esta semana.
