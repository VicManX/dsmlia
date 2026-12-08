# Paso 2 — Visualización interactiva con Plotly

> **Objetivo del paso:** resolver con Python el mismo caso del paso 1 (gastos
> de RRHH, enero–agosto 2019), validar que las cifras coinciden con Power BI y
> llevar el análisis más lejos con storytelling.

El desarrollo completo está en [`main.ipynb`](main.ipynb). Se ejecuta de
principio a fin desde esta carpeta con pandas, Plotly y openpyxl; `kaleido` es
necesario solo para exportar las imágenes PNG.

## Contenido del notebook

| Sección | Qué se hace | Equivalente en Power BI |
|---|---|---|
| 1. Cargar | `pd.read_excel(sheet_name=None)` lee las 3 hojas | Power Query |
| 2. Modelar | `merge(..., validate="many_to_one")` arma el esquema estrella | Relaciones 1:* |
| 3. Medidas | Funciones `total_gastado`, `total_presupuesto`, `saldo` y `pct_gasto`, con validación contra el panel | Medidas DAX |
| 4. Visuales | Velocímetro, tarjetas, barras, líneas, matriz con formato condicional, anillo y columnas | Visuales del panel |
| 5. Dashboard | Figura compuesta con `make_subplots`, exportada a HTML | Página *Panel* |
| 6. Storytelling | Presupuesto prorrateado, gasto vs. meta, alerta por categoría y filtro por trimestre | Medida `Presupuesto Prorrateado` |
| 7. Conclusiones | Arco contexto → tensión → clímax → resolución y 3 recomendaciones | — |

## Resultados principales

| Indicador | Valor |
|---|---:|
| Total gastado (8 meses) | S/ 475,650 |
| Presupuesto anual | S/ 621,000 |
| Ejecución vs. presupuesto anual | 76.6 % |
| Presupuesto prorrateado (8/12) | S/ 414,000 |
| **Ejecución vs. presupuesto prorrateado** | **114.9 %** |
| Proyección de cierre de año | ≈ S/ 713,475 (+14.9 %) |

<img src="figures/06_dashboard.png" width="720" alt="Dashboard compuesto en Plotly">

<img src="figures/08_alerta_categorias.png" width="720" alt="Ejecución prorrateada por categoría">

## Figuras exportadas

Cada figura se guarda como **HTML interactivo** (ábrelo en el navegador) y
como **PNG** estático en [`figures/`](figures/):

| Figura | Archivos |
|---|---|
| Indicadores | `01_indicadores` |
| Gasto por categoría | `02_categoria` |
| Gasto por mes | `03_mes` |
| Matriz con formato condicional | `04_matriz` |
| Semestre y trimestre | `05_periodos` |
| Dashboard compuesto | `06_dashboard` |
| Gasto mensual vs. meta | `07_gasto_vs_meta` |
| Alerta por categoría | `08_alerta_categorias` |
| Filtro por trimestre (solo HTML) | `09_filtro_trimestre` |

## Material del docente

El notebook original `S4_Visualización_Interactiva_con_Plotly.ipynb` tiene 4
celdas. Hace la unión de tablas, la evolución mensual contra la meta y el
gasto por categoría con su % de ejecución a 8 meses (con una celda
duplicada). Esas ideas están incluidas y ampliadas en las secciones 2, 6.2 y
6.3 de `main.ipynb`.
