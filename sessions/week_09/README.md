# Semana 09 — IA Generativa Aplicada a Negocios

> *De la conversación con la IA a la solución de problemas empresariales.* La
> semana 08 explicó cómo funciona un LLM y cómo se conecta a documentos con
> RAG. Esta semana el foco es el uso en la empresa: cómo se escribe un prompt
> que sirva, cómo se le da al modelo datos y documentos propios, cómo se
> orquesta un agente con herramientas y, sobre todo, cómo **valida una
> persona** lo que la IA propone.

## Objetivos de aprendizaje

Al terminar la semana, el estudiante será capaz de:

1. Distinguir la IA tradicional (clasifica, predice) de la IA generativa
   (genera, sintetiza) y ubicar a esta última como una **capa de apoyo**
   sobre los sistemas de la empresa.
2. Redactar un prompt empresarial con sus siete elementos: rol, contexto,
   problema, objetivo, tarea, restricciones y formato.
3. Usar un asistente de IA para analizar un Excel y **contrastar** sus
   resultados con cálculos propios, declarando los supuestos.
4. Explicar la arquitectura de un agente analista (planificador +
   herramientas + redacción) y diseñar guardrails en capas: validación de la
   entrada, permisos de la herramienta y validación de la salida.
5. Construir un asistente documental que **cite** la fuente y **se abstenga**
   cuando los documentos no responden, y medir ambas cosas.
6. Identificar los riesgos de la supervisión humana: errores, alucinaciones,
   privacidad y sesgos.

## Ruta de la semana

```mermaid
flowchart LR
    T["0. Teoría<br>material/"] --> G["1. Guía de laboratorio<br>en ChatGPT o Gemini"]
    G --> L["2. Verificación<br>main.ipynb"]
    L --> E["3. Ejercicios y<br>caso integrador"]
    classDef paso fill:#94F8FD,stroke:#1B1B2D,color:#13121D
    class L paso
```

| Orden | Actividad | Material | Resultado esperado |
|---:|---|---|---|
| 0 | Estudiar la teoría de la sesión | [material/s9_pde_dsmlia.md](material/s9_pde_dsmlia.md) y [material/s9_ia_generativa_para_negocios.md](material/s9_ia_generativa_para_negocios.md) | Vocabulario: multimodalidad, *context engineering*, MCP, agente, GraphRAG, guardrail, prompt empresarial, supervisión humana |
| 1 | Hacer los laboratorios 1 a 8 de la guía en un asistente comercial | [material/laboratorio_ia.md](material/laboratorio_ia.md), [data/sample/bdventas.xlsx](../../data/sample/bdventas.xlsx) y [material/documentos_ia/](material/documentos_ia/) | Prompts inicial y mejorado, análisis del Excel, preguntas a los documentos |
| 2 | Ejecutar el laboratorio de verificación | [main.ipynb](main.ipynb) | Respuestas de referencia, guardrails probados, RAG con cita y abstención medidas |
| 3 | Resolver los ejercicios y el caso integrador | Final de [main.ipynb](main.ipynb) y final de la guía | Comparar lo que dijo el chat con la referencia |

Esta semana **no tiene tarea**.

## Temas

1. El paradigma 2026: del chatbot al sistema agéntico (multimodalidad,
   *context engineering*, integración MCP y autonomía).
2. IA tradicional frente a IA generativa; la IA como capa de interacción
   sobre ERP, CRM y bases de datos.
3. El nuevo modelo de trabajo: la persona aporta criterio, contexto y
   decisión ética; la IA, velocidad y síntesis.
4. Supervisión humana: errores, alucinaciones, privacidad y sesgos.
5. Anatomía de un prompt empresarial (rol, contexto, problema, objetivo,
   tarea, restricciones, formato).
6. IA + documentos: de RAG ingenuo a GraphRAG.
7. Agentes de datos: orquestación, herramientas (NL-to-SQL, Python) y
   guardrails con Pydantic.

## Apuntes

- **Un prompt es una especificación.** Los siete elementos funcionan como los
  campos obligatorios de un formulario: sin objetivo, restricciones ni
  formato, el modelo rellena con generalidades. En el laboratorio, el prompt
  vago produjo una lista genérica y el estructurado una tabla con el formato
  pedido.
- **Formato correcto no es contenido correcto.** La tabla del prompt
  estructurado tenía fórmulas sin sentido (dividir producción por hectáreas y
  multiplicar por 100 %), y la crítica del paso 5 solo cambió los nombres de
  las filas. Revisar el contenido le toca a la persona.
- **Los números salen de una herramienta, no de la memoria del modelo.** En el
  agente analista de la diapositiva 13, el LLM decide qué preguntar y redacta,
  pero la cifra la calcula SQL o Python. Para auditar esa cifra hay que
  declarar los supuestos: qué es venta, qué es ganancia, qué es región.
- **Guardrails en capas.** El validador de la diapositiva 14 busca palabras
  prohibidas en el texto y confía en el tipo de consulta que declara el
  usuario. Bloquea consultas inocentes y deja pasar `REPLACE`, `CREATE` o
  `PRAGMA`. La defensa que no depende del texto es el **permiso**: abrir la
  base en solo lectura.
- **Verificar cifras no basta.** Comprobar que cada número del resumen exista
  en los datos es necesario, pero no detecta un número bien copiado y mal
  atribuido.
- **RAG empresarial = recuperar + citar + abstenerse.** La recuperación se mide
  con preguntas etiquetadas; la abstención, con preguntas que los documentos
  no responden; la cita, validando que apunte a un pasaje entregado.
- **Diferencia no es contradicción.** "Primera comunicación en 24 horas" y
  "propuesta de respuesta en 3 días" son hitos distintos del mismo proceso.
  Una contradicción se afirma citando los dos textos.

## Archivos de trabajo

| Archivo | Ubicación | Origen |
|---|---|---|
| Teoría transcrita (PDE) | [material/s9_pde_dsmlia.md](material/s9_pde_dsmlia.md) | `S9_PDE_DSMLIA.pdf` (diapositivas en imagen, transcritas) |
| Teoría transcrita (negocios) | [material/s9_ia_generativa_para_negocios.md](material/s9_ia_generativa_para_negocios.md) | `S9_IA_Generativa_para_Negocios.pdf` (diapositivas en imagen, transcritas) |
| Guía de laboratorio | [material/laboratorio_ia.md](material/laboratorio_ia.md) | `LABORATORIO_IA.docx`, transcrita |
| Documentos de la empresa ficticia | [material/documentos_ia/](material/documentos_ia/) | `DOCUMENTOS IA.rar` (cuatro `.docx` académicos de "Andes Comercial S.A.C."), transcritos |
| Base de ventas | [data/sample/bdventas.xlsx](../../data/sample/bdventas.xlsx) | `BDVENTAS.xlsx` sin la columna `Destinatario` y con los empleados seudonimizados |
| Laboratorio de verificación | [main.ipynb](main.ipynb) | Elaboración propia |
| Figuras del laboratorio | [figures/laboratorio/](figures/laboratorio/) | Generadas por `main.ipynb` |

El docente compartió además cuatro libros en PDF (*Guía de prompting*,
*Elaboración de prompts efectivos*, *Prompts: ejemplos* y *Guía básica de
IA*). Son obras de terceros y no se copian al repositorio; se consultan en
la carpeta del curso.

## Desarrollo

`main.ipynb` se ejecuta de principio a fin desde esta carpeta en **unos
20 minutos en CPU**, casi todos dedicados a las siete generaciones del LLM
local (con `USAR_LLM = False` tarda menos de un minuto). La primera vez
descarga ≈ 1.5 GB de modelos. Requiere PyTorch, `transformers`,
`sentence-transformers` y `pydantic` 2 (probado con PyTorch 2.15 CPU,
transformers 5.27, sentence-transformers 6.3 y pydantic 2.14), además de
scikit-learn, pandas, openpyxl y matplotlib. No necesita claves de API.

| Sección | Contenido |
|---|---|
| 1 | El prompt como objeto Pydantic y diagnóstico de sus siete elementos |
| 2 | Prompt inicial, estructurado y mejorado con `Qwen2.5-0.5B-Instruct` (greedy) |
| 3 | Respuestas de referencia del Laboratorio 3: controles de calidad, supuestos, ventas, ganancia, productos, regiones y tendencia |
| 4 | Preguntas del Laboratorio 4 con una herramienta SQL de solo lectura; el guardrail de la diapositiva 14 frente a uno estricto |
| 5 | Resumen ejecutivo a partir de hechos y verificación automática de sus cifras |
| 6 | Asistente documental: 31 secciones, 16 preguntas respondibles y 8 sin respuesta, umbral de abstención y salida JSON validada |
| 7 | Secciones parecidas entre documentos y tabla de plazos |
| 8 | La regla de descuentos del manual frente al Excel (ejercicio didáctico) |
| 9 | Conclusiones y ejercicios |

| Resultado | Valor |
|---|---|
| Elementos del prompt: inicial de la guía / estructurado | 1 de 7 / 7 de 7 |
| Ventas / ganancia / margen ponderado (supuestos declarados en la sección 3) | S/ 1,318,169 / S/ 212,011 / 16.1 % |
| Pedidos con departamento de destino distinto al del cliente | 78.5 % |
| Guardrail de la diapositiva 14: lecturas bloqueadas / escrituras que deja pasar | 1 / 3 |
| Cifras del resumen ejecutivo respaldadas por los hechos (con errores de atribución) | 8 de 8 |
| Recuperación acierto@1: TF-IDF / MiniLM multilingüe | 0.562 / **0.875** |
| Umbral de abstención 0.60: respondibles respondidas / sin respuesta rechazadas | 88 % / 88 % |
| Respuestas JSON del LLM que cumplen el esquema | 0 de 2 (contenido correcto, cita mal formada) |
| Líneas con descuento > 5 % (ejercicio didáctico) | 27.3 % |

<img src="figures/laboratorio/03_umbral_abstencion.png" width="720" alt="Puntaje del mejor pasaje y umbral de abstención">

## Dudas o pendientes

- [ ] Resolver los ejercicios propuestos al final de `main.ipynb`.
- [ ] Contrastar las respuestas del chat en los Laboratorios 3 y 4 con la
      sección 3 del notebook.
- [ ] Preparar el caso integrador de la guía.

## Recursos

- [Pydantic: validadores](https://docs.pydantic.dev/latest/concepts/validators/)
- [SQLite: URI con `mode=ro`](https://www.sqlite.org/uri.html)
- [OWASP Top 10 para aplicaciones con LLM](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [Qwen2.5-0.5B-Instruct en Hugging Face](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)

## Tareas relacionadas

- Ninguna esta semana.
