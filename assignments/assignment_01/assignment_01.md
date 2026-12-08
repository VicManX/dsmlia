# Assignment 01 — Tendencias tecnológicas para el 2027 en ML e IA

## Información

- **Sesión relacionada:** Semana 01 — Introducción a Data Science y Business
  Analytics.
- **Fecha de asignación:** Por completar.
- **Fecha de entrega:** Por completar.
- **Estado:** En curso (borrador para revisar y ajustar).
- **Entregable principal:** `assignment_01.md`.

## Enunciado

> Tendencias tecnológicas para el 2027 en Machine Learning e Inteligencia
> Artificial, según criterio propio, explicando el porqué, con un ejemplo o
> caso de uso y su relación con ML/IA.

La diapositiva 14 de la sesión
([s1_pde_datascience.md](../../sessions/week_01/s1_pde_datascience.md#diapositiva-14--tendencias-de-gartner-y-tarea))
plantea la tarea con Gartner como referencia.

## Criterio de selección

No se trata de repetir una lista de consultoras, sino de elegir las tendencias
que, a mi criterio, cumplen tres condiciones:

1. **Madurez en 2027:** ya existen productos o pilotos en 2026 y se espera que
   en 2027 pasen a producción en empresas, no solo en laboratorios.
2. **Impacto en el trabajo con datos:** cambian cómo se recolectan, preparan,
   modelan o despliegan los datos, es decir, alguna fase de CRISP-DM.
3. **Aplicabilidad local:** pueden usarse en sectores relevantes para el Perú,
   como banca, retail, agro, minería y sector público.

Como referencia se usó el reporte *Top Strategic Technology Trends for 2027*
de Gartner (20 de octubre de 2026), contrastado con otras fuentes. Las cifras
de Gartner citadas abajo provienen de la cobertura de Network World, porque el
comunicado oficial no estaba accesible; conviene verificarlas antes de
entregar.

## Resumen

| # | Tendencia | Por qué en 2027 | Tipo de ML/IA |
|--:|-----------|-----------------|---------------|
| 1 | Agentes de IA en producción | Pasan de pilotos a procesos reales del negocio | LLM + planificación + uso de herramientas |
| 2 | Modelos pequeños y especializados (SLM) | Menor costo, privacidad y ejecución local | Destilación, fine-tuning, cuantización |
| 3 | Modelos cuantitativos (LQM) para pronóstico | La IA generativa llega a los datos numéricos y tabulares | Regresión, series de tiempo, simulación |
| 4 | IA multimodal: voz, visión y modelos del mundo | La IA deja de depender solo del texto | Deep learning multimodal, visión artificial |
| 5 | Datos listos para IA y capas semánticas | La calidad del contexto define la precisión de la IA | Ingeniería de datos, RAG, grafos de conocimiento |
| 6 | Gobierno, seguridad e identidad de la IA | Más autonomía exige más control y trazabilidad | MLOps, monitoreo, IA responsable |
| 7 | IA soberana y eficiente | Costos de energía y dependencia de proveedores | Modelos abiertos, cómputo local |

---

## 1. Agentes de IA en producción

**Qué es.** Un agente de IA no solo responde preguntas: recibe un objetivo,
lo divide en pasos, usa herramientas (bases de datos, APIs, hojas de cálculo)
y ejecuta acciones con poca intervención humana. Varios agentes pueden
colaborar, cada uno con un rol (sistemas multiagente).

**Por qué en 2027.** En 2025 y 2026 la mayoría de los agentes se quedó en
pilotos: la integración con los sistemas de la empresa era el principal
obstáculo. Estándares de conexión como el *Model Context Protocol* (MCP) y las
plataformas de agentes de los grandes proveedores reducen ese obstáculo. A mi
criterio, 2027 será el año en que los agentes pasen de "demostraciones" a
procesos con indicadores de negocio. Gartner dedica a este tema uno de los tres
ejes de su reporte 2027: *gobernar la plataforma de agentes autónomos*.

**Ejemplo o caso de uso.** En un banco, un agente de cobranzas revisa la mora
del día, segmenta a los clientes según su riesgo de impago, redacta mensajes
personalizados por WhatsApp, agenda llamadas para los casos críticos y
registra los resultados en el CRM. Un analista humano solo aprueba las
excepciones.

**Relación con ML/IA.** El agente combina un **LLM** (para entender y
redactar) con **modelos clásicos de ML**: la segmentación es un *clustering*
y el riesgo de impago es una *clasificación*, como las vistas en clase. Es la
evolución natural del nivel 8 de analytics ("optimización"): el sistema no
solo predice, también actúa.

## 2. Modelos pequeños y especializados (SLM)

**Qué es.** Modelos de lenguaje de pocos miles de millones de parámetros,
entrenados o ajustados para un dominio concreto (legal, médico, financiero,
agrícola). Se obtienen con técnicas como destilación, *fine-tuning* y
cuantización.

**Por qué en 2027.** Los modelos grandes son caros, lentos y obligan a enviar
datos sensibles a la nube. Un modelo pequeño bien ajustado puede igualar a uno
grande en su tarea específica, a una fracción del costo y ejecutándose en un
servidor propio o incluso en una laptop. Gartner estima que en 2027 las
organizaciones usarán modelos pequeños y específicos tres veces más que los
modelos grandes de propósito general. Para empresas medianas peruanas, esto
hace la IA económicamente viable.

**Ejemplo o caso de uso.** Una cooperativa agraria ajusta un modelo pequeño
con sus manuales técnicos, fichas de plagas y normas de exportación. Los
técnicos de campo lo consultan desde el celular, incluso sin buena conexión,
para diagnosticar problemas del cultivo y verificar requisitos de
certificación.

**Relación con ML/IA.** Es *transfer learning*: se parte de un modelo
preentrenado y se ajusta con datos propios. Exige las mismas buenas prácticas
del curso: separar datos de entrenamiento y de test, evaluar con métricas y
evitar el sobreajuste.

## 3. Modelos cuantitativos (LQM) para pronóstico

**Qué es.** Gartner llama *Large Quantitative Models* (LQM) a arquitecturas
neuronales diseñadas para datos numéricos y tabulares, no para texto. Modelan
sistemas complejos con métodos matemáticos y necesitan mucha menos memoria y
cómputo que un LLM. En la misma línea están los modelos fundacionales para
series de tiempo y para datos tabulares, que pronostican sin entrenar un
modelo desde cero.

**Por qué en 2027.** La mayor parte de las decisiones de negocio se toma con
números (ventas, inventarios, precios, demanda), no con texto. Los LLM son
débiles en ese terreno. Según Gartner, para 2030 los LQM reemplazarán a los
LLM en el 25 % de las tareas de pronóstico estratégico y modelamiento
operativo. A mi criterio, es la tendencia más cercana a lo que hace un
científico de datos en el día a día.

**Ejemplo o caso de uso.** Una cadena de supermercados pronostica la demanda
diaria de 20.000 productos por tienda. Un modelo fundacional de series de
tiempo genera pronósticos base para todos los productos, y el equipo de datos
solo construye modelos a medida para los 200 productos más importantes.

**Relación con ML/IA.** Es la evolución directa de la **regresión** y del
**forecasting** (nivel 6 de analytics) vistos en la sesión. El
*feature scaling*, la regresión multivariable y la evaluación con datos de
test siguen siendo necesarios para validar estos modelos.

## 4. IA multimodal: voz, visión y modelos del mundo

**Qué es.** Modelos que entienden y generan varios tipos de datos a la vez:
texto, imagen, audio y video. Gartner destaca dos variantes para 2027:
**modelos de razonamiento sobre voz**, que razonan directamente con el audio
sin transcribirlo, y **modelos del mundo** (*world models*), que aprenden cómo
funciona un entorno físico para simular lo que pasará y guiar a robots o
vehículos.

**Por qué en 2027.** La IA sale de la pantalla de chat y llega a los call
centers, las plantas industriales y el campo. Gartner prevé que para 2030 más
del 70 % de las interacciones de voz de las empresas serán atendidas de forma
autónoma (menos del 10 % en 2026) y que el 40 % de las aplicaciones de
robótica usará modelos del mundo.

**Ejemplo o caso de uso.** En minería, cámaras y sensores en camiones y fajas
transportadoras alimentan un modelo que detecta desgaste de equipos,
condiciones inseguras o personas en zonas de riesgo, y alerta al operador en
tiempo real.

**Relación con ML/IA.** Se basa en **deep learning** y **redes neuronales**
(diapositiva 47 de la sesión) aplicadas a visión artificial y procesamiento de
voz, dos de los "ejemplos prácticos" de la diapositiva 27. Es una
clasificación supervisada a gran escala, con datos no estructurados (una de
las 4 V del Big Data: variedad).

## 5. Datos listos para IA y capas semánticas

**Qué es.** Preparar los datos de la empresa para que la IA los entienda:
catálogos, definiciones de negocio comunes (capa semántica), grafos de
conocimiento y plataformas que entregan el contexto correcto a los modelos y
agentes. Gartner lo llama *AI context platforms*.

**Por qué en 2027.** Con modelos cada vez más parecidos entre proveedores, la
ventaja competitiva está en los datos propios. Gartner estima que las
organizaciones que priorizan la semántica en sus datos aumentarán hasta en
80 % la precisión de la IA agéntica y reducirán sus costos hasta en 60 %
para 2027. A mi criterio, la frase "basura entra, basura sale" es más vigente
que nunca.

**Ejemplo o caso de uso.** Una aseguradora define en una capa semántica qué
significa "cliente activo", "siniestro" o "prima neta". Cuando un gerente le
pregunta a un asistente de IA "¿cuál fue la siniestralidad del trimestre por
región?", el asistente usa esas definiciones y responde con el mismo número
que el reporte oficial de BI.

**Relación con ML/IA.** Corresponde a las fases 2 y 3 de **CRISP-DM**
(conocimiento y preparación de los datos), que suelen consumir la mayor parte
del tiempo de un proyecto. Técnicas como RAG (*retrieval-augmented
generation*) y los grafos de conocimiento conectan esos datos con los modelos.

## 6. Gobierno, seguridad e identidad de la IA

**Qué es.** Conjunto de prácticas y herramientas para que la IA sea
confiable: inventario de modelos, monitoreo de su desempeño, explicabilidad,
control de sesgos, y una **identidad para cada agente** que define qué puede
hacer, con qué permisos y con registro de cada acción.

**Por qué en 2027.** Cuanta más autonomía tiene la IA, mayor es el riesgo.
Gartner advierte que para 2028 el 25 % de las brechas de seguridad
empresariales se originará en el abuso de agentes de IA. Además, las
regulaciones (como la Ley de IA de la Unión Europea y la normativa peruana
sobre IA) exigen transparencia y gestión de riesgos. A mi criterio, sin
gobierno no habrá adopción a escala, sobre todo en banca y sector público.

**Ejemplo o caso de uso.** Un banco que aprueba créditos con un modelo de ML
monitorea cada mes si el modelo empieza a fallar (*data drift*), explica a
cada cliente rechazado los factores principales de la decisión y mantiene un
modelo "challenger" que compite con el vigente antes de reemplazarlo.

**Relación con ML/IA.** Es la fase de **despliegue y monitoreo** de CRISP-DM
y el esquema **champion–challenger** de la diapositiva 87 de la sesión. Se
apoya en MLOps, en métricas de evaluación y en técnicas de explicabilidad de
modelos.

## 7. IA soberana y eficiente

**Qué es.** Estrategias para no depender de un solo proveedor o país en la
infraestructura de IA: modelos abiertos, centros de datos regionales,
hardware más eficiente y arquitecturas que permitan cambiar de proveedor.
Gartner la incluye como *Sovereign tech*.

**Por qué en 2027.** El costo de energía y cómputo de la IA crece rápido, y
las tensiones geopolíticas hacen que gobiernos y empresas quieran controlar
dónde están sus datos y sus modelos. Gartner prevé que para 2030 más del 75 %
de las organizaciones fuera de EE. UU. tendrá una estrategia de soberanía
digital.

**Ejemplo o caso de uso.** Una entidad pública peruana despliega un modelo
abierto en servidores dentro del país para clasificar y responder trámites
ciudadanos, de modo que los datos personales no salgan del territorio
nacional y no dependa de las tarifas de un proveedor extranjero.

**Relación con ML/IA.** Implica elegir y adaptar modelos abiertos, medir su
desempeño frente a los comerciales y optimizarlos (cuantización, destilación)
para que funcionen con menos recursos. Conecta con la **plataforma analítica**
de la sesión: la decisión de qué herramientas usar también es estratégica.

---

## Conclusiones

- En 2027 la IA pasa de **generar contenido** a **actuar**: los agentes
  ejecutan procesos completos, y por eso el gobierno y la seguridad se vuelven
  tan importantes como el modelo.
- La IA se **especializa**: modelos pequeños, cuantitativos o multimodales
  diseñados para tareas concretas reemplazan al modelo único de propósito
  general.
- Los **datos** siguen siendo el factor decisivo. Las fases de conocimiento y
  preparación de datos de CRISP-DM son hoy más relevantes, no menos.
- Las técnicas clásicas del curso (regresión, clasificación, clustering,
  evaluación con datos de test) siguen siendo la base sobre la que se
  construyen estas tendencias.

## Referencias

- Bednarz, A. (2026, 20 de octubre). *Gartner's top tech trends for 2027
  expand—and constrain—AI capabilities*. Network World.
  <https://www.networkworld.com/article/4238030/gartners-top-tech-trends-for-2027-expand-and-accelerate.html>
- Gartner (2026). *Gartner Identifies the Top Strategic Technology Trends for
  2027*.
  <https://www.gartner.com/en/newsroom/press-releases/2026-10-20-gartner-identifies-the-top-strategic-technology-trends-for-2027>
- Gartner. *Top 10 Strategic Technology Trends for 2027*.
  <https://www.gartner.com/en/articles/top-technology-trends-2027>
- DataCamp. *The Future of AI*. <https://www.datacamp.com/blog/future-of-ai>
- Korolov, M. *12 AI predictions for 2026*. CIO.
  <https://www.cio.com/article/3630070/12-ai-predictions-for-2026.html>
- Rodríguez, J. *S1 — PDE en Data Science, Machine Learning e Inteligencia
  Artificial* (presentación de la sesión 01).

## Lista de entrega

- [ ] Se confirmaron la fecha y el formato de entrega.
- [ ] Se revisó y ajustó la selección de tendencias según el criterio propio.
- [ ] Se verificaron las cifras de Gartner con la fuente oficial.
- [ ] Las referencias están citadas correctamente.
