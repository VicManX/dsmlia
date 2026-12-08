# Semana 06 — Machine Learning No Supervisado

> *Descubriendo lo invisible.* En la semana 05 el algoritmo aprendía de
> respuestas correctas (etiquetas). Esta semana no hay etiquetas: el objetivo
> es descubrir **estructura** en los datos (segmentos, ejes de variación y
> anomalías) y traducirla a decisiones de negocio.

## Objetivos de aprendizaje

Al terminar la semana, el estudiante será capaz de:

1. Distinguir el aprendizaje supervisado del no supervisado e identificar
   cuándo un problema de negocio requiere segmentar, comprimir o detectar
   anomalías.
2. Explicar por qué el **escalado** es obligatorio en métodos basados en
   distancia y aplicar transformaciones a variables asimétricas.
3. Aplicar **K-Means**, **clustering jerárquico** y **DBSCAN**, y elegir entre
   ellos según la geometría de los grupos y la presencia de ruido.
4. Elegir el número de clusters con el **método del codo** y métricas internas
   (silueta, Calinski-Harabasz, Davies-Bouldin).
5. Reducir dimensionalidad con **PCA** (interpretando cargas y varianza
   explicada) y visualizar con **t-SNE**, sabiendo cuándo usar cada uno.
6. Construir un pipeline `StandardScaler → PCA → KMeans` y convertir los
   clusters en **arquetipos RFM** con acciones comerciales.

## Ruta de la semana

```mermaid
flowchart LR
    T["0. Teoría<br>material/s6_pde_dsmlia.md"] --> L["1. Laboratorio guiado<br>main.ipynb"]
    L --> R["2. Comparar con el<br>notebook del docente"]
    R --> E["3. Ejercicios<br>propuestos"]
    classDef paso fill:#94F8FD,stroke:#1B1B2D,color:#13121D
    class L paso
```

| Orden | Actividad | Material | Resultado esperado |
|---:|---|---|---|
| 0 | Estudiar la teoría de la sesión | [material/s6_pde_dsmlia.md](material/s6_pde_dsmlia.md) | Vocabulario: cohesión, separación, PCA, t-SNE, K-Means, jerárquico, DBSCAN |
| 1 | Ejecutar el laboratorio guiado | [main.ipynb](main.ipynb) | Segmentos RFM validados con 4 métricas, PCA interpretado, DBSCAN calibrado |
| 2 | Revisar el notebook original | [material/s6_ml_nosupervisado.ipynb](material/s6_ml_nosupervisado.ipynb) | Identificar qué agrega el laboratorio (verdad oculta, silueta por cliente, k-distancia, perfiles de negocio) |
| 3 | Resolver los ejercicios | Final de [main.ipynb](main.ipynb) | RobustScaler, puntajes RFM por quintiles y un cuarto segmento |

**¿Por qué datos con una "verdad oculta"?** En clustering real no hay
respuesta correcta contra la cual comparar. El laboratorio simula tres
segmentos conocidos para poder medir (con el índice de Rand ajustado, ARI) qué
tanto recupera cada técnica; luego se usan solo las métricas internas, como en
un caso real.

Esta semana **no tiene tarea**; la siguiente entrega es la [tarea 07](../../assignments/assignment_07/).

## Temas

1. El dilema de la etiqueta: supervisado vs. no supervisado.
2. Aplicaciones en el mercado peruano: retail (recomendación), banca (anomalías
   y lavado de activos) y telecomunicaciones (micro-nichos y churn).
3. Ecosistema no supervisado: reducción de dimensionalidad y clustering.
4. PCA y t-SNE.
5. Cohesión intra-cluster y separación inter-cluster.
6. Matriz diagnóstica: K-Means, jerárquico y DBSCAN.
7. Elección de K: codo y silueta.
8. Pipeline de producción en scikit-learn.
9. Caso RFM y los cuatro arquetipos de clientes.

## Apuntes

- **Sin etiquetas, sin "accuracy".** No hay respuesta correcta; un clustering
  se juzga por su **estructura** (cohesión y separación) y por su **utilidad**
  (¿habilita una acción distinta por segmento?).
- **Escalar es obligatorio.** Los algoritmos miden distancias; una variable en
  miles de soles anula a otra entre 0 y 1. Primero transformar asimetrías
  (`log1p` para montos) y luego `StandardScaler`.
- **K-Means.** Minimiza la inercia (suma de distancias al centroide). Supone
  grupos esféricos de tamaño parecido, es sensible a outliers y exige fijar K.
  Usar `n_init` > 1 para evitar mínimos locales.
- **Elegir K.** Codo de la inercia + silueta
  $s = \frac{b-a}{\max(a,b)}$ (a = distancia media dentro del propio grupo,
  b = al grupo vecino más cercano). Calinski-Harabasz (más alto es mejor) y
  Davies-Bouldin (más bajo es mejor) sirven de segunda opinión. Si las métricas
  discrepan, decide el negocio.
- **Jerárquico aglomerativo.** Une de abajo hacia arriba; el dendrograma
  muestra todas las granularidades y la altura del corte define K. El enlace de
  Ward minimiza la varianza intra-grupo. Costo $O(n^2)$: usar muestras.
- **DBSCAN.** Agrupa zonas densas (`eps`, `min_samples`), encuentra formas
  arbitrarias y marca como ruido (−1) lo que no pertenece a ninguna. Es muy
  sensible a `eps`: elegirlo con la curva k-distancia.
- **PCA vs. t-SNE.** PCA es lineal, preserva la estructura global, es
  interpretable (cargas) y puede transformar datos nuevos: va en el pipeline.
  t-SNE es no lineal, preserva vecindarios locales y sirve solo para mirar: las
  distancias entre grupos y sus tamaños en el mapa no significan nada.
- **RFM.** Recencia (días desde la última compra; menos es mejor), Frecuencia
  y Monto. Los arquetipos (campeones, en riesgo, nuevos prometedores, bajo
  valor) se definen por la combinación de las tres y cada uno lleva una acción.
- **Lecciones del laboratorio.** Con los datos del docente, `eps = 0.8` fusiona
  todo en un solo cluster (el valor que funciona es 0.4–0.5), y el "ruido" que
  detecta DBSCAN resulta ser un artefacto de la simulación (montos recortados
  en S/ 50). Validar parámetros y mirar quién cae como anomalía es parte del
  método.

## Archivos de trabajo

| Archivo | Ubicación | Origen |
|---|---|---|
| Teoría transcrita | [material/s6_pde_dsmlia.md](material/s6_pde_dsmlia.md) | `S6_PDE_DSMLIA.pdf` (diapositivas en imagen, transcritas) |
| Notebook del docente | [material/s6_ml_nosupervisado.ipynb](material/s6_ml_nosupervisado.ipynb) | `S6_ml_nosupervisado.ipynb`, sin cambios |
| Laboratorio guiado | [main.ipynb](main.ipynb) | Reescritura comentada y ampliada del notebook del docente |
| Figuras del laboratorio | [figures/laboratorio/](figures/laboratorio/) | Generadas por `main.ipynb` |

## Desarrollo

`main.ipynb` se ejecuta de principio a fin desde esta carpeta (menos de un
minuto). Requiere pandas, NumPy, SciPy, matplotlib, seaborn y scikit-learn.

| Sección | Contenido |
|---|---|
| 1 | Datos RFM sintéticos con 3 segmentos latentes |
| 2 | Distribuciones, asimetría y `log1p` |
| 3 | Experimento: K-Means con y sin escalado |
| 4 | Elección de K con inercia, silueta, Calinski-Harabasz y Davies-Bouldin |
| 5 | K-Means K = 3, gráfico de silueta y perfil de segmentos |
| 6 | PCA (biplot, cargas) y pipeline `StandardScaler → PCA(0.95) → KMeans` |
| 7 | t-SNE |
| 8 | Dendrograma y clustering aglomerativo |
| 9 | DBSCAN: curva k-distancia, sensibilidad a `eps` y caso de las lunas |
| 10 | Segmentos de negocio y acciones |
| 11 | Conclusiones y ejercicios |

| Resultado | Valor |
|---|---|
| K elegido (4 métricas coinciden) | 3 (silueta 0.62) |
| Clientes mal asignados por K-Means | 14 de 10,000 (ARI 0.995) |
| Varianza explicada por PC1 + PC2 | 93 % |
| Concentración de facturación | 15 % de clientes (VIP) genera el 61 % |

<img src="figures/laboratorio/04_pca_biplot.png" width="760" alt="Biplot PCA con los tres segmentos">

## Dudas o pendientes

- [ ] Resolver los ejercicios propuestos al final de `main.ipynb`.

## Recursos

- [scikit-learn: Clustering](https://scikit-learn.org/stable/modules/clustering.html)
- [scikit-learn: PCA](https://scikit-learn.org/stable/modules/decomposition.html#pca)
- [scikit-learn: t-SNE](https://scikit-learn.org/stable/modules/manifold.html#t-sne)

## Tareas relacionadas

- Ninguna esta semana.
