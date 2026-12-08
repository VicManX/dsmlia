# Semana 08 — Procesamiento del Lenguaje Natural (NLP) y LLMs

> *De tokens a sistemas de IA empresarial.* La semana 07 construyó redes para
> imágenes y secuencias. Esta semana el dato es texto: cómo se convierte en
> números, cómo la arquitectura Transformer entiende el contexto y cómo se
> conecta un LLM a los documentos privados de una empresa mediante RAG.

## Objetivos de aprendizaje

Al terminar la semana, el estudiante será capaz de:

1. Explicar la tokenización en sub-palabras y su efecto en el costo y la
   ventana de contexto de un modelo.
2. Distinguir representaciones *sparse* (bolsa de palabras, TF-IDF) y *dense*
   (embeddings), y medir la similitud semántica con el coseno.
3. Explicar el mecanismo de **auto-atención** y por qué los embeddings de un
   Transformer son contextuales.
4. Diferenciar arquitecturas **encoder** (BERT) y **decoder** (GPT) y sus usos.
5. Aplicar un modelo preentrenado de análisis de sentimiento y diseñar una
   evaluación que no confunda memoria con generalización.
6. Construir y **evaluar** un pipeline RAG: base de conocimiento, embeddings,
   recuperación top-K, abstención y armado del prompt.
7. Elegir entre *fine-tuning* y RAG según el problema de negocio.

## Ruta de la semana

```mermaid
flowchart LR
    T["0. Teoría<br>material/s8_pde_dsmlia.md"] --> L["1. Laboratorio guiado<br>main.ipynb"]
    L --> R["2. Notebooks del<br>docente"]
    R --> E["3. Ejercicios<br>propuestos"]
    classDef paso fill:#94F8FD,stroke:#1B1B2D,color:#13121D
    class L paso
```

| Orden | Actividad | Material | Resultado esperado |
|---:|---|---|---|
| 0 | Estudiar la teoría de la sesión | [material/s8_pde_dsmlia.md](material/s8_pde_dsmlia.md) | Vocabulario: token, embedding, auto-atención, encoder/decoder, LLM, fine-tuning, LoRA, RAG |
| 1 | Ejecutar el laboratorio guiado | [main.ipynb](main.ipynb) | TF-IDF frente a embeddings, "banco" contextual, sentimiento con partición por frase, RAG evaluado |
| 2 | Revisar los notebooks del docente | [s8_analisis_sentimiento_transformers.ipynb](material/s8_analisis_sentimiento_transformers.ipynb) y [s8_rag_nlp.ipynb](material/s8_rag_nlp.ipynb) | Identificar qué miden sus evaluaciones y qué les falta |
| 3 | Resolver los ejercicios | Final de [main.ipynb](main.ipynb) | Chunking, búsqueda híbrida, frases nuevas y generación con un LLM |

Esta semana **no tiene tarea**.

## Temas

1. El paradigma del lenguaje: de contar palabras a entender significados.
2. Tokenización y embeddings vectoriales.
3. Pipeline tradicional de clasificación de texto (TF-IDF o embeddings + modelo supervisado).
4. La arquitectura Transformer y la auto-atención (2017).
5. Encoder (familia BERT) frente a decoder (familia GPT).
6. LLMs por dentro: escala, ventana de contexto y razonamiento en inferencia.
7. Riesgos empresariales: contexto privado, corte temporal y alucinaciones.
8. Fine-tuning (SFT, LoRA, RLHF/DPO) frente a RAG.
9. Arquitectura RAG en producción y su curva de madurez (Naive, Advanced, Graph RAG).
10. Caso: chatbot RAG omnicanal para retail en el Perú.

## Apuntes

- **Token.** Unidad mínima que procesa el modelo (una palabra o un pedazo). Los
  precios de las API y la ventana de contexto se miden en tokens. Un
  tokenizador entrenado en otro idioma parte más las palabras y encarece el
  texto.
- **Sparse frente a dense.**
  - TF-IDF pondera las palabras presentes y solo detecta coincidencias
    literales: no ve sinónimos y confunde palabras ambiguas.
  - Un embedding de oración ubica textos de significado parecido cerca entre
    sí, aunque usen palabras distintas.
  - La similitud se mide con el coseno
    $\cos(u,v) = \frac{u\cdot v}{\lVert u\rVert\,\lVert v\rVert}$.
- **Auto-atención.**
  $\text{softmax}(QK^\top/\sqrt{d_k})\,V$: cada token se reescribe como una
  mezcla ponderada de todos los demás. Así "banco" obtiene un vector distinto
  junto a "depositar" que junto a "río". El costo crece con $n^2$ (longitud de
  la secuencia), pero se calcula en paralelo, a diferencia de una RNN.
- **Encoder frente a decoder.**
  - Un encoder (BERT, MiniLM, RoBERTa) lee toda la oración en ambas
    direcciones y produce representaciones. Sirve para clasificar, extraer
    entidades y buscar.
  - Un decoder (GPT, Claude, Llama) predice el siguiente token. Sirve para
    generar texto.
- **Fine-tuning o RAG.**
  - El fine-tuning cambia los pesos y sirve para estilo, formato o tareas
    nuevas. LoRA entrena solo un adaptador pequeño.
  - RAG deja el modelo intacto y le pasa documentos recuperados en el prompt.
    Sirve para conocimiento privado o que cambia, y permite citar la fuente.
- **Un RAG tiene dos componentes que fallan por separado.** La recuperación
  (¿trajo el documento correcto?) y la generación (¿respondió solo con ese
  documento?). La recuperación se mide con preguntas etiquetadas (acierto@k,
  MRR). La generación necesita un prompt que obligue a citar y a abstenerse.
- **Lecciones del laboratorio.**
  - El dataset de sentimiento del docente tiene solo 18 textos distintos,
    repetidos hasta llegar a 10,000. Con una partición aleatoria, un TF-IDF
    acierta el 100 %, pero con frases nuevas cae a 0.20.
  - El RAG del docente usa un modelo de embeddings en inglés sobre texto en
    español y no llama a ningún LLM: devuelve el primer documento recuperado.

## Archivos de trabajo

| Archivo | Ubicación | Origen |
|---|---|---|
| Teoría transcrita | [material/s8_pde_dsmlia.md](material/s8_pde_dsmlia.md) | `S8_PDE_DSMLIA.pdf` (diapositivas en imagen, transcritas) |
| Notebook del docente: sentimiento | [material/s8_analisis_sentimiento_transformers.ipynb](material/s8_analisis_sentimiento_transformers.ipynb) | `S8_analisis_sentimiento_transformers.ipynb`, sin cambios |
| Notebook del docente: RAG | [material/s8_rag_nlp.ipynb](material/s8_rag_nlp.ipynb) | `S8_RAG_NLP.ipynb`, sin cambios |
| Laboratorio guiado | [main.ipynb](main.ipynb) | Elaboración propia que reutiliza las frases y la base de conocimiento del docente |
| Figuras del laboratorio | [figures/laboratorio/](figures/laboratorio/) | Generadas por `main.ipynb` |

## Desarrollo

`main.ipynb` se ejecuta de principio a fin desde esta carpeta en **menos de un
minuto en CPU**, una vez descargados los modelos (≈ 1 GB la primera vez).
Requiere PyTorch, `transformers` y `sentence-transformers` (probado con
PyTorch 2.15 CPU, transformers 5.27 y sentence-transformers 6.3), además de
scikit-learn, pandas, matplotlib y seaborn. No necesita claves de API.

| Sección | Contenido |
|---|---|
| 1 | Tokenización con un tokenizador en inglés y uno multilingüe |
| 2 | TF-IDF frente a embeddings en pares diseñados (sinónimos, ambigüedad, negación) |
| 3 | Embeddings contextuales: el vector de "banco" en seis oraciones |
| 4 | Auto-atención en NumPy y pesos de atención reales del encoder |
| 5 | Sentimiento: partición aleatoria frente a partición por frase |
| 6 | Recuperación: TF-IDF, MiniLM inglés y MiniLM multilingüe con 24 preguntas etiquetadas |
| 7 | Umbral de abstención frente a preguntas fuera de dominio |
| 8 | Prompt de RAG con citación y abstención |
| 9–10 | Conclusiones y ejercicios |

| Resultado | Valor |
|---|---|
| Similitud del vector de "banco": mismo sentido / sentidos distintos | 0.836 / 0.332 |
| Sentimiento, partición aleatoria: TF-IDF + LR / robertuito | 1.000 / 0.954 |
| Sentimiento, partición por frase (20 repeticiones): TF-IDF + LR / robertuito | 0.195 / **0.927** |
| Recuperación acierto@1: TF-IDF / MiniLM inglés / MiniLM multilingüe | 0.500 / 0.458 / **0.667** |
| Umbral de abstención 0.33: dominio respondido / ajeno rechazado | 83 % / 58 % |

<img src="figures/laboratorio/02_banco_contextual.png" width="620" alt="Similitud del vector de banco según el sentido de la oración">

## Dudas o pendientes

- [ ] Resolver los ejercicios propuestos al final de `main.ipynb`.
- [ ] Probar la función `rag` con un LLM real.

## Recursos

- [Vaswani et al. (2017). *Attention Is All You Need*](https://arxiv.org/abs/1706.03762)
- [Hugging Face: curso de NLP](https://huggingface.co/learn/nlp-course)
- [Sentence-Transformers: modelos preentrenados](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html)
- [Lewis et al. (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*](https://arxiv.org/abs/2005.11401)

## Tareas relacionadas

- Ninguna esta semana.
