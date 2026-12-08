# Paso 3 (extensión) — Publicar el análisis con Streamlit

> **Objetivo del paso:** convertir el análisis del paso 2 en una **aplicación
> web interactiva**, sin escribir HTML ni JavaScript (diapositiva 8:
> *Compilación automática, sin front-end*).

## ¿Qué aporta frente a Power BI y Plotly?

| | Power BI (paso 1) | Plotly en notebook (paso 2) | Streamlit (paso 3) |
|---|---|---|---|
| Interactividad | Filtros cruzados nativos | Tooltips, zoom y menús simples | Filtros con widgets y recálculo de KPIs |
| Lógica de negocio | DAX | pandas | pandas (la misma del paso 2) |
| Distribución | Power BI Service (licencia) | Archivo HTML | Servidor web propio o Streamlit Community Cloud |
| Audiencia típica | Gerencia | Analistas y data scientists | Usuarios de negocio con apps a medida |

## Cómo ejecutarla

Desde la **raíz del repositorio**:

```bash
pip install -r sessions/week_04/streamlit/requirements.txt
streamlit run sessions/week_04/streamlit/app.py
```

Se abre en `http://localhost:8501`. La app lee el Excel de
[`data/sample/rrhh_gastos_2019.xlsx`](../../../data/sample/rrhh_gastos_2019.xlsx)
con una ruta relativa al propio archivo, así que no depende de la carpeta
desde donde se lance.

## Cómo está construida (`app.py`)

```mermaid
flowchart TB
    A["1. set_page_config<br>(título, ícono, layout wide)"] --> B["2. load_data() con @st.cache_data<br>(lee las 3 hojas y une el modelo)"]
    B --> C["3. Sidebar: filtros<br>Trimestre y Categoría"]
    C --> D["4. KPIs prorrateados<br>(gasto, presupuesto de N meses,<br>variación, % ejecución)"]
    D --> E["5. Layout: st.metric ×4,<br>2 gráficos Plotly y tabla de detalle"]
```

1. **`@st.cache_data`**: Streamlit vuelve a ejecutar el script completo con
   cada interacción. La caché evita leer el Excel una y otra vez.
2. **Filtros en la barra lateral** (`st.sidebar.selectbox`): filtran el
   `DataFrame` antes de calcular nada. Es el equivalente al contexto de filtro
   de Power BI.
3. **KPIs con presupuesto prorrateado**: el presupuesto se ajusta a los meses
   seleccionados, `presupuesto anual / 12 × meses`. Es la corrección propuesta
   en los pasos 1 y 2, ahora dinámica.
4. **`st.metric` con `delta`**: muestra la variación. Con
   `delta_color="inverse"`, un % de ejecución sobre 100 se pinta como algo
   negativo.
5. **`st.plotly_chart`**: incrusta las mismas figuras de Plotly del paso 2.

## Resultados de verificación

La app se probó con `streamlit.testing` (Streamlit 1.68):

| Filtro | Gastos Reales | Presupuesto | Variación | % Ejecución |
|---|---:|---:|---:|---:|
| Todos / Todas | S/ 475,650.00 | S/ 414,000.00 (8 meses) | S/ -61,650.00 | 114.89 % |
| T1 / Todas | S/ 178,570.00 | S/ 155,250.00 (3 meses) | S/ -23,320.00 | 115.02 % |
| T1 / Sueldo Base | S/ 102,536.00 | S/ 87,500.00 (3 meses) | S/ -15,036.00 | 117.18 % |

## Cambios respecto al original del docente

- Ruta del Excel relativa al repositorio, en lugar de `"Base de Datos.xlsx"`.
- `use_container_width=True` → `width="stretch"`, porque el argumento antiguo
  está obsoleto en Streamlit reciente.
- No se incluyó `Codigo_App.txt`. Es una versión anterior de la app que usa
  columnas (`Monto_Gasto_PEN`, `ID_Sucursal`, …) que no existen en el Excel de
  la sesión.

## Ideas para extenderla

- Agregar el gráfico de ejecución prorrateada por categoría del paso 2, con
  rojo solo para las categorías sobreejecutadas.
- Reemplazar los `selectbox` por `multiselect` o por un `slider` de meses.
- Desplegarla en [Streamlit Community Cloud](https://streamlit.io/cloud)
  desde el repositorio de GitHub.
