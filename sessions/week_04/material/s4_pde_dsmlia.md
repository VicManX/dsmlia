# S4_PDE_DSMLIA — Del dato crudo a la decisión ejecutiva

> Transcripción de `S4_PDE_DSMLIA.pdf` (sesión 04). El PDF no contiene texto extraíble: el texto se transcribió desde cada diapositiva, los diagramas se redibujaron en Mermaid y las tablas se pasaron a Markdown. Solo se conservan como imagen las diapositivas cuyo valor es visual (3, 4, 7, 8 y 14).

## Diapositiva 1

**Del dato crudo a la decisión ejecutiva**

Sesión 04: Visualización de Datos y Storytelling

## Diapositiva 2

**La visualización es el puente hacia el valor del negocio**

Un dashboard que no se abre no ayuda a nadie. La visualización no trata sobre estética; trata sobre reducir la carga cognitiva para habilitar decisiones inmediatas.

**Insight Supply Chain**

```mermaid
flowchart LR
    A["[Storage]<br><b>Dato Crudo</b><br>Data Engineering<br>(Data Lakes/Warehouses)"]
    B["[Analytics]<br><b>Información</b><br>Análisis Exploratorio<br>(Modelado y métricas)"]
    C["[Storytelling]<br><b>Insight</b><br>La narrativa visual<br>(El por qué)"]
    D["[Executive Decision]<br><b>Acción</b><br>Valor de negocio<br>cuantificable"]
    A --> B --> C --> D
    classDef destino fill:#f9a825,stroke:#333,color:#000
    class D destino
```

## Diapositiva 3

<img src="../figures/s4_pde_dsmlia/slide_03.jpg" width="720" alt="Diapositiva 3">

**Maximizar la señal, minimizar el ruido visual**

Todo elemento visual que no represente datos directamente debe ser **justificado o eliminado**.

| Antes (Bajo Data-Ink Ratio) | Después (Alto Data-Ink Ratio) |
|---|---|
| Gráfico circular 3D con 7 categorías (Categorio 1 … Categorio 7), cuadrícula de fondo, leyenda separada y colores saturados; todos los elementos aparecen tachados. | Gráfico de barras horizontales simple (eje de 0 a 50), con una sola barra resaltada en color. *Atributo Preatentivo: El color guía el ojo instantáneamente.* |

## Diapositiva 4

<img src="../figures/s4_pde_dsmlia/slide_04.jpg" width="720" alt="Diapositiva 4">

**Diagnóstico para la selección del gráfico correcto**

La elección del gráfico no depende de los datos, sino del mensaje que se desea comunicar al usuario final.

| Objetivo | Para qué | Gráficos sugeridos |
|---|---|---|
| **Comparación** | Evaluar magnitudes relativas. | Barras horizontales, columnas |
| **Composición** | Entender partes de un todo. | Cascada, columnas apiladas (~~gráfico circular~~, tachado) |
| **Distribución** | Identificar frecuencias y rangos. | Histograma, diagrama de caja (boxplot) |
| **Relación** | Descubrir correlaciones. | Dispersión, burbujas |

## Diapositiva 5

**La capa de presentación dentro de la arquitectura de datos**

Las herramientas de visualización (Presentation Layer) son solo la punta del iceberg; dependen completamente de un **modelo semántico** bien estructurado.

```mermaid
flowchart BT
    R["<b>Raw Data Layer</b><br>(S3 / ADLS / Bases de Datos)"]
    W["<b>Data Warehouse</b><br>(Redshift / Synapse)"]
    S["<b>Capa Semántica</b><br>(dbt / Modelado estructurado)"]
    P["<b>Capa de Presentación de BI</b><br>(Power BI / Tableau / Aplicaciones Python)"]
    R --> W --> S --> P
    R -.-> P
    classDef bi fill:#f9a825,stroke:#333,color:#000
    class P bi
```

## Diapositiva 6

**Power BI como el motor analítico empresarial**

La verdadera potencia de Power BI no radica en sus gráficos, sino en su motor **DAX** (Data Analysis Expressions) y su capacidad para modelar relaciones complejas.

```mermaid
flowchart LR
    SQL[("Base de Datos SQL")] --> M
    XLS["Archivos Planos"] --> M
    API["APIs en la Nube"] --> M
    subgraph MS["Modelo Semántico (Power BI)"]
        M(("Motor DAX"))
    end
    M --> D["Dashboard Ejecutivo<br>Interactivo"]
```

## Diapositiva 7

<img src="../figures/s4_pde_dsmlia/slide_07.jpg" width="720" alt="Diapositiva 7">

**Tableau para la exploración visual profunda**

El estándar de oro para el análisis visual **fluido**. Tableau permite iterar visualmente a la velocidad del pensamiento antes de fijar una vista ejecutiva.

| Modo Exploratorio (Encontrando el insight) | Modo Explicativo (Presentando a gerencia) |
|---|---|
| Interfaz de Tableau con un gráfico de dispersión denso y múltiples filtros y marcas. | Un KPI destacado (**1,250 M ↑**) y una línea de tendencia con un solo punto resaltado (**$125M Q4**). *Ruido eliminado. Foco absoluto.* |

## Diapositiva 8

<img src="../figures/s4_pde_dsmlia/slide_08.jpg" width="720" alt="Diapositiva 8">

**Aplicaciones web interactivas nativas en Python**

**Plotly** y **Streamlit** empoderan al Data Scientist para transformar modelos analíticos complejos en dashboards web interactivos directamente desde su entorno de programación.

```python
import streamlit as st
import plotly.express as px

st.title('Análisis Predictivo')
fig = px.scatter(data, x='Mes', y='Ventas')
st.plotly_chart(fig)
```

**Compilación Automática (Sin Front-End)** → aplicación web *Análisis Predictivo* con un mapa de calor mundial y un control deslizante *Filtro de Tiempo (Meses)*.

## Diapositiva 9

**Matriz de decisión tecnológica para el ecosistema analítico**

No existe una **herramienta perfecta**; la elección depende de la madurez de los datos, la audiencia y la infraestructura del negocio.

| Criterio | Power BI | Tableau | Python (Plotly/Streamlit) |
|---|---|---|---|
| Curva de Aprendizaje | Moderada (DAX) | Moderada a Alta | Alta (Requiere Python) |
| Integración Empresarial | Líder (Ecosistema Microsoft) | Fuerte | Personalizada (Despliegue propio) |
| Flexibilidad Visual | Estructurada | Muy Alta (Gramática visual) | Ilimitada (Código a medida) |
| Audiencia Principal | Analistas de Negocio y Gerencia | Analistas de Datos | Data Scientists y ML Engineers |

## Diapositiva 10

**La traducción de números a una narrativa estratégica**

Los tomadores de decisión no recuerdan las tablas de datos; recuerdan la tensión, el descubrimiento y la resolución.

```mermaid
flowchart LR
    A["<b>1. Contexto</b><br>El status quo<br>(Ventas estables)"] --> B["<b>2. Tensión</b><br>El problema<br>(Caída repentina)"]
    B --> C["<b>3. Clímax</b><br>El Hallazgo<br>(Causa raíz: quiebre de stock)"]
    C -.-> D["<b>4. Resolución</b><br>Call to Action<br>(Reabastecimiento predictivo)"]
    classDef hallazgo fill:#f9a825,stroke:#333,color:#000
    class C hallazgo
```

*(En la diapositiva, el arco se dibuja sobre una curva de ventas en el tiempo: estable, cae bruscamente hasta el hallazgo y luego sube de forma proyectada, en línea discontinua.)*

## Diapositiva 11

**El embudo del storytelling para tomadores de decisión**

Pasa del "Mira todo lo que hice" al "Esto es lo que necesitas saber y hacer". El enfoque debe centrarse estrictamente en KPIs, OKRs y métricas accionables.

```mermaid
flowchart TB
    A["<b>Análisis Exploratorio</b><br>El 99% de tu trabajo técnico"] --> B["<b>Síntesis</b><br>Hipótesis descartadas y validadas"]
    B --> C["<b>Narrativa Explicativa</b><br>1 Dashboard + 3 Recomendaciones Accionables"]
    classDef final fill:#f9a825,stroke:#333,color:#000
    class C final
```

- **Recomendación 1:** Incrementar stock predictivo
- **Recomendación 2:** Ajustar margen en Q3
- **Recomendación 3:** Focalizar en cliente premium

## Diapositiva 12

**Caso Práctico Retail Peruano: El problema de negocio**

Traducir un desafío logístico complejo en requerimientos analíticos claros para la gerencia (C-Suite).

**Project Brief**

| | |
|---|---|
| **Industria** | Cadena de Supermercados (Perú). |
| **Audiencia Objetivo** | Directorio (C-Suite) y Gerencia Logística. |
| **El Problema (La Tensión)** | Disrupciones en la cadena de suministro están causando quiebres de stock críticos y una fuerte disparidad de ventas entre Lima y Provincias. |

**Requerimientos Analíticos (KPIs):**

- Tasa de quiebre de stock (Out-of-Stock Rate)
- Rendimiento de ventas regional
- Tiempos de entrega logísticos

## Diapositiva 13

**Caso Práctico Retail Peruano: Arquitectura y modelado**

El dashboard es el resultado final; la calidad de los datos se garantiza en las capas de transformación previas.

```mermaid
flowchart LR
    F["<b>Sistemas Fuente</b><br>POS (Puntos de Venta)<br>y ERP Logístico"]
    B[("<b>Capa Bronze</b> (Crudo)<br>Datos brutos ingresando<br>al Data Lake")]
    S[("<b>Capa Silver</b> (Limpiado)<br>Limpieza de nulos y<br>estandarización de sucursales")]
    G[("<b>Capa Gold</b> (Semántica)<br>Datos agregados listos para<br>consumo (Ventas, Alertas)")]
    D["<b>Dashboard Ejecutivo</b>"]
    F --> B --> S --> G --> D
    classDef bronze fill:#b87333,stroke:#333,color:#fff
    classDef silver fill:#c0c0c0,stroke:#333,color:#000
    classDef gold fill:#d4af37,stroke:#333,color:#000
    class B bronze
    class S silver
    class G gold
```

## Diapositiva 14

<img src="../figures/s4_pde_dsmlia/slide_14.jpg" width="720" alt="Diapositiva 14">

**Caso Práctico Retail Peruano: El dashboard ejecutivo**

La síntesis visual final. Todo elemento tiene un propósito específico para guiar la atención del C-Suite.

Maqueta *Executivo Dashboard*:

| KPI | Valor |
|---|---|
| VENTAS TOTALES | S/ 45.2M |
| TASA DE QUIEBRE | 3.5% |
| RENDIMIENTO PROMEDIO | +12% |

- Mapa del Perú con puntos por sucursal y una alerta roja en la zona centro.
- Gráfico de barras *Ventas por Región*: Lima, Norte, Sur, Centro (en rojo, con alerta) y Oriente.

Anotaciones de la diapositiva:

- KPIs de alto nivel en la parte superior para contexto inmediato.
- Distribución visual para comparar rápidamente Lima vs. Provincias sin saturar con tablas de texto.
- Uso estricto del color rojo (Atributo preatentivo) única y exclusivamente para alertar quiebres críticos de stock en la cadena.

## Diapositiva 15

**De la visualización actual a la predicción futura**

La visualización de datos demuestra el valor de lo que pasó y por qué. El siguiente paso evolutivo es predecir lo que pasará.

```mermaid
flowchart LR
    S4["<b>Sesión 04:</b><br>Visualización y Storytelling<br>(Análisis Descriptivo y Diagnóstico)<br><i>Usted está aquí</i>"] -.-> S5["<b>Sesión 05:</b><br>Machine Learning<br>(Modelos Predictivos y Algoritmos)"]
    classDef aqui fill:#f9a825,stroke:#333,color:#000
    class S4 aqui
```
