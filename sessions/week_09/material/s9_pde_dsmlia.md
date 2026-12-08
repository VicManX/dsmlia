# Sesión 09: IA Generativa Aplicada a Negocios

> Transcripción de `S9_PDE_DSMLIA.pdf` (15 diapositivas). Las diapositivas son imágenes. El texto se transcribió literalmente, los diagramas se rehicieron en Mermaid o en tablas y las ilustraciones se conservan como imagen. El rótulo `S9_PDE_DSMLIA` de cada pie de página se omite.

---

## Diapositiva 1 — Portada

<img src="../figures/s9_pde_dsmlia/slide_01.jpg" width="720">

**Sesión 09: IA Generativa Aplicada a Negocios**

De Modelos Multimodales a Agentes de Datos Autónomos

Foco Principal: Construyendo la Fábrica Cognitiva

---

## Diapositiva 2 — El Paradigma 2026: Del Chatbot al Sistema Agéntico

*El LLM ya no es el producto final; es la CPU Semántica orquestando flujos de trabajo completos.*

```mermaid
flowchart TB
    LLM["LLM<br/>(Motor de Razonamiento)"]
    M["1. Multimodalidad<br/>Procesamiento nativo de<br/>visión, audio, video y código."]
    C["2. Context Engineering<br/>Diseño programático de la<br/>memoria y razonamiento."]
    I["3. Integración MCP<br/>Conexión estandarizada con<br/>herramientas empresariales."]
    A["4. Autonomía Agéntica<br/>Flujos que planifican,<br/>ejecutan y reflexionan."]
    M <-.-> LLM
    C <-.-> LLM
    I <-.-> LLM
    A <-.-> LLM
```

---

## Diapositiva 3 — Expandiendo la Percepción Computacional: Más Allá del Texto

<img src="../figures/s9_pde_dsmlia/slide_03.jpg" width="720">

| Modalidad | Capacidad | Modelos / Herramientas |
|---|---|---|
| **Visión** | Entendimiento espacial y visual de documentos, UI e imágenes. | GPT-4o, Claude 3.5, Gemini, Qwen-VL |
| **Audio** | Transcripción ultra-rápida y diálogos bidireccionales full-duplex. | OpenAI Realtime API, Whisper, ElevenLabs |
| **Video & Visual** | Creación de datos sintéticos y renderizado físico. | Flux, Sora, Veo, Imagen |
| **Código** | Generación, refactorización y depuración autónoma. | Cursor, Windsurf, GitHub Copilot |

---

## Diapositiva 4 — Context Engineering: Diseñando la Memoria RAM del Modelo

<img src="../figures/s9_pde_dsmlia/slide_04.jpg" width="720">

*En 2026, no escribimos prompts; administramos presupuestos de contexto y razonamiento.*

```mermaid
flowchart LR
    SP["System<br/>Prompt"] <--> EH["Esquema de<br/>Herramientas<br/>(API)"] <--> DR["Documentos<br/>Recuperados (RAG)"] <--> HC["Historial<br/>Comprimido"] --> ER
    subgraph ER["Espacio Reservado para Razonamiento"]
        direction LR
        H["Hidden Chain-of-Thought<br/>Allocation"] --> PB["Planning<br/>Buffer"] --> AC["Auto-Correction<br/>Workspace"]
    end
```

*Rótulo inferior:* PRESUPUESTO DE RAZONAMIENTO ASIGNADO.

**Técnicas Avanzadas de Gestión:**
- Prompt Caching
- Compresión de Contexto
- Few-Shot Dinámico

**Modelos de Razonamiento (Test-Time Compute):**
- Modelos como o1, o3 o DeepSeek-R1 ejecutan Hidden Chain-of-Thought.
- Invierten más tiempo de inferencia para planificar y auto-corregirse antes de generar el primer token.

---

## Diapositiva 5 — DSPy: Compilando Prompts como si fueran Código

<img src="../figures/s9_pde_dsmlia/slide_05.jpg" width="720">

*El impacto: Pasamos de la adivinanza manual a la optimización rigurosa basada en datos.*

**El Problema: Ensayo y Error.** Ajustar prompts a mano es un proceso frágil, iterativo y que se rompe al cambiar de modelo. *(Gráfico: PROMPT v1, v2, v3… en un ciclo.)*

**La Solución: Compilación con DSPy.** Redacción robusta y ejemplos few-shot óptimos.

```mermaid
flowchart LR
    S["Signatures<br/>Declaración de<br/>inputs y outputs"] --> M["Metrics<br/>Evaluación de<br/>relevancia y fidelidad"] --> O["Optimizer<br/>BootstrapFewShot"] --> P["Prompt Compilado<br/>Redacción robusta<br/>y ejemplos few-shot óptimos"]
```

> En la diapositiva aparece "zelevancia" y "zobusta" por "relevancia" y "robusta".

---

## Diapositiva 6 — Arquitectura de Producción: Consumiendo LLMs a Escala

```mermaid
flowchart LR
    U["User<br/>Request"] --> AG["API Gateway<br/>Auth & Rate Limit"] --> PG["Prompt Gateway<br/>Versiones &<br/>Pruebas A/B"] --> SC["Semantic Cache<br/>(Redis)<br/>&lt;10ms Hit"]
    SC -- "Miss" --> MR["Model<br/>Router"]
    MR --> LC["LLM Provider (Complejo)<br/>GPT-4o / Claude 3.5"]
    MR --> LE["LLM Provider (Económico)<br/>Claude Haiku / Flash"]
    LC --> OG["Output Guard<br/>Validación JSON<br/>& Guardrails"]
    LE --> OG
    OG --> CR["Client<br/>Response"]
    SC -- "Hit: Retorna respuesta<br/>pre-calculada" --> CR
```

> En la diapositiva se lee "Buardrails" por "Guardrails".

---

## Diapositiva 7 — Ecosistema de Modelos Fundacionales (APIs)

| Proveedor | Fortaleza Principal | Característica Diferenciadora |
|---|---|---|
| OpenAI (GPT-4o / o1) | Líder en Test-Time Compute y matemáticas complejas. | Realtime API nativa para voz y visión bidireccional. |
| Anthropic (Claude 3.5 / 3.7) | Excelencia en código y seguimiento estricto de instrucciones. | Tool Use profundo y Extended Thinking controlable. |
| Google Gemini (2.x Flash/Pro) | Ventana de contexto masiva (millones de tokens). | Entendimiento nativo de horas de video y audio. |
| DeepSeek (V3 / R1) | Modelos de pesos abiertos con razonamiento avanzado (GRPO). | Costo extremadamente eficiente para despliegues locales. |

---

## Diapositiva 8 — Anatomía del Bucle Cognitivo: Agentes Autónomos

*Un agente usa el LLM como cerebro para decidir qué acciones tomar para lograr un objetivo.*

```mermaid
flowchart LR
    UI["User Input"] --> R
    subgraph LOOP["Agent Loop Schema"]
        direction LR
        P["Planner (LLM)<br/>Descompone tareas<br/>complejas (ReAct)"] --> T["Tools / Executor<br/>Ejecuta búsquedas,<br/>Python, SQL, APIs"]
        T --> O["Observation / Memory<br/>Historial a corto y<br/>largo plazo (RAG)"]
        O --> R["Reflection<br/>Autocorrección de<br/>errores"]
        R --> P
    end
```

---

## Diapositiva 9 — Estandarizando Herramientas: Model Context Protocol (MCP)

*El estándar de facto para conectar LLMs a herramientas empresariales de forma segura.*

```mermaid
flowchart LR
    H["MCP Host<br/>Tu agente autónomo o IDE<br/>(ej. Claude, Cursor)"] <-- "JSON-RPC" --> C["MCP Client"]
    C <-- "JSON-RPC" --> S
    subgraph S["MCP Servers"]
        direction TB
        S1["Base de Datos<br/>Postgres"]
        S2["GitHub Repo"]
        S3["Slack API"]
    end
```

**Primitivas del Protocolo:** Exponen **Tools** (acciones ejecutables), **Resources** (datos de solo lectura) y **Prompts** (plantillas predefinidas) al modelo de manera unificada y segura.

---

## Diapositiva 10 — Frameworks de Orquestación Agéntica

<img src="../figures/s9_pde_dsmlia/slide_10.jpg" width="720">

| LangChain / LangGraph | LlamaIndex |
|---|---|
| Ideal para construir grafos de estado y flujos cíclicos complejos. Perfecto para orquestar sistemas multi-agente (Supervisor-Worker) donde los agentes colaboran y delegan tareas. | El framework líder para la ingesta de datos. Especializado en índices semánticos, grafos de conocimiento y arquitecturas RAG ultra-optimizadas para bases de datos corporativas. |

```mermaid
flowchart LR
    subgraph LG["LangGraph: Supervisor-Worker"]
        direction TB
        SUP["Supervisor"] <--> W1["Worker Agent 1"]
        SUP <--> W2["Worker Agent 2"]
        SUP <--> W3["Worker Agent 3"]
        SUP <--> TD["Task Delegation"]
    end
    subgraph LI["LlamaIndex: ingesta"]
        direction LR
        DI["Document<br/>Ingestion"] --> CS["Chunking<br/>Strategy"] --> EI["Embedding<br/>& Indexing"] --> VD["Vector<br/>Database"] --> QE["RAG Query<br/>Engine"]
    end
```

---

## Diapositiva 11 — Evolución de la Memoria: De RAG Ingenuo a GraphRAG

<img src="../figures/s9_pde_dsmlia/slide_11.jpg" width="720">

```mermaid
flowchart LR
    N["1. Naive RAG (2023)<br/>Búsqueda vectorial directa.<br/>Débil ante preguntas ambiguas."] --> A["2. Advanced RAG (2024)<br/>Búsqueda híbrida, expansión<br/>dinámica y Reranking."] --> G["3. GraphRAG / Agentic RAG (2026)<br/>Grafo de Conocimiento para<br/>multi-hop reasoning. El agente<br/>decide cuándo iterar búsquedas."]
```

---

## Diapositiva 12 — Automatización Empresarial con IA: Inteligencia en los Flujos

<img src="../figures/s9_pde_dsmlia/slide_12.jpg" width="720">

| Ingeniería de Datos y Calidad | Reportes Financieros (AI BI) | Inteligencia de Investigación |
|---|---|---|
| Agentes validan calidad, detectan anomalías y escriben código de limpieza. | Agentes generan reportes multi-fuente y redactan narrativas de negocio. | Sistemas multi-agente consultan +130 fuentes globales y entregan informes. |
| **Impacto:** 14 meses reducidos a 11 días | **Impacto:** 75% reducción de costos | **Impacto:** Entregables visuales en 20 minutos |

---

## Diapositiva 13 — Caso Práctico: Agente Analista de Datos Autónomo

<img src="../figures/s9_pde_dsmlia/slide_13.jpg" width="720">

*Pregunta de Negocio: ¿Cuáles fueron las causas de la caída de ventas en Q3?*

```mermaid
flowchart LR
    U["Usuario<br/>(Gerente)"] --> O["Orquestación: Agente<br/>comprende intención en<br/>lenguaje natural."]
    O -- "Tool 1 (NL-to-SQL)" --> S["Escribe y ejecuta query SQL<br/>Acceso estructurado a<br/>bases de datos"]
    O -- "Tool 2 (Análisis Python)" --> P["Procesa dataset en memoria<br/>Transformaciones y<br/>modelos estadísticos"]
    S --> G["Generación de Valor:<br/>Redacta narrativa ejecutiva<br/>y envía reporte."]
    P --> G
```

*Subtext:* Cero intervención humana en la lectura de datos.

---

## Diapositiva 14 — Control de Riesgos y Gobernanza del Agente

<img src="../figures/s9_pde_dsmlia/slide_14.jpg" width="720">

**Impacto de Negocio** (tres indicadores en "OPTIMAL"): **Velocidad** (Instantáneo, sin saturar equipo BI), **Costo** (Operativo reducido) y **Seguridad** (Estructural Alta). *Eficiencia y Seguridad Maximizada.*

**Seguridad y Guardrails**
- **Acceso Restringido:** SQL Tool opera estrictamente en Read-Only.
- **Observabilidad:** Trazabilidad total de cada query con LangSmith.
- **Defensa contra Inyecciones:** Validación de inputs fuertemente tipados.

**Esquema de Validación con Pydantic**

```python
from pydantic import BaseModel, Field, validator
from typing import Optional

class UserQueryGuardrail(BaseModel):
    query_text: str = Field(..., description="User input query string")
    query_type: str = Field(..., pattern=r"^(SELECT|DESCRIBE)$", description="Allo...")
    table_name: Optional[str] = Field(None, pattern=r"^[a-zA-Z0-9_]+$")

    @validator('query_text')
    def validate_sql_injection(cls, v):
        dangerous_keywords = ['DROP', 'DELETE', 'INSERT', 'UPDATE', 'ALTER']
        if any(keyword in v.upper() for keyword in dangerous_keywords):
            raise ValueError("Potential SQL Injection attempt detected.")
        return v

# Ejemplo de Validación
try:
    guardrail = UserQueryGuardrail(
        query_text="SELECT * FROM users",
        query_type="SELECT"
    )
    print("Guardrail passed: Safe READ-ONLY Query")
except ValueError as e:
    print(f"Guardrail failed: {e}")
```

Salida indicada en la diapositiva: `Guardrail passed: Safe READ-ONLY Query`.

> La descripción de `query_type` aparece cortada en la imagen ("Allo…"). En la imagen se lee `Hone` y `a-zA-Z8-9`, que corresponden a `None` y `a-zA-Z0-9`.

---

## Diapositiva 15 — Cierre

<img src="../figures/s9_pde_dsmlia/slide_15.jpg" width="720">

**El rol del profesional de datos ha mutado: de ajustar modelos aislados a orquestar inteligencia.**

La **ventaja competitiva** en 2026 es el **ecosistema**: integración de APIs, RAG Agéntico y flujos donde el humano dirige la estrategia y la máquina ejecuta a escala.
