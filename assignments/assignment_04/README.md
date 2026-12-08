# Tarea 04 — Dashboard de capacitación del personal (RRHH)

## Información

- **Fecha de asignación:** Semana 04
- **Fecha de entrega:** Por completar
- **Estado:** En curso

## Objetivo

Diseñar un dashboard interactivo para analizar el **estado de capacitación**, el
**progreso formativo** y la **satisfacción** del personal, segmentado por sede,
área, sexo y periodo. El enunciado completo está en
[enunciado.md](enunciado.md).

## Enunciado y requisitos

- **Herramienta:** Power BI o gráficos interactivos con Plotly. Se eligió **Plotly**.
- **Entregable:** archivo `.pbix` o `.ipynb`; aquí es [`main.ipynb`](main.ipynb).
- **KPIs mínimos:** total de colaboradores, total capacitados, % capacitados,
  % cursos terminados, índice promedio de satisfacción y total de
  postulaciones.
- **Visualizaciones obligatorias:** tarjetas KPI; columnas con la condición de
  capacitación por área; barras con el progreso del curso por sede.

## Datos

- **Archivo:** `RRHH.xlsx` del docente (hoja `Datos`, 380 colaboradores × 10
  campos), copiado en
  [`data/sample/rrhh_capacitacion.xlsx`](../../data/sample/rrhh_capacitacion.xlsx).
- **Plantilla visual:** [`fondo_kpi_report.svg`](fondo_kpi_report.svg), fondo
  1280 × 720 entregado con la tarea. El logo de la plantilla se cubre con el
  título del dashboard.

## Ejecución

`main.ipynb` se ejecuta de principio a fin desde esta carpeta. Requiere pandas,
NumPy, Plotly y openpyxl, y `kaleido` solo para exportar PNG. Las figuras se
guardan en [`figures/`](figures/):

- **HTML interactivo:** para abrir en el navegador. Incluye tooltips, zoom y
  menús para filtrar por sede o área y cambiar entre conteo y %.
- **PNG:** vista estática.

| Sección | Contenido |
|---|---|
| 1. Cargar y perfilar | Tipos, nulos y frecuencias de cada campo |
| 2. Calidad de datos | 5 hallazgos y la decisión tomada en cada uno |
| 3. Medidas | Definición y fórmula de los 6 KPIs (incluido el índice de satisfacción 1–3) |
| 4. Visuales obligatorios | Tarjetas, columnas por área y barras por sede, con filtros |
| 5. Análisis segmentado | KPIs por sede, área, sexo y año; satisfacción por progreso; mapa de calor |
| 6. Dashboard final | Composición sobre la plantilla SVG |
| 7. Hallazgos | 7 hallazgos, 4 recomendaciones y verificación del enunciado |

## Resultados y conclusiones

<img src="figures/07_dashboard.png" width="900" alt="Dashboard final de capacitación RRHH">

| KPI | Valor |
|---|---:|
| Total de colaboradores | 380 |
| Total capacitados | 112 |
| % capacitados | 29.5 % |
| % cursos terminados | 33.2 % |
| Índice de satisfacción | 2.10 / 3 |
| Postulaciones (Aplica) | 221 |

Hallazgos principales:

- Menos de un tercio del personal está capacitado y el 31.8 % no ha iniciado
  el curso.
- **Concepción** es la sede crítica: tiene la menor tasa de capacitados
  (24.5 %) y la peor satisfacción (1.91).
- La satisfacción es la misma entre quienes terminaron el curso y quienes
  siguen en proceso. El problema está en el curso, no en el avance.
- Calidad de datos: el 22.4 % de los registros tiene condición de
  capacitación y progreso del curso contradictorios. Además, el campo
  condición incluye un valor *En proceso* que el enunciado no menciona.

## Lista de entrega

- [x] El análisis se puede ejecutar de principio a fin.
- [x] Las rutas usadas son relativas al repositorio.
- [x] No hay credenciales ni datos sensibles.
- [x] Las figuras y conclusiones están actualizadas.
- [ ] Se revisaron los requisitos de la entrega.
- [ ] Renombrar el entregable según la nota del docente
      (`TAREA4 – APELLIDOS Y NOMBRE`) y subirlo al campus.
