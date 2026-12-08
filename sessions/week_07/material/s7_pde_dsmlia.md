# Sesión 07: Deep Learning e IA Avanzada

> Transcripción de `S7_PDE_DSMLIA.pdf` (15 diapositivas). Las diapositivas son imágenes; el texto se transcribió literalmente, los diagramas se rehicieron en Mermaid o en tablas y las ilustraciones se conservan como imagen.

---

## Diapositiva 1 — Portada

<img src="../figures/s7_pde_dsmlia/slide_01.jpg" width="720">

**SESIÓN 07: DEEP LEARNING E IA AVANZADA**
CONSTRUYENDO LA FÁBRICA COGNITIVA PARA DATOS NO ESTRUCTURADOS

*Rótulos del gráfico:* Tensor Matrix Core Unit · High-Speed Interconnect Fabric · Data Activation Pathway (Industrial Blue) · Structural Truss Framework · Processing Engine Base Assembly · Multi-Layered Compute Modules.

PROGRAMA DE ESPECIALIZACIÓN EN DATA SCIENCE E IA | OCTUBRE 2026

---

## Diapositiva 2 — El Salto Cuántico hacia lo No Estructurado

<img src="../figures/s7_pde_dsmlia/slide_02.jpg" width="720">

```mermaid
flowchart LR
    subgraph ML["ML TRADICIONAL"]
        direction LR
        A1["Datos tabulares"] --> A2["Feature engineering<br/>manual"] --> A3["Algoritmo<br/>(XGBoost)"] --> A4["Predicción"]
    end
    subgraph DL["DEEP LEARNING"]
        direction LR
        B1["Datos no estructurados<br/>crudos"] --> B2["Fábrica cognitiva<br/>(extracción autónoma)"] --> B3["Predicción<br/>end-to-end"]
    end
```

---

## Diapositiva 3 — Anatomía de la Red Neuronal Artificial

<img src="../figures/s7_pde_dsmlia/slide_03.jpg" width="720">

```mermaid
flowchart LR
    E["Sensores<br/>(capa de entrada):<br/>recepción de señales crudas"] -- "Pesos (W):<br/>multiplicadores de importancia" --> O["Filtros de procesamiento<br/>(capas ocultas):<br/>extracción de patrones"]
    O --> S["Decisión<br/>(capa de salida):<br/>predicción final"]
```

---

## Diapositiva 4 — La Chispa de la No-Linealidad

<img src="../figures/s7_pde_dsmlia/slide_04.jpg" width="720">

| Panel | Texto |
|---|---|
| Superior | **Sin activación: linealidad pura = regresión lineal** |
| Central | **Las válvulas: ReLU, Sigmoide, Tanh** (ReLU: interruptor ON/OFF con salida 0 para negativos; Sigmoide: perilla de 0 a 1; Tanh: salida de −1 a +1) |
| Inferior | **Con activación: adaptación a la complejidad** |

---

## Diapositiva 5 — Aprendiendo del Choque con la Realidad

<img src="../figures/s7_pde_dsmlia/slide_05.jpg" width="720">

```mermaid
flowchart LR
    F["1. Forward Pass (Intuición):<br/>Generación de predicción"] --> L["2. Loss Function (El Error):<br/>Choque con la realidad"]
    L --> B["3. Backward Pass (Corrección):<br/>Ajuste milimétrico de pesos"]
    B --> F
```

---

## Diapositiva 6 — TensorFlow y Keras: El estándar de despliegue industrial

<img src="../figures/s7_pde_dsmlia/slide_06.jpg" width="720">

- **Paradigma:** Construcción secuencial y modular
- **Origen:** Google Brain (Producción a escala)
- **Fortaleza Principal:** Despliegue masivo (Servidores, IoT, TF Lite)
- **Uso Ideal:** Producción comercial rápida, estable y escalable

---

## Diapositiva 7 — PyTorch: El motor detrás de la innovación en IA

<img src="../figures/s7_pde_dsmlia/slide_07.jpg" width="720">

- **Paradigma:** Grafo dinámico (Define-by-Run)
- **Origen:** Meta FAIR
- **Fortaleza Principal:** Flexibilidad absoluta y depuración transparente
- **Uso Ideal:** Investigación avanzada, prototipado e IA Generativa

---

## Diapositiva 8 — Matriz de Decisión: ¿TensorFlow o PyTorch?

| Dimensión Estratégica | TensorFlow / Keras | PyTorch |
|---|---|---|
| Curva de Aprendizaje | Suave (API Keras intuitiva) ● | Moderada (Requiere más código base) |
| Paradigma de Ejecución | Grafo Estático (Optimización previa) | Grafo Dinámico (Flexibilidad pura) ● |
| Depuración (Debugging) | Compleja (Caja negra subyacente) | Transparente (Nativo en Python) ● |
| Entorno Natural | Industria y Despliegue en Servidores ● | Investigación, Papers e IA Generativa ● |

> **Veredicto del Data Scientist:** Inicie con Keras para dominar conceptos; migre a PyTorch para manipular la arquitectura a nivel de investigación.

---

## Diapositiva 9 — Conquistando la visión: Redes Convolucionales (CNN)

<img src="../figures/s7_pde_dsmlia/slide_09.jpg" width="720">

| El problema | La solución |
|---|---|
| Aplanar destruye la topología espacial | El escáner matricial preserva las relaciones 2D |

---

## Diapositiva 10 — La jerarquía de la extracción visual

<img src="../figures/s7_pde_dsmlia/slide_10.jpg" width="720">

```mermaid
flowchart LR
    I["Imagen"] --> C1["Capa 1:<br/>Bordes y contrastes"] --> P["Max Pooling:<br/>Compresión espacial"] --> C2["Capa 2:<br/>Texturas y patrones"] --> C3["Capa 3:<br/>Conceptos semánticos"]
```

---

## Diapositiva 11 — Conquistando el tiempo: Redes Recurrentes (RNN)

<img src="../figures/s7_pde_dsmlia/slide_11.jpg" width="720">

**Red Densa: Sin contexto histórico** — cada entrada (INPUT) pasa por un procesador denso independiente y produce su SALIDA.

**Red RNN: Bucle temporal con memoria oculta**

```mermaid
flowchart LR
    I1["INPUT"] --> T1["T-1"] --> S1["SALIDA"]
    I2["INPUT"] --> T2["T"] --> S2["SALIDA"]
    I3["INPUT"] --> T3["T+1"] --> S3["SALIDA"]
    T1 -- "Contexto histórico (memoria)" --> T2
    T2 -- "Contexto histórico (memoria)" --> T3
```

*Error / Loss: ajuste temporal.*

---

## Diapositiva 12 — Memoria a largo plazo: La arquitectura LSTM

<img src="../figures/s7_pde_dsmlia/slide_12.jpg" width="720">

- **La Cinta Transportadora (Cell State):** Memoria a largo plazo intacta.
1. **Forget Gate:** Válvula de descarte de historia obsoleta.
2. **Input Gate:** Válvula de inyección de nueva información.
3. **Output Gate:** Válvula de emisión de predicción actual.

---

## Diapositiva 13 — Caso Práctico: Control de Calidad Industrial en Manufactura

<img src="../figures/s7_pde_dsmlia/slide_13.jpg" width="720">

- **Contexto de Negocio:** Planta de cintas transportadoras de alta velocidad.
- **Reto Financiero:** El costo de los falsos negativos resulta en devoluciones masivas y daño reputacional.
- **Desafío Técnico:** Clasificar imágenes de piezas metálicas en milisegundos para accionar un descarte físico.
- **La Solución:** Inspección automatizada mediante CNN.

---

## Diapositiva 14 — Arquitectura de la solución CNN en Producción

```mermaid
flowchart LR
    A["1. Ingesta:<br/>Cámaras IoT"] --> B["2. Data Augmentation:<br/>Robustecimiento"] --> C["3. Fábrica Cognitiva:<br/>Modelo CNN Keras"] --> D["4. Edge AI: Brazo<br/>neumático de descarte"]
```

> **Impacto:** 99.2% Accuracy
> **ROI:** Eliminación total de devoluciones

---

## Diapositiva 15 — Siguientes pasos: Hacia la conquista del lenguaje

<img src="../figures/s7_pde_dsmlia/slide_15.jpg" width="720">

```mermaid
flowchart LR
    A["Conquistamos los datos<br/>estructurados"] --> B["Descubrimos patrones<br/>ocultos"] --> C["Construimos la Fábrica<br/>Cognitiva para visión<br/>y secuencias"] --> D["Próxima Frontera:<br/>Procesamiento del Lenguaje<br/>Natural (NLP), Transformers<br/>y LLMs"]
```
