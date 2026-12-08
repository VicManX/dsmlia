# Sesión 11: Analítica Predictiva y Toma de Decisiones Basada en Datos

> Transcripción de `S11_PDE_DSMLIA.pdf` (15 diapositivas). Las diapositivas son imágenes. El texto se transcribió literalmente, los diagramas y gráficos se rehicieron en Mermaid o en tablas y las ilustraciones se conservan como imagen. La marca de agua "Gemini Notebook" de cada pie se omite.

---

## Diapositiva 1 — Portada

<img src="../figures/s11_pde_dsmlia/slide_01.jpg" width="720">

SESIÓN 11 / PROGRAMA DE ESPECIALIZACIÓN EN DATA SCIENCE

**Analítica Predictiva y Toma de Decisiones Basada en Datos**

Forecasting, Modelos Predictivos, A/B Testing, XAI y Despliegue End-to-End

---

## Diapositiva 2 — De la Estrategia a la Matemática

<img src="../figures/s11_pde_dsmlia/slide_02.jpg" width="720">

```mermaid
flowchart LR
    D["<b>El Lenguaje del Directorio</b><br/>Objetivo de Negocio (OKR):<br/>Reducir la pérdida de cartera (Churn)<br/>de clientes corporativos en 15% para el Q4."]
    A["<b>El Lenguaje del Algoritmo</b><br/>KPI Analítico:<br/>Maximizar Precisión Global (Accuracy)<br/>y Tasa de Sensibilidad (Recall)<br/>superando el 0.80 ROC-AUC."]
    R["<b>Regla Operativa (Deploy):</b><br/>Si el Score de Probabilidad ≥ 75% →<br/>Disparar automáticamente campaña de retención."]
    D <--> A
    D --> R
    A --> R
```

---

## Diapositiva 3 — Planeamiento de la Demanda: Matriz de Decisión Analítica

| | ARIMA / SARIMAX | Prophet (Meta) | LSTM / DeepAR (NN) |
|---|---|---|---|
| **Complejidad y Costo** | Baja | Moderada | Muy Alta |
| **Caso de Uso / Poder Predictivo** | Patrones estables, tendencia lineal. | Efectos de días festivos, estacionalidad múltiple, outliers. | Dinámicas complejas multi-SKU, sensores IoT en tiempo real. |
| **Interpretabilidad para Gerencia** | Muy Alta (Ecuación explícita) | Alta (Descomposición aditiva) | Baja (Caja Negra, requiere XAI) |

---

## Diapositiva 4 — Redes LSTM: Diseñando la Memoria a Largo Plazo

<img src="../figures/s11_pde_dsmlia/slide_04.jpg" width="720">

```mermaid
flowchart LR
    C(["LSTM cell state"])
    F["<b>Forget Gate</b><br/>(Válvula de Olvido)<br/>Descarta ruido histórico y datos<br/>estacionales irrelevantes del pasado."]
    I["<b>Input Gate</b><br/>(Válvula de Entrada)<br/>Selecciona qué nueva señal del mercado<br/>merece inyectarse a la cinta de memoria."]
    O["<b>Output Gate</b><br/>(Válvula de Salida)<br/>Combina la memoria histórica purificada +<br/>la entrada presente para emitir el pronóstico."]
    C --> F --> C
    I --> C
    C --> O
```

**Capacidad Única:** Evita la amnesia del gradiente. Ideal para detectar degradaciones sutiles a lo largo de meses financieros que el Max Pooling destruiría.

---

## Diapositiva 5 — Modelos Predictivos: Casos de Uso Críticos

| Churn de Clientes (Banca / Telecom) | Rotación de Personal (HR Analytics) | Mantenimiento Predictivo (Industria / Minería) |
|---|---|---|
| **Mecánica:** Predicción probabilística de fuga a 30 días. | **Mecánica:** Riesgo de vuelo (Flight Risk) del talento clave. | **Mecánica:** Visión Computacional (CNN) y sensores IoT en líneas de producción. |
| **Foco Comercial:** Maximizar Recall (Sensibilidad) para no dejar escapar a ningún cliente VIP que esté considerando irse. | **Foco Comercial:** Retención proactiva evaluando clima laboral y competitividad salarial antes de la carta de renuncia. | **Foco Comercial:** 99.2% de Precisión; eliminación total de paradas no programadas y devoluciones masivas. |

---

## Diapositiva 6 — Diseccionando el Riesgo Crediticio: Ranking de Variables (XGBoost)

<img src="../figures/s11_pde_dsmlia/slide_06.jpg" width="720">

Gráfico de barras horizontales (valores tal como aparecen; la diapositiva no indica la métrica de importancia):

| Variable | Importancia |
|---|---:|
| Reporte_Infocorp_Deficiente | 2.71 |
| Ratio_Endeudamiento_>50% | 2.28 |
| Ingreso_Mensual | 0.55 |
| Edad del Solicitante | 0.04 |
| Variables Regionales (Lima/Provincia) | < 0.01 |

**Hallazgo Estratégico:** Las variables demográficas (edad, región) aportan menos del 5% del poder predictivo. El verdadero riesgo reside matemática y exclusivamente en la capacidad de pago y el comportamiento histórico (Infocorp).

---

## Diapositiva 7 — A/B Testing: El Método Científico en Producción

*No basta con alto Accuracy en el laboratorio; el valor real se valida empíricamente.*

```mermaid
flowchart LR
    T(("Tráfico de<br/>Clientes"))
    C["Grupo Control<br/>(90%)"] --> RC["Regla<br/>Manual/Tradicional"]
    V["Grupo Variante<br/>(10%)"] --> RV["Modelo XGBoost"]
    T --> C
    T --> V
    RC --> F
    RV --> F
    F["<b>Financial Impact</b><br/>Grupo Control (Champion): Tasa de Conversión = 3.2%<br/>Grupo Variante (Challenger): Tasa de Conversión = 4.8%<br/><b>Resultado: +50% ROI incremental<br/>demostrado estadísticamente (p &lt; 0.05).</b>"]
```

---

## Diapositiva 8 — El Dilema del Algoritmo: Poder vs. Transparencia

<img src="../figures/s11_pde_dsmlia/slide_08.jpg" width="720">

Entidades regulatorias (SBS, INDECOPI) y la Ley de Protección de Datos (Ley 29733) exigen entender el por qué de una decisión de negocio, prohibiendo el uso de cajas negras opacas en rechazos de crédito.

Gráfico: eje X "Complejidad Tecnológica", eje Y "Desempeño". La curva **Poder Predictivo** sube de Regresión Lineal a Random Forest, XGBoost y Deep Learning; la curva **Transparencia / Interpretabilidad** baja en el mismo recorrido.

**El Desafío Ejecutivo:** ¿Cómo retenemos el máximo poder predictivo del ensamble sin perder la explicabilidad ante una auditoría?

---

## Diapositiva 9 — Abriendo la Caja Negra: IA Explicable (XAI - SHAP)

<img src="../figures/s11_pde_dsmlia/slide_09.jpg" width="720">

*Justificación algorítmica matemática a nivel de cliente individual.*

Score de Predicción, con contribuciones:

| Contribución | Variable (valor) |
|---:|---|
| +0.8 | Infocorp = CPP |
| +0.4 | Ratio Deuda = 0.65 |
| −0.3 | Antigüedad = 10 años |

El algoritmo no denegó el crédito por un sesgo ciego. Lo denegó por estos pesos exactos, permitiendo a la gerencia auditar, explicar y justificar éticamente cada decisión automática.

---

## Diapositiva 10 — La Línea de Ensamblaje: Arquitectura Medallion

```mermaid
flowchart LR
    S[("Fuentes")] --> B["<b>Capa Bronce</b><br/>(Crudos)<br/>Ingesta ELT sin procesar<br/>(Data Lake / AWS S3)."]
    B --> P["<b>Capa Plata</b><br/>(Limpios)<br/>Limpieza, deduplicación y<br/>tratamiento de nulos (Apache Spark)."]
    P --> O["<b>Capa Oro</b><br/>(Business-Ready)<br/>Modelado Dimensional Kimball.<br/>Única Fuente de Verdad (SSOT)<br/>para el entrenamiento algorítmico."]
    O --> ML["ML"]
    O --> BI["BI"]
```

*Garbage In, Garbage Out.* Sin ingeniería de datos sólida en la base, la IA predictiva corporativa es matemáticamente imposible.

---

## Diapositiva 11 — Caso de Estudio: El Quiebre Logístico en Retail Perú

<img src="../figures/s11_pde_dsmlia/slide_11.jpg" width="720">

**Contexto:** Expansión agresiva de cadena de supermercados en provincias (Arequipa, Trujillo, Piura, Cusco).

**El Impacto Financiero:** Falsos positivos de inventario en el sistema de Lima. Quiebres de stock en góndolas regionales, pérdida directa de ventas y destrucción de la lealtad del cliente.

**El Estatus Quo (El Dolor):** Silos de información desconectados entre Cajas Registradoras (POS) y el Sistema Logístico (ERP). Genera una latencia de datos de 48 horas.

---

## Diapositiva 12 — Solución: Forecasting Predictivo Omnicanal

<img src="../figures/s11_pde_dsmlia/slide_12.jpg" width="720">

```mermaid
flowchart LR
    F1["<b>Fase 1: Ingesta Acelerada</b><br/>Procesamiento distribuido masivo<br/>reduciendo la latencia de 48 horas a ≤ 1 hora."]
    F2["<b>Fase 2: Motor de IA (Agentes LSTM/Ensamble)</b><br/>Procesamiento autónomo de series de tiempo para<br/>10,000 SKUs en paralelo, captando estacionalidades,<br/>promociones y canibalización."]
    F3["<b>Fase 3: Intervención Proactiva</b><br/>El algoritmo emite una alerta predictiva de probabilidad<br/>de desabastecimiento días antes de que la góndola quede<br/>físicamente vacía, gatillando el despacho automático."]
    F1 --> F2 --> F3
```

---

## Diapositiva 13 — El Valor del Despliegue en Producción (ROI)

| 3.5% | S/ 45.2M | +15% |
|---|---|---|
| Tasa de Quiebre de Stock (Minimizada y controlada) | Volumen Total de Ventas Estabilizadas | Incremento de Precisión vs. reglas manuales de almacén. |

La Inteligencia Artificial deja de ser un experimento de laboratorio y se convierte en el núcleo operativo y financiero de la cadena de suministro.

---

## Diapositiva 14 — Ecosistema Completo de la Analítica Avanzada

```mermaid
flowchart TB
    C(("Toma de<br/>Decisiones<br/>Basada en Datos"))
    G["<b>Gobernanza (Capa Gold)</b><br/>Nadie confía en una predicción incomprensible<br/>sobre datos dudosos. Todo parte de una<br/>única fuente de verdad."]
    M["<b>Machine Learning (LSTM / XGBoost)</b><br/>El núcleo algorítmico que capta patrones<br/>predictivos y series temporales complejas."]
    E["<b>Experimentación (A/B Testing)</b><br/>Validación empírica del ROI del<br/>algoritmo contra el status quo."]
    T["<b>Transparencia Ética (XAI / SHAP)</b><br/>Cumplimiento regulatorio, explicando<br/>el por qué a los directivos."]
    G --> M --> E --> T --> G
    G --- C
    M --- C
    E --- C
    T --- C
```

---

## Diapositiva 15 — Cierre

<img src="../figures/s11_pde_dsmlia/slide_15.jpg" width="720">

**El Algoritmo no decide. Ustedes deciden.**

Bienvenidos a la frontera operativa de la Inteligencia Artificial.

→ **Iniciar Laboratorio Práctico:** Despliegue en Código de Pipeline End-to-End. *(Código QR en la diapositiva; no se transcribe.)*
