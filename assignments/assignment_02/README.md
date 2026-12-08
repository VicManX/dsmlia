# Tarea 02 — Análisis Exploratorio de Datos: Titanic

## Información

- **Fecha de asignación:** Semana 02
- **Fecha de entrega:** Por completar
- **Estado:** En curso

## Objetivo

Aplicar los pasos del Análisis Exploratorio de Datos (EDA) vistos en la
[sesión 02](../../sessions/week_02/) al dataset del Titanic para responder:
**¿qué tipo de personas tenían más probabilidades de sobrevivir?**

## Enunciado y requisitos

Realizar un análisis exploratorio en un notebook según lo visto en clase:

1. Análisis descriptivo.
2. Ajuste de tipos de variables.
3. Detección y tratamiento de datos ausentes.
4. Identificación de datos atípicos.
5. Correlación de variables.

También se incluyen el análisis univariado, bivariado y multivariado de la
supervivencia, algo de ingeniería de variables y, de forma opcional, el EDA
automático con YData Profiling.

## Datos

- **Archivo:** `titanic3.csv` (1309 pasajeros, 14 variables), del material de
  la sesión 02.
- **Ubicación:** [`data/sample/titanic3.csv`](../../data/sample/titanic3.csv).
  Pesa 107 KB, así que se versiona como muestra pequeña.
- **Salida:** el notebook guarda el dataset limpio en
  `data/processed/titanic_eda.csv`, que Git ignora.

## Ejecución

El desarrollo está en [`main.ipynb`](main.ipynb). Se ejecuta de principio a fin
desde esta carpeta con pandas, NumPy, Matplotlib y Seaborn. Las gráficas se
exportan a [`figures/`](figures/). El informe de YData Profiling es opcional y
requiere `pip install ydata-profiling`.

## Resultados y conclusiones

| Factor | Hallazgo |
|---|---|
| Sexo | Sobrevivió el 72.7 % de las mujeres y el 19.1 % de los hombres. |
| Clase | 61.9 % en 1.ª clase, 43.0 % en 2.ª y 25.5 % en 3.ª. |
| Sexo × clase | Mujeres de 1.ª: 96.5 %. Mujeres de 3.ª: 49.1 %. Hombres de 2.ª y 3.ª: ≈ 15 %. |
| Edad | Niños de 0 a 12 años: 55.9 %. *Master*: 50.8 %, frente a *Mr*: 16.2 %. |
| Familia | Familias de 2 a 4 personas: 54–70 %. Viajar solo: 30.3 %. |
| Embarque | Cherbourg: 55.6 %, por su mayor proporción de pasajeros de 1.ª clase. |

Decisiones sobre la calidad de los datos:

- Se eliminaron `boat` y `body` por **fuga de información**: solo se conocen
  después del desenlace.
- La edad se imputó con la mediana por título y se dejó un indicador de
  imputación.
- Los atípicos de la tarifa son reales y se suavizaron con `log(1 + fare)`.

![Supervivencia por sexo y clase](figures/09_sexo_clase.png)

## Lista de entrega

- [x] El análisis se puede ejecutar de principio a fin.
- [x] Las rutas usadas son relativas al repositorio.
- [x] No hay credenciales ni datos sensibles.
- [x] Las figuras y conclusiones están actualizadas.
- [ ] Se revisaron los requisitos de la entrega.
