# Semana 04 — Visualización de Datos y Storytelling

> *Del dato crudo a la decisión ejecutiva.* Esta semana cierra el bloque
> descriptivo y diagnóstico del curso: después de limpiar y explorar datos
> (semana 02), se aprende a **comunicarlos** para que habiliten decisiones.

## Objetivos de aprendizaje

Al terminar la semana, el estudiante será capaz de:

1. Explicar el rol de la visualización en la cadena de valor del dato
   (*Insight Supply Chain*) y en la arquitectura de datos (capa de
   presentación sobre un modelo semántico).
2. Seleccionar el tipo de gráfico según el **mensaje** que se quiere
   comunicar: comparación, composición, distribución o relación.
3. Aplicar principios de diseño: *data-ink ratio*, atributos preatentivos y
   uso disciplinado del color.
4. Construir un dashboard en **Power BI** con modelo estrella y medidas DAX.
5. Reproducir y ampliar el mismo análisis con **Plotly** y publicarlo como app
   con **Streamlit**.
6. Estructurar hallazgos como una **narrativa** (contexto, tensión, clímax y
   resolución) que termine en recomendaciones accionables.

## Ruta de la semana

El trabajo se hace en **dos pasos principales y una extensión**, siempre sobre
el mismo caso: los gastos del área de RRHH entre enero y agosto de 2019. Usar
el mismo caso permite comparar las herramientas en igualdad de condiciones.

```mermaid
flowchart LR
    T["0. Teoría<br>material/s4_pde_dsmlia.md"] --> P1["Paso 1<br>Power BI<br>powerbi/"]
    P1 --> P2["Paso 2<br>Plotly<br>plotly/main.ipynb"]
    P2 --> P3["Paso 3 (extensión)<br>Streamlit<br>streamlit/app.py"]
    P3 --> C["Cierre<br>Storytelling y<br>recomendaciones"]
    classDef paso fill:#94F8FD,stroke:#1B1B2D,color:#13121D
    class P1,P2 paso
```

| Orden | Actividad | Material | Resultado esperado |
|---:|---|---|---|
| 0 | Estudiar la teoría de la sesión | [material/s4_pde_dsmlia.md](material/s4_pde_dsmlia.md) | Criterios para elegir y diseñar visualizaciones |
| 1 | Construir el dashboard en Power BI | [powerbi/README.md](powerbi/README.md) | `.pbix` con modelo estrella, 4 medidas DAX y 9 visuales |
| 2 | Reproducir y ampliar con Plotly | [plotly/README.md](plotly/README.md), [plotly/main.ipynb](plotly/main.ipynb) | Mismas cifras, dashboard en HTML e insight de sobreejecución |
| 3 | Publicar como app web (extensión) | [streamlit/README.md](streamlit/README.md) | App con filtros y KPIs prorrateados |

**¿Por qué en este orden?** Power BI obliga a pensar primero en el **modelo**
(tablas, relaciones y medidas) con una interfaz visual. Una vez entendido el
modelo, en Plotly se vuelve a construir ese mismo modelo en código: así se ve
qué hace la herramienta por debajo y se gana flexibilidad para el análisis.
Streamlit cierra el ciclo y convierte ese código en un producto para el
usuario final.

## Temas

1. La visualización como puente hacia el valor del negocio.
2. Señal frente a ruido: *data-ink ratio* y atributos preatentivos.
3. Diagnóstico para seleccionar el gráfico correcto.
4. La capa de presentación en la arquitectura de datos (raw → warehouse →
   capa semántica → BI).
5. Herramientas: Power BI (DAX), Tableau (exploración) y Python
   (Plotly/Streamlit), con su matriz de decisión.
6. Storytelling: arco narrativo y embudo hacia recomendaciones.
7. Caso práctico: retail peruano (arquitectura medallion y dashboard
   ejecutivo).

## Apuntes

- **Insight Supply Chain.** Dato crudo (*storage*) → información
  (*analytics*) → insight (*storytelling*) → acción (*decisión ejecutiva*).
  Un dashboard solo crea valor si alguien lo usa para decidir.
- **Data-ink ratio** (Tufte). Es la proporción de "tinta" que representa
  datos. Todo elemento que no representa datos (3D, sombras, cuadrículas
  densas, leyendas redundantes) debe justificarse o eliminarse.
- **Atributos preatentivos.** Color, tamaño, posición y forma se perciben antes
  de leer. Si se usan para *todo*, dejan de guiar la atención: por eso el
  rojo se reserva para las alertas.
- **Selección del gráfico.**

  | Mensaje | Gráfico recomendado | Evitar |
  |---|---|---|
  | Comparación | Barras (horizontales si hay muchas categorías) | 3D |
  | Composición | Barras apiladas, cascada; anillo solo con 2–3 partes | Circular con muchas categorías |
  | Distribución | Histograma, boxplot | — |
  | Relación | Dispersión, burbujas | — |
  | Tendencia | Líneas | Barras con muchos periodos |

- **Modelo semántico.** Las herramientas de BI son la punta del iceberg.
  Detrás hay un modelo (hechos, dimensiones y medidas) que garantiza que
  todos calculen lo mismo. En el caso práctico se usa la arquitectura
  medallion: **Bronze** (crudo), **Silver** (limpio) y **Gold** (semántico).
- **Medidas DAX y contexto de filtro.** Una medida se recalcula según los
  filtros activos de cada visual. `DIVIDE` evita la división entre cero.
- **Storytelling.** Los tomadores de decisión recuerdan la **tensión** y la
  **resolución**, no las tablas. Para pasar de "mira todo lo que hice" a
  "esto es lo que necesitas saber y hacer", el cierre es 1 dashboard + 3
  recomendaciones.
- **Lección del caso de la semana.** El panel muestra 76.6 % de ejecución,
  pero compara 8 meses con el presupuesto de 12. Contra el presupuesto
  prorrateado, la ejecución real es **114.9 %**. **Contra qué meta** se
  compara es tan importante como el gráfico.

## Archivos de trabajo

| Archivo | Ubicación | Origen |
|---|---|---|
| Datos (Gastos, Presupuesto, Calendario) | [`data/sample/rrhh_gastos_2019.xlsx`](../../data/sample/rrhh_gastos_2019.xlsx) | `Base de Datos.xlsx` del docente (idéntico en las 3 carpetas) |
| Solución Power BI | [`powerbi/panel_analisis_gastos_rrhh.pbix`](powerbi/panel_analisis_gastos_rrhh.pbix) | `Panel Análisis de Gastos RRHH.pbix` |
| Fondo del panel | [`powerbi/fondo.svg`](powerbi/fondo.svg) | `Fondo.svg` |
| Panel terminado | [powerbi/panel_terminado.md](powerbi/panel_terminado.md) | PDF exportado de Power BI, transcrito |
| App Streamlit | [`streamlit/app.py`](streamlit/app.py) | `app.py` del docente, con la ruta adaptada |

## Desarrollo

- `main.ipynb`: notebook libre para pruebas de la semana.
- El desarrollo guiado está en las carpetas de cada paso: `powerbi/`,
  `plotly/` y `streamlit/`.

## Dudas o pendientes

- [ ] Abrir el `.pbix` en Power BI Desktop y agregar la medida
      `Presupuesto Prorrateado` propuesta en el paso 1.
- [ ] Probar la app de Streamlit en local.

## Recursos

- Edward Tufte, *The Visual Display of Quantitative Information*.
- Cole Nussbaumer Knaflic, *Storytelling with Data*.
- [Documentación de DAX](https://learn.microsoft.com/es-es/dax/)
- [Plotly para Python](https://plotly.com/python/)
- [Documentación de Streamlit](https://docs.streamlit.io/)

## Tareas relacionadas

- [Assignment 04](../../assignments/assignment_04/README.md): dashboard de
  capacitación del personal (RRHH) con Plotly.
