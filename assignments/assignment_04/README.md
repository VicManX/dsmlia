# Tarea 04: Dashboard de capacitación del personal (RRHH)

## Información

- **Fecha de asignación:** Semana 04
- **Fecha de entrega:** Diciembre de 2026
- **Estado:** Entregado

## Objetivo

Diseñar un dashboard interactivo para analizar el **estado de capacitación**, el
**progreso formativo** y la **satisfacción** del personal, segmentado por sede,
área, sexo y periodo. El enunciado completo está en
[enunciado.md](enunciado.md).

## Enunciado y requisitos

- **Herramienta:** Power BI o gráficos interactivos con Plotly. Se eligió **Plotly**.
- **Entregable:** archivo `.pbix` o `.ipynb`. Aquí son [`main.ipynb`](main.ipynb) y el
  dashboard interactivo [`figures/07_dashboard.html`](figures/07_dashboard.html)
  (autónomo, abre sin internet).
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

`main.ipynb` se ejecuta de principio a fin desde esta carpeta, en el ambiente
`dsmlia` (Python 3.12) con pandas, NumPy, Plotly y openpyxl. Para exportar los
PNG hace falta `kaleido` y un Chrome (`plotly_get_chrome`); si no están, el
notebook avisa y guarda solo el HTML. Las figuras se guardan en
[`figures/`](figures/):

```bash
conda env create -f environment.yml
conda activate dsmlia
plotly_get_chrome -y
jupyter nbconvert --to notebook --execute --inplace main.ipynb
```

Las dependencias exactas están en [`environment.yml`](environment.yml). La
carpeta [`entrega/`](entrega/) contiene las copias con el nombre que pide el
docente: `tarea4_porrasvictor.ipynb`, `tarea4_porrasvictor.html` (dashboard) y
`environment.yml`.

- **HTML interactivo:** para abrir en el navegador. Incluye tooltips, zoom y
  menús para filtrar: el dashboard final filtra todos sus paneles por sede,
  área, sexo o año; las figuras 4.2 y 4.3 filtran por sede o área y cambian
  entre conteo y %.
- **PNG:** vista estática.

| Sección | Contenido |
|---|---|
| 1. Cargar y perfilar | Tipos, nulos y frecuencias de cada campo |
| 2. Calidad de datos | 5 hallazgos y la decisión tomada en cada uno |
| 3. Medidas | Definición y fórmula de los 6 KPIs (incluido el índice de satisfacción de 1 a 3) |
| 4. Visuales obligatorios | Tarjetas, columnas por área y barras por sede, con filtros |
| 5. Análisis segmentado | KPIs por sede, área, sexo y año; satisfacción por progreso; mapa de calor |
| 6. Dashboard final | Composición sobre la plantilla SVG, con menús de sede, área, sexo y año |
| 7. Hallazgos | 7 hallazgos, 4 recomendaciones y verificación del enunciado |

## Versión Power BI (proyecto `.pbip`)

Además del notebook, la carpeta [`powerbi/`](powerbi/) contiene el mismo
dashboard como proyecto de Power BI Desktop, generado en formato de texto
(modelo TMSL con `model.bim` e informe PBIR). Trae el modelo con la tabla
`RRHH` leída desde el Excel, las columnas derivadas (`Año`, `Trimestre`,
`Puntaje satisfacción`, `Inconsistente`), las medidas DAX de los 6 KPIs y una
página con los segmentadores de sede, área, sexo y año, las 6 tarjetas, las
columnas de condición por área, las barras de progreso por sede, la dona de
satisfacción, las columnas por año y la matriz área por sede.

Para obtener el `.pbix`:

1. Abrir `powerbi/tarea4_porrasvictor.pbip` con Power BI Desktop (versión de
   2025 o posterior, que ya lee el formato PBIR).
2. Si pregunta por la ruta del Excel, cambiar el parámetro `RutaExcel`
   (Inicio > Transformar datos > Editar parámetros) a la ubicación de
   `RRHH.xlsx` y pulsar **Actualizar**.
3. Archivo > Guardar como > `tarea4_porrasvictor.pbix`.

El proyecto se generó sin Power BI Desktop, validando cada archivo JSON contra
los esquemas oficiales de Microsoft, pero no se abrió en Desktop; si al abrirlo
aparece un aviso, la primera vez conviene revisar que los visuales se vean
bien antes de guardar.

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
- [x] Se revisaron los requisitos de la entrega (tabla de cumplimiento en la
      sección 7 del notebook).
- [x] Copias con el nombre que pide el docente en `entrega/`
      (`tarea4_porrasvictor.ipynb`, `tarea4_porrasvictor.html`, `environment.yml`).
- [ ] Subir la carpeta `entrega/` al campus.
