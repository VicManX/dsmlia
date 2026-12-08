# Sesión 08: Procesamiento del Lenguaje Natural (NLP) y LLMs

> Transcripción de `S8_PDE_DSMLIA.pdf` (15 diapositivas). Las diapositivas son imágenes. El texto se transcribió literalmente, los diagramas se rehicieron en Mermaid o en tablas y las ilustraciones se conservan como imagen. El rótulo `S8_PDE_DSMLIA` de cada pie de página se omite.

---

## Diapositiva 1 — Portada

<img src="../figures/s8_pde_dsmlia/slide_01.jpg" width="720">

**Sesión 08**

**Procesamiento del Lenguaje Natural (NLP) y LLMs**

Los Planos del Motor Cognitivo: De Tokens a Sistemas de IA Empresarial

---

## Diapositiva 2 — El Paradigma del Lenguaje: De Contar a Entender

<img src="../figures/s8_pde_dsmlia/slide_02.jpg" width="720">

| Enfoque Tradicional (Sparse) | Enfoque Moderno (Dense) |
|---|---|
| Modelos basados en la frecuencia exacta de la palabra. Limitados por sinónimos y ambigüedad. | Modelos basados en relaciones semánticas. El algoritmo deduce el significado por el contexto que rodea a la palabra. |

---

## Diapositiva 3 — Fundamentos I: Transformando Palabras en Matemáticas

<img src="../figures/s8_pde_dsmlia/slide_03.jpg" width="720">

- **Tokenización:** Fragmentación del texto en unidades mínimas de procesamiento (sub-palabras). Define el costo y la capacidad de memoria del modelo.
- **Embeddings Vectoriales:** Representación numérica densa (ej. BAAI/bge-m3). El espacio donde la similitud matemática equivale a la similitud de significado.

*Rótulos del gráfico:* ORACIÓN → TOKEN; en el espacio X-Y-Z, "Rey" y "Reina" quedan juntos, y "Perro", "Perro" y "Gato" forman otro grupo.

---

## Diapositiva 4 — Fundamentos II: El Pipeline Tradicional de Clasificación

<img src="../figures/s8_pde_dsmlia/slide_04.jpg" width="720">

```mermaid
flowchart LR
    A["Texto Crudo:<br/>El servicio en la agencia<br/>principal fue excelente<br/>y rápido."] --> B["Vectorización:<br/>Extracción de características<br/>(TF-IDF o Embeddings)."]
    B --> C["Algoritmo Predictivo:<br/>Modelo supervisado<br/>entrenado con datos<br/>históricos."]
    C --> D["Análisis de Sentimientos:<br/>Salida de probabilidad<br/>(Clase Positiva). 85%"]
```

---

## Diapositiva 5 — La Revolución de 2017: La Arquitectura Transformer

<img src="../figures/s8_pde_dsmlia/slide_05.jpg" width="720">

**"Attention Is All You Need"**

*Ejemplos del gráfico:* "Fui al **banco** a depositar mi dinero" (banco se conecta con *depositar* y *dinero*) y "Me senté en el **banco** frente al río" (banco se conecta con *senté* y *río*).

- El **Mecanismo de Auto-Atención** (Self-Attention) permite al modelo evaluar dinámicamente la relevancia de todas las demás palabras de la secuencia para entender la palabra actual.
- *Engineering-note:* Procesamiento paralelo con complejidad O(n²), superando los cuellos de botella de las antiguas redes recurrentes.

---

## Diapositiva 6 — Divergencia de Arquitecturas: BERT vs. GPT

<img src="../figures/s8_pde_dsmlia/slide_06.jpg" width="720">

| | Arquitectura **Encoder** (Familia BERT) | Arquitectura **Decoder** (Familia GPT) |
|---|---|---|
| **Mecanismo** | Lectura Bi-direccional (Contexto total simultáneo). | Generación Auto-regresiva (Predice el siguiente token). |
| **Fortaleza** | Comprensión profunda, clasificación de texto, extracción de entidades (NER). | Creación de texto, razonamiento paso a paso, diálogos. |
| **Salida** | Representación semántica densa. | Texto generativo continuo. |

---

## Diapositiva 7 — Large Language Models (LLMs) por Dentro

<img src="../figures/s8_pde_dsmlia/slide_07.jpg" width="720">

- **Escalamiento Masivo:** Cientos de miles de millones de parámetros entrenados con un corpus representativo del conocimiento mundial.
- **Ventana de Contexto:** Capacidad de retención a corto plazo (desde 8K hasta 1M+ tokens en Gemini/Claude).
- **Razonamiento (Test-Time Compute):** Evolución hacia modelos que utilizan ciclos de computación en tiempo de inferencia para planificar y corregirse antes de responder (ej. GPT-o1, DeepSeek-R1).

---

## Diapositiva 8 — El Dilema de la Implementación Empresarial

<img src="../figures/s8_pde_dsmlia/slide_08.jpg" width="720">

Tres riesgos alrededor del **LLM Base**:

- **Carencia de Contexto Privado:** El modelo desconoce wikis internos, políticas de la empresa, inventarios o contratos privados.
- **Corte Temporal (Knowledge Cut-off):** Su conocimiento se detiene en la fecha final de su entrenamiento. Es incapaz de responder sobre eventos de ayer.
- **Alucinaciones:** Diseñados para ser probabilísticamente plausibles, inventarán respuestas convincentes si carecen de la información factual exacta.

---

## Diapositiva 9 — La Solución: Memoria Paramétrica vs. Memoria Externa

**La Matriz de Adaptación de LLM definitiva**

| Tatrurio de Diagnóstico | Fine-Tuning | RAG |
|---|---|---|
| Concepto Central | **Memoria Interna:** Reentrenar los pesos del modelo. | **Memoria Externa:** Conectar el modelo a bases de datos. |
| Actualización de Conocimiento | Requiere reentrenamiento costoso. | Actualización instantánea en la base vectorial. |
| Riesgo de Alucinación | Alto (el modelo sigue adivinando). | **Bajo** (restringido a documentos recuperados). |
| Mejor Caso de Uso | Cambiar estilo, tono o formato de respuesta. | Búsqueda factual de datos actualizados y privados. |

> "Tatrurio" aparece así en la diapositiva; probablemente quiso decir "Criterio".

---

## Diapositiva 10 — Fine-Tuning: Especializando el Cerebro

<img src="../figures/s8_pde_dsmlia/slide_10.jpg" width="720">

- **Supervised Fine-Tuning (SFT):** Enseñar al modelo a seguir instrucciones específicas o adaptar su formato (ej. responder siempre en JSON).
- **Eficiencia con LoRA:** Adaptación de Bajo Rango. En lugar de modificar cientos de miles de millones de pesos, se entrena un pequeño adaptador externo, reduciendo el costo drásticamente. *(Rótulo del gráfico: Adaptador LoRA.)*
- **Alineación Humana (RLHF/DPO):** Técnicas para asegurar que el modelo priorice respuestas seguras, útiles y alineadas con los valores corporativos.

---

## Diapositiva 11 — ¿Qué es RAG? (Retrieval-Augmented Generation)

<img src="../figures/s8_pde_dsmlia/slide_11.jpg" width="720">

**El Examen a Libro Abierto**

```mermaid
flowchart LR
    subgraph SIN["ESCENARIO SIN RAG"]
        L1["LLM<br/>(libro cerrado)"]
    end
    subgraph CON["ESCENARIO CON RAG"]
        direction LR
        Q["Pregunta"] --> BD["BASE DE DATOS"]
        BD -- "EXTRACTIVE" --> PDF["PDF"]
        PDF --> L2["LLM"]
        Q --> L2
        L2 --> R["Respuesta"]
    end
```

RAG no altera los parámetros del LLM. En su lugar, intercepta la pregunta del usuario, busca en el repositorio privado de la empresa, y obliga al LLM a generar una respuesta fundamentada estrictamente en esos documentos.

Permite trazabilidad total: el modelo ahora puede citar la fuente exacta (ej. Según el PDF de Políticas 2026, página 4...).

---

## Diapositiva 12 — La Arquitectura RAG en Producción

```mermaid
flowchart LR
    C1["Caja 1<br/>Ingesta: Extracción de<br/>datos de fuentes crudas<br/>(PDFs, Confluence, ERP)."] --> C2["Caja 2<br/>Chunking: División del texto<br/>en fragmentos semánticos<br/>manejables (ej. 256-1024 tokens)."]
    C2 --> C3["Caja 3<br/>Embedding: Transformación<br/>de fragmentos a vectores<br/>matemáticos usando modelos<br/>especializados (ej. BAAI/bge-m3)."]
    C3 --> C4["Caja 4<br/>Recuperación (Retrieval):<br/>Búsqueda de similitud en la<br/>Base de Datos Vectorial<br/>(ej. Pinecone, pgvector) para<br/>extraer el top-K de fragmentos<br/>relevantes."]
    C4 --> C5["Caja 5<br/>Generación: Ensamble del<br/>[Contexto] + [Pregunta]<br/>entregado al LLM para<br/>la respuesta final."]
```

> En la diapositiva, la Caja 2 dice "fragmentos fragmentos semánticos" (palabra repetida).

---

## Diapositiva 13 — Evolución de Sistemas: La Curva de Madurez RAG

<img src="../figures/s8_pde_dsmlia/slide_13.jpg" width="720">

```mermaid
flowchart LR
    N1["Nivel 1 — Naive RAG:<br/>Búsqueda puramente vectorial.<br/>Rápido de implementar, pero<br/>vulnerable a consultas ambiguas<br/>y falta de contexto global."] --> N2["Nivel 2 — Advanced RAG:<br/>Incorpora búsqueda híbrida<br/>(Vectores + Palabras Clave BM25),<br/>re-ordenamiento (Reranking) y<br/>transformación de la consulta<br/>del usuario."]
    N2 --> N3["Nivel 3 — Graph RAG:<br/>Representa los documentos como<br/>un grafo de entidades y relaciones.<br/>Permite razonamiento multi-salto<br/>(conectar conceptos dispersos<br/>en múltiples documentos)."]
```

---

## Diapositiva 14 — Caso Práctico: Chatbot RAG Omnicanal en el Perú

<img src="../figures/s8_pde_dsmlia/slide_14.jpg" width="720">

```mermaid
flowchart LR
    subgraph FE["INTERFAZ DE USUARIO (Frontend)"]
        U["Usuario: ¿Puedo devolver un<br/>producto comprado en campaña<br/>de Cyber Wow en Arequipa?"]
        R["El bot responde indicando la<br/>cláusula exacta del<br/>reglamento interno."]
    end
    subgraph BE["EL BACKEND (Flujo Técnico RAG)"]
        V["Vector DB"] --> P["Política de Cambios<br/>Retail - V3.pdf"] --> G["GENERADOR DE<br/>RESPUESTA LLM"]
    end
    U --> V
    G --> R
```

- Reducción de carga en call centers mediante respuestas 100% precisas basadas en políticas locales corporativas.
- Aislamiento de datos: El modelo LLM (Claude/GPT) actúa solo como razonador temporal; la información privada de la empresa retail jamás se filtra al entrenamiento público.

---

## Diapositiva 15 — Síntesis: El Ecosistema de la IA Generativa

<img src="../figures/s8_pde_dsmlia/slide_15.jpg" width="720">

Capas del gráfico, de abajo hacia arriba: **Machine Learning Tradicional** → **Procesamiento de Lenguaje y LLMs** → **IA Generativa Multimodal**.

**STRUCTURED CLOSING**

- Hemos construido un motor cognitivo capaz de leer, buscar, razonar y conversar de manera segura con los datos privados de la organización.
- El lenguaje fue solo la primera frontera. En la Sesión 09, expandiremos este paradigma más allá del texto.
- **Próxima parada:** Imágenes, Audio, Video y Código. La convergencia multimodal.
