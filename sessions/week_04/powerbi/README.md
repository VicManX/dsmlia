# Paso 1 — Dashboard de gastos de RRHH en Power BI

> **Objetivo del paso:** construir, de principio a fin, un dashboard ejecutivo en
> Power BI Desktop que muestre cómo se ha ejecutado el presupuesto del área de
> Recursos Humanos entre enero y agosto de 2019. El resultado esperado es
> [`panel_analisis_gastos_rrhh.pbix`](panel_analisis_gastos_rrhh.pbix), cuyas
> dos páginas están transcritas en [panel_terminado.md](panel_terminado.md).

## Archivos de trabajo

| Archivo | Uso |
|---|---|
| [`data/sample/rrhh_gastos_2019.xlsx`](../../../data/sample/rrhh_gastos_2019.xlsx) | Fuente de datos (hojas `Gastos`, `Presupuesto` y `Tabla Calendario`). |
| [`fondo.svg`](fondo.svg) | Fondo del lienzo (1280 × 720) con los paneles ya dibujados en la paleta del proyecto. |
| [`panel_analisis_gastos_rrhh.pbix`](panel_analisis_gastos_rrhh.pbix) | Solución de referencia del docente. |
| [panel_terminado.md](panel_terminado.md) | Requisitos (página *Portada*) y valores del panel terminado (página *Panel*). |

> Requisito: **Power BI Desktop** (solo Windows). Al abrir el `.pbix` de
> referencia, si Power BI no encuentra el Excel, actualiza la ruta en
> *Transformar datos → Configuración de origen de datos*.

## Ruta de trabajo

```mermaid
flowchart LR
    A["1. Entender<br>el requerimiento"] --> B["2. Cargar y<br>transformar datos"]
    B --> C["3. Modelar<br>(esquema estrella)"]
    C --> D["4. Crear medidas<br>DAX"]
    D --> E["5. Diseñar el<br>lienzo"]
    E --> F["6. Construir<br>visuales"]
    F --> G["7. Validar y<br>leer el insight"]
```

## 1. Entender el requerimiento

Antes de abrir la herramienta se fija **qué decisión** debe habilitar el panel
(diapositiva 2: *Insight Supply Chain*). Aquí la pregunta de negocio es:

> ¿Cómo va la ejecución del presupuesto de RRHH y en qué categorías y periodos
> se concentra el gasto?

La página *Portada* del panel fija el alcance: cuatro indicadores (total gastado
en velocímetro, % de gasto, saldo y total presupuesto) y cinco visualizaciones
(barras por categoría, líneas por mes, matriz por categoría, anillos por
semestre y columnas por trimestre). También define la identidad visual:
tipografía **Segoe UI** y paleta *Azul cielo* `#94F8FD`, *Añil* `#1B1B2D` y
*Añil oscuro* `#13121D`.

## 2. Cargar y transformar los datos

*Inicio → Obtener datos → Libro de Excel* y seleccionar las tres hojas. En el
**Editor de Power Query** se revisa:

| Hoja | Filas | Columnas | Granularidad |
|---|---:|---|---|
| `Gastos` | 80 | `Fecha`, `Cuenta`, `Gastos` | Un gasto por cuenta y mes (10 cuentas × 8 meses). |
| `Presupuesto` | 10 | `cuenta`, `Categoría`, `Presupuesto Anual` | Una fila por cuenta contable. |
| `Tabla Calendario` | 1826 | `Fecha`, `Año`, `Mes Num`, `Mes`, `Trimestre`, `Semestre`, … | Un día por fila (2018–2022). |

Buenas prácticas en este punto:

- Verificar los **tipos de dato**: `Fecha` como fecha, `Gastos` y
  `Presupuesto Anual` como número entero y `Cuenta`/`cuenta` como número.
- Renombrar las consultas con nombres de negocio (en la solución de
  referencia quedaron como `Gastos1`, `Presupuesto2` y `Calendario`).
- En `Calendario`, ordenar la columna `Mes` por `Mes Num` (*Herramientas de
  columnas → Ordenar por columna*); si no, los meses salen en orden alfabético.

## 3. Modelar: esquema estrella

La potencia de Power BI está en el **modelo semántico** (diapositivas 5 y 6),
no en los gráficos. Se construye un esquema estrella con una tabla de hechos y
dos dimensiones:

```mermaid
erDiagram
    PRESUPUESTO ||--o{ GASTOS : "cuenta = Cuenta"
    CALENDARIO ||--o{ GASTOS : "Fecha = Fecha"
    GASTOS {
        date Fecha FK
        int Cuenta FK
        int Gastos
    }
    PRESUPUESTO {
        int cuenta PK
        string Categoria
        int Presupuesto_Anual
    }
    CALENDARIO {
        date Fecha PK
        int Anio
        int Mes_Num
        string Mes
        string Trimestre
        string Semestre
    }
```

- **Hechos:** `Gastos` registra los eventos medibles (cuánto se gastó, cuándo
  y en qué cuenta).
- **Dimensiones:** `Presupuesto` describe la cuenta (categoría y meta anual) y
  `Calendario` describe la fecha (mes, trimestre, semestre).
- Relaciones **uno a varios** con dirección de filtro **única** desde la
  dimensión hacia los hechos. Así, al filtrar por `Categoría` o por `Mes`, el
  filtro se propaga a `Gastos`.
- Marcar `Calendario` como **tabla de fechas** (*Herramientas de tabla →
  Marcar como tabla de fechas*) para habilitar la inteligencia de tiempo.

## 4. Crear las medidas DAX

En el panel solo se usan **medidas**, nunca columnas sueltas arrastradas al
visual. Una medida se evalúa en el **contexto de filtro** de cada visual: la
misma `[Total Gastado]` devuelve el total en la tarjeta, el total de cada
categoría en las barras y el de cada mes en la línea.

En el `.pbix` de referencia, las medidas `Total Gastado`, `Saldo` y
`% de Gastos` están en la tabla `Gastos1`, y `Total Presupuesto` en
`Presupuesto2`. Una definición equivalente es:

```dax
Total Gastado = SUM ( Gastos1[Gastos] )

Total Presupuesto = SUM ( Presupuesto2[Presupuesto Anual] )

Saldo = [Total Presupuesto] - [Total Gastado]

% de Gastos = DIVIDE ( [Total Gastado], [Total Presupuesto] )
```

- `DIVIDE` evita el error de división entre cero que daría el operador `/`.
- Formato: `Total Gastado`, `Total Presupuesto` y `Saldo` como número entero
  con separador de miles; `% de Gastos` como porcentaje con un decimal.
- Las medidas se construyen unas sobre otras (`Saldo` reutiliza las dos
  primeras). Es la misma idea que una función en programación: una sola
  definición, muchos usos.

> **Nota sobre el contexto de filtro.** `Total Presupuesto` vive en la
> dimensión `Presupuesto`. Si se filtra por mes desde `Calendario`, ese filtro
> **no** llega a `Presupuesto`, porque la relación va de la dimensión a los
> hechos. El presupuesto mostrado siempre es el **anual**. Esto es importante
> para leer correctamente el % de gasto (ver punto 7).

## 5. Diseñar el lienzo

Siguiendo la diapositiva 3 (*maximizar la señal, minimizar el ruido*):

1. *Vista → Temas*: tamaño de página 16:9 (1280 × 720).
2. *Formato de la página → Fondo del lienzo*: imagen `fondo.svg`, ajuste
   *Rellenar*, transparencia 0 %. El SVG ya trae los paneles con esquinas
   redondeadas, de modo que los visuales se colocan encima con **fondo
   transparente** y sin borde.
3. Tipografía Segoe UI en títulos y etiquetas; texto en blanco o azul cielo
   sobre los fondos añil.
4. Una página *Portada* con los requisitos y la paleta, y una página *Panel*
   con el dashboard.

## 6. Construir los visuales

| Visual | Tipo en Power BI | Campos | Propósito (diapositiva 4) |
|---|---|---|---|
| Total Gastado | Medidor (*gauge*) | Valor: `Total Gastado`; Valor máximo: `Total Presupuesto` | Progreso frente a la meta |
| % de Gastos | Tarjeta | `% de Gastos` | KPI de contexto inmediato |
| Saldo | Tarjeta | `Saldo` | KPI de contexto inmediato |
| Total Presupuesto | Tarjeta | `Total Presupuesto` | KPI de contexto inmediato |
| Total Gastado por Categoría | Barras agrupadas | Eje Y: `Categoría`; Eje X: `Total Gastado` | Comparación |
| Total Gastado por Mes | Líneas | Eje X: `Mes`; Eje Y: `Total Gastado` | Tendencia en el tiempo |
| Matriz | Matriz | Filas: `Categoría`; Valores: las 4 medidas | Detalle tabular |
| Total Gastado por Semestre | Anillos | Leyenda: `Semestre`; Valores: `Total Gastado` | Composición (solo 2 partes) |
| Total Gastado por Trimestre | Columnas agrupadas | Eje X: `Trimestre`; Eje Y: `Total Gastado` | Comparación entre periodos |

Detalles de formato:

- **Matriz:** *Formato condicional → Color de fondo → Escala de colores* sobre
  `% de Gastos` (blanco → rojo). El rojo se usa **solo** para señalar
  sobreejecución, como el atributo preatentivo de la diapositiva 14.
- **Iconos** (fuente: flaticon.es) junto a las tarjetas para reconocerlas de
  un vistazo.
- Activar las **etiquetas de datos** y quitar las líneas de cuadrícula y los
  títulos de ejes redundantes (alto *data-ink ratio*).
- Todos los visuales se filtran entre sí con un clic (*interacciones*), sin
  configuración adicional, gracias al modelo.

## 7. Validar y leer el insight

Resultado del periodo enero–agosto de 2019:

| Indicador | Valor |
|---|---:|
| Total Gastado | 475,650 |
| Total Presupuesto | 621,000 |
| Saldo | 145,350 |
| % de Gastos | 76.6 % |

La validación cruzada con el cálculo de [Plotly](../plotly/) da las mismas
cifras.

**Lectura crítica (nivel universitario).** El 76.6 % compara **8 meses de
gasto** con el **presupuesto de 12 meses**. Si el gasto fuera lineal, a agosto
se esperaría haber ejecutado 8/12 = 66.7 % del presupuesto. El presupuesto
proporcional a 8 meses es 621,000 × 8/12 = **414,000**, de modo que la
ejecución real es **114.9 %**: el área **va sobreejecutada** aunque el panel
muestre un saldo positivo. Categorías como *Gastos de representación* (94.5 %
del presupuesto anual en 8 meses) ya están prácticamente agotadas. Una mejora
del modelo sería una medida de presupuesto prorrateado, por ejemplo:

```dax
Presupuesto Prorrateado =
VAR MesesConGasto =
    CALCULATE ( DISTINCTCOUNT ( Calendario[Mes Num] ), Gastos1 )
RETURN
    DIVIDE ( [Total Presupuesto], 12 ) * MesesConGasto

% Ejecución Prorrateada = DIVIDE ( [Total Gastado], [Presupuesto Prorrateado] )
```

Usar la tabla `Gastos1` como filtro dentro de `CALCULATE` restringe el conteo a
los meses que tienen movimientos. Sin ese filtro se contarían los 12 meses del
calendario. Este enfoque es el que adopta el notebook de Plotly del paso 2.

## Checklist del paso 1

- [ ] Las tres tablas se cargan con los tipos de dato correctos.
- [ ] El modelo es un esquema estrella con relaciones 1:* de filtro único.
- [ ] Las cuatro medidas existen y tienen formato.
- [ ] El panel cumple los requisitos de la página *Portada*.
- [ ] Los valores coinciden con [panel_terminado.md](panel_terminado.md).
- [ ] Se interpreta el % de gasto considerando el periodo (8 de 12 meses).
