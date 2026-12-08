<p align="center"><img src="figures/escudo_unalm.png" width="160" alt="Escudo de la Universidad Nacional Agraria La Molina"></p>

# Tendencias tecnológicas para el 2027 en Machine Learning e Inteligencia Artificial

**Universidad Nacional Agraria La Molina**

PDE en Data Science, Machine Learning e Inteligencia Artificial

**Tarea 01** / Sesión 01: Introducción a Data Science y Business Analytics

**Autor:** Victor Porras

**Docente:** Ing. Jorge Rodríguez

**Fecha:** Diciembre de 2026

---

## Resumen

Este informe identifica siete tendencias tecnológicas en Machine Learning (ML) e Inteligencia Artificial (IA) que, a mi criterio, alcanzarán madurez empresarial en 2027. Para cada tendencia explico por qué espero que madure en ese año, presento un caso de uso aplicable al contexto peruano y describo su relación con las técnicas de ML/IA estudiadas en el curso. Tomo como referencia el reporte *Top Strategic Technology Trends for 2027* de Gartner (citado en Bednarz, 2026) y lo contrasto con otras fuentes. Concluyo que en 2027 la IA pasa de generar contenido a ejecutar acciones, se especializa en modelos pequeños, cuantitativos y multimodales, y depende más que nunca de la calidad y el gobierno de los datos.

## 1. Introducción

La sesión 01 del curso presentó la evolución de la analítica empresarial, desde el Business Intelligence hasta la analítica predictiva y prescriptiva, y planteó como tarea identificar las tendencias tecnológicas en ML e IA para los próximos años, tomando como referencia las tendencias estratégicas de Gartner. En este trabajo selecciono, con criterio propio, las tendencias que considero de mayor impacto en 2027, justifico esa selección, la ilustro con casos de uso y la vinculo con los conceptos del curso.

He organizado el informe de la siguiente manera: en la sección 2 defino los criterios de selección y las fuentes consultadas; en la sección 3 resumo las tendencias elegidas; en la sección 4 desarrollo cada tendencia; y en la sección 5 presento mis conclusiones.

## 2. Criterios de selección y fuentes

Seleccioné las tendencias aplicando tres criterios:

1. **Madurez en 2027.** Existen productos o pilotos en 2026 y se espera que en 2027 pasen a producción en empresas, no solo en laboratorios.
2. **Impacto en el trabajo con datos.** Cambian la forma en que se recolectan, preparan, modelan o despliegan los datos; es decir, afectan alguna fase de la metodología CRISP-DM.
3. **Aplicabilidad local.** Pueden adoptarse en sectores relevantes para el Perú, como banca, retail, agroindustria, minería y sector público.

Mi fuente principal es el reporte *Top Strategic Technology Trends for 2027* de Gartner, publicado el 20 de octubre de 2026, que agrupa diez tendencias en tres ejes: aprovechar la frontera no textual de la IA, gobernar la plataforma de agentes autónomos y diseñar una agilidad duradera (Bednarz, 2026). Las cifras de Gartner que cito en este informe las tomé de la cobertura de Bednarz (2026) para Network World, y las contrasté con las predicciones de Ferrer (2026) y Korolov (2026). Respaldo también cada tendencia con uno o dos artículos de investigación publicados en arXiv que presentan la técnica que la hace posible. Los conceptos de ML e IA los tomo del material de la sesión 01 (Rodríguez, 2026).

## 3. Resumen de tendencias

| # | Tendencia | Por qué en 2027 | Tipo de ML/IA |
|--:|-----------|-----------------|---------------|
| 1 | Agentes de IA en producción | Pasan de pilotos a procesos reales del negocio | LLM + planificación + uso de herramientas |
| 2 | Modelos pequeños y especializados (SLM) | Menor costo, privacidad y ejecución local | Destilación, *fine-tuning*, cuantización |
| 3 | Modelos cuantitativos (LQM) para pronóstico | La IA generativa llega a los datos numéricos y tabulares | Regresión, series de tiempo, simulación |
| 4 | IA multimodal: voz, visión y modelos del mundo | La IA deja de depender solo del texto | *Deep learning* multimodal, visión artificial |
| 5 | Datos listos para IA y capas semánticas | La calidad del contexto define la precisión de la IA | Ingeniería de datos, RAG, grafos de conocimiento |
| 6 | Gobierno, seguridad e identidad de la IA | Más autonomía exige más control y trazabilidad | MLOps, monitoreo, IA responsable |
| 7 | IA soberana y eficiente | Costos de energía y dependencia de proveedores | Modelos abiertos, cómputo local |

## 4. Desarrollo de las tendencias

### 4.1. Agentes de IA en producción

**Descripción.** Un agente de IA recibe un objetivo, lo divide en pasos, usa herramientas (bases de datos, API, hojas de cálculo) y ejecuta acciones con poca intervención humana, en lugar de limitarse a responder preguntas como un chatbot. La base técnica de este comportamiento es el patrón ReAct, que intercala el razonamiento del modelo de lenguaje con acciones sobre herramientas externas y observa el resultado antes de decidir el siguiente paso (Yao et al., 2022). Varios agentes pueden colaborar, cada uno con un rol definido, en lo que se conoce como sistemas multiagente.

**Justificación.** En 2025 y 2026 la mayoría de los agentes se quedó en fase piloto, principalmente por la dificultad de integrarlos con los sistemas de la empresa. Estándares de conexión como el *Model Context Protocol* (MCP) y las plataformas de agentes de los grandes proveedores reducen ese obstáculo. Korolov (2026) coincide en que la IA agéntica pasará de pilotos a producción, y Gartner dedica a este tema uno de los tres ejes de su reporte 2027, *gobernar la plataforma de agentes autónomos* (Bednarz, 2026). Por ello, considero que 2027 será el año en que los agentes pasen de demostraciones a procesos medidos con indicadores de negocio.

**Caso de uso.** En un banco, un agente de cobranzas revisa la mora del día, segmenta a los clientes según su riesgo de impago, redacta mensajes personalizados por WhatsApp, agenda llamadas para los casos críticos y registra los resultados en el CRM. Un analista humano solo aprueba las excepciones.

**Relación con ML/IA.** El agente combina un modelo de lenguaje de gran tamaño (LLM), que entiende y redacta, con modelos clásicos de ML: la segmentación es un problema de *clustering* (aprendizaje no supervisado) y el riesgo de impago es un problema de clasificación (aprendizaje supervisado). Representa el nivel más alto de madurez analítica descrito en el curso, la optimización, porque el sistema predice y además actúa sobre la predicción.

### 4.2. Modelos pequeños y especializados (SLM)

**Descripción.** Los *small language models* (SLM) son modelos de lenguaje de pocos miles de millones de parámetros, entrenados o ajustados para un dominio concreto (legal, médico, financiero, agrícola). Se obtienen mediante técnicas como la destilación de conocimiento, que transfiere lo aprendido por un modelo grande a uno más compacto (Hinton et al., 2015), el *fine-tuning* y la cuantización.

**Justificación.** Los modelos grandes son costosos, lentos y obligan a enviar datos sensibles a la nube. Un modelo pequeño bien ajustado puede igualar a uno grande en su tarea específica, a una fracción del costo y ejecutándose en un servidor propio o incluso en una laptop. Belcak et al. (2025) sostienen que los modelos pequeños son suficientemente capaces, más adecuados y más económicos para la mayoría de las invocaciones dentro de sistemas agénticos, y proponen un procedimiento para migrar agentes de LLM a SLM. Ferrer (2026) recoge la estimación de Gartner según la cual en 2027 las organizaciones usarán modelos pequeños y específicos tres veces más que los modelos grandes de propósito general; Korolov (2026) también señala el auge de los modelos específicos por dominio. A mi criterio, para las empresas medianas peruanas esta tendencia es la que hace económicamente viable la IA.

**Caso de uso.** Una cooperativa agraria ajusta un modelo pequeño con sus manuales técnicos, fichas de plagas y normas de exportación. Los técnicos de campo lo consultan desde el celular, incluso sin buena conexión, para diagnosticar problemas del cultivo y verificar requisitos de certificación.

**Relación con ML/IA.** Es una aplicación de *transfer learning*: se parte de un modelo preentrenado y se ajusta con datos propios. Exige las mismas buenas prácticas estudiadas en el curso: separar los datos de entrenamiento y de prueba, evaluar con métricas y evitar el sobreajuste.

### 4.3. Modelos cuantitativos (LQM) para pronóstico

**Descripción.** Gartner denomina *large quantitative models* (LQM) a las arquitecturas neuronales diseñadas para datos numéricos y tabulares, no para texto. Modelan sistemas complejos con métodos matemáticos y necesitan mucha menos memoria y cómputo que un LLM. En la misma línea se encuentran los modelos fundacionales para series de tiempo, como Chronos, que convierte las series en secuencias de *tokens* y las modela con un *transformer* preentrenado para pronosticar sin entrenamiento adicional (Ansari et al., 2024), y para datos tabulares, como TabPFN, que resuelve problemas de clasificación tabular en una sola pasada del modelo (Hollmann et al., 2022).

**Justificación.** La mayor parte de las decisiones de negocio se toma con números (ventas, inventarios, precios, demanda) y no con texto, un terreno en el que los LLM son débiles. Gartner prevé que para 2030 los LQM reemplazarán a los LLM en el 25 % de las tareas de pronóstico estratégico y modelamiento operativo de las principales funciones empresariales (Bednarz, 2026). Considero que esta es la tendencia más cercana al trabajo cotidiano de un científico de datos.

**Caso de uso.** Una cadena de supermercados pronostica la demanda diaria de 20 000 productos por tienda. Un modelo fundacional de series de tiempo, del tipo de Chronos (Ansari et al., 2024), genera pronósticos base para todos los productos, y el equipo de datos solo construye modelos a medida para los 200 productos más importantes.

**Relación con ML/IA.** Es la evolución directa de la regresión y del *forecasting* vistos en el curso. El escalamiento de variables (*feature scaling*), la regresión multivariable y la evaluación con datos de prueba siguen siendo necesarios para validar estos modelos.

### 4.4. IA multimodal: voz, visión y modelos del mundo

**Descripción.** Son modelos que entienden y generan varios tipos de datos a la vez: texto, imagen, audio y video. Gartner destaca dos variantes para 2027: los modelos de razonamiento sobre voz (*speech reasoning models*), que razonan directamente con el audio sin transcribirlo, y los modelos del mundo (*world models*), que aprenden cómo funciona un entorno físico para simular lo que ocurrirá y guiar a robots o vehículos (Bednarz, 2026). Ambas variantes tienen antecedentes en la investigación reciente: Moshi es un modelo fundacional de voz y texto que sostiene diálogos hablados en tiempo real sin pasar por una transcripción intermedia (Défossez et al., 2024), y la idea de entrenar un agente dentro de un modelo generativo del entorno fue planteada por Ha y Schmidhuber (2018).

**Justificación.** La IA sale de la pantalla de chat y llega a los centros de atención, las plantas industriales y el campo. Gartner prevé que para 2030 más del 70 % de las interacciones de voz de las empresas serán atendidas de forma autónoma por modelos de voz, frente a menos del 10 % en 2026, y que el 40 % de las aplicaciones de robótica incorporará modelos del mundo, frente a menos del 1 % en 2025 (Bednarz, 2026).

**Caso de uso.** En minería, cámaras y sensores instalados en camiones y fajas transportadoras alimentan un modelo que detecta desgaste de equipos, condiciones inseguras o personas en zonas de riesgo, y alerta al operador en tiempo real.

**Relación con ML/IA.** Se basa en *deep learning* y redes neuronales aplicadas a la visión artificial y al procesamiento de voz, dos de los ejemplos prácticos presentados en el curso. Se trata de clasificación supervisada a gran escala sobre datos no estructurados, lo que corresponde a la variedad, una de las cuatro V del Big Data.

### 4.5. Datos listos para IA y capas semánticas

**Descripción.** Consiste en preparar los datos de la empresa para que la IA los interprete correctamente: catálogos, definiciones de negocio comunes (capa semántica), grafos de conocimiento y plataformas que entregan el contexto adecuado a los modelos y agentes. Gartner denomina a estas últimas *AI context platforms* (Bednarz, 2026).

**Justificación.** Con modelos cada vez más parecidos entre proveedores, la ventaja competitiva reside en los datos propios. Gartner estima que para 2027 las organizaciones que prioricen la semántica en sus datos listos para IA aumentarán hasta en 80 % la precisión de la IA agéntica y reducirán sus costos hasta en 60 % (Bednarz, 2026). A mi criterio, el principio de "basura entra, basura sale" sigue plenamente vigente con la IA generativa.

**Caso de uso.** Una aseguradora define en una capa semántica qué significa "cliente activo", "siniestro" o "prima neta". Cuando un gerente pregunta a un asistente de IA cuál fue la siniestralidad del trimestre por región, el asistente usa esas definiciones y responde con la misma cifra que el reporte oficial de BI.

**Relación con ML/IA.** Corresponde a las fases de comprensión y preparación de los datos de CRISP-DM, que suelen consumir la mayor parte del tiempo de un proyecto. Técnicas como la generación aumentada por recuperación (RAG), que combina un recuperador de documentos con un modelo generativo para responder con información de la propia organización (Lewis et al., 2020), y su extensión con grafos de conocimiento, GraphRAG, que construye un grafo de entidades y resúmenes por comunidad para responder preguntas globales sobre un corpus (Edge et al., 2024), conectan esos datos con los modelos.

### 4.6. Gobierno, seguridad e identidad de la IA

**Descripción.** Es el conjunto de prácticas y herramientas que hacen confiable a la IA: inventario y documentación de modelos, por ejemplo mediante *model cards* que registran el uso previsto y el desempeño por grupos de población (Mitchell et al., 2018); monitoreo de su desempeño; explicabilidad; control de sesgos; y una identidad para cada agente que define qué puede hacer, con qué permisos y con registro de cada acción.

**Justificación.** A mayor autonomía de la IA, mayor riesgo. Gartner advierte que para 2028 el 25 % de las brechas de seguridad empresariales se originará en el abuso de agentes de IA, por privilegios de máquina no gestionados y prácticas de credenciales heredadas (Bednarz, 2026). Korolov (2026) identifica a los "agentes en la sombra" como un riesgo de seguridad emergente. Las regulaciones, como la Ley de IA de la Unión Europea y la normativa peruana sobre IA, también exigen transparencia y gestión de riesgos. A mi criterio, sin gobierno no habrá adopción a escala, sobre todo en banca y sector público.

**Caso de uso.** Un banco que aprueba créditos con un modelo de ML monitorea cada mes si el modelo empieza a degradarse porque la relación entre las variables y el incumplimiento cambió con el tiempo (*concept drift*; Lu et al., 2020), explica a cada cliente rechazado los factores principales de la decisión y mantiene un modelo retador (*challenger*) que compite con el vigente antes de reemplazarlo.

**Relación con ML/IA.** Es la fase de despliegue y monitoreo de CRISP-DM y el esquema *champion-challenger* presentado en el curso. Se apoya en MLOps, en métricas de evaluación y en técnicas de explicabilidad de modelos.

### 4.7. IA soberana y eficiente

**Descripción.** Son estrategias para no depender de un solo proveedor o país en la infraestructura de IA: modelos abiertos, centros de datos regionales, hardware más eficiente y arquitecturas que permitan cambiar de proveedor. Gartner la incluye en su reporte 2027 como *sovereign tech* (Bednarz, 2026).

**Justificación.** El costo de energía y cómputo de la IA crece con rapidez, y las tensiones geopolíticas llevan a gobiernos y empresas a controlar dónde residen sus datos y sus modelos. Gartner prevé que para 2030 más del 75 % de las organizaciones fuera de Estados Unidos adoptará estrategias de soberanía digital, trasladando cargas críticas para reducir el riesgo geopolítico y la dependencia de proveedores (Bednarz, 2026).

**Caso de uso.** Una entidad pública peruana despliega un modelo abierto de pesos públicos, como los de la familia Llama 2 (Touvron et al., 2023), en servidores dentro del país para clasificar y responder trámites ciudadanos, de modo que los datos personales no salgan del territorio nacional y no dependa de las tarifas de un proveedor extranjero.

**Relación con ML/IA.** Implica elegir y adaptar modelos abiertos, medir su desempeño frente a los comerciales y optimizarlos (cuantización, destilación) para que funcionen con menos recursos. La vinculo con el concepto de plataforma analítica del curso: la decisión de qué herramientas usar también es estratégica.

## 5. Conclusiones

Del análisis anterior extraigo cuatro conclusiones:

- En 2027 la IA pasa de **generar contenido** a **actuar**: los agentes ejecutan procesos completos, y por ello el gobierno y la seguridad se vuelven tan importantes como el modelo.
- La IA se **especializa**: modelos pequeños, cuantitativos o multimodales diseñados para tareas concretas reemplazan al modelo único de propósito general.
- Los **datos** siguen siendo el factor decisivo. Las fases de comprensión y preparación de datos de CRISP-DM son hoy más relevantes, no menos.
- Las técnicas clásicas estudiadas en el curso (regresión, clasificación, *clustering* y evaluación con datos de prueba) continúan siendo la base sobre la que se construyen estas tendencias.

## Referencias

Ansari, A. F., Stella, L., Turkmen, C., et al. (2024). *Chronos: Learning the language of time series*. arXiv. https://arxiv.org/abs/2403.07815

Bednarz, A. (2026, 20 de octubre). Gartner's top tech trends for 2027 expand—and constrain—AI capabilities. *Network World*. https://www.networkworld.com/article/4238030/gartners-top-tech-trends-for-2027-expand-and-accelerate.html

Belcak, P., Heinrich, G., Diao, S., et al. (2025). *Small language models are the future of agentic AI*. arXiv. https://arxiv.org/abs/2506.02153

Défossez, A., Mazaré, L., Orsini, M., et al. (2024). *Moshi: A speech-text foundation model for real-time dialogue*. arXiv. https://arxiv.org/abs/2410.00037

Edge, D., Trinh, H., Cheng, N., et al. (2024). *From local to global: A Graph RAG approach to query-focused summarization*. arXiv. https://arxiv.org/abs/2404.16130

Ferrer, J. (2026, 3 de febrero). The future of AI: Trends you need to know. *DataCamp*. https://www.datacamp.com/blog/future-of-ai

Ha, D., & Schmidhuber, J. (2018). *World models*. arXiv. https://arxiv.org/abs/1803.10122

Hinton, G., Vinyals, O., & Dean, J. (2015). *Distilling the knowledge in a neural network*. arXiv. https://arxiv.org/abs/1503.02531

Hollmann, N., Müller, S., Eggensperger, K., & Hutter, F. (2022). *TabPFN: A transformer that solves small tabular classification problems in a second*. arXiv. https://arxiv.org/abs/2207.01848

Korolov, M. (2026, 5 de febrero). 10 AI predictions for 2026. *CIO*. https://www.cio.com/article/3630070/12-ai-predictions-for-2026.html

Lewis, P., Perez, E., Piktus, A., et al. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks*. arXiv. https://arxiv.org/abs/2005.11401

Lu, J., Liu, A., Dong, F., et al. (2020). *Learning under concept drift: A review*. arXiv. https://arxiv.org/abs/2004.05785

Mitchell, M., Wu, S., Zaldivar, A., et al. (2018). *Model cards for model reporting*. arXiv. https://arxiv.org/abs/1810.03993

Rodríguez, J. (2026). *PDE en Data Science, Machine Learning e Inteligencia Artificial* [Diapositivas de la sesión 01]. Universidad Nacional Agraria La Molina.

Touvron, H., Martin, L., Stone, K., et al. (2023). *Llama 2: Open foundation and fine-tuned chat models*. arXiv. https://arxiv.org/abs/2307.09288

Yao, S., Zhao, J., Yu, D., et al. (2022). *ReAct: Synergizing reasoning and acting in language models*. arXiv. https://arxiv.org/abs/2210.03629
