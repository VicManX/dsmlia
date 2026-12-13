# Tarea 02 - Análisis Exploratorio de Datos: Titanic

## Información

- **Sesión relacionada:** Semana 02 - Python para análisis de datos y Análisis
  Exploratorio de Datos (EDA).
- **Entregables:** [`main.ipynb`](main.ipynb) (notebook ejecutado) y
  `reporte_titanic.html` (informe automático de YData Profiling).

## Objetivo

Aplicar los pasos del Análisis Exploratorio de Datos (EDA) vistos en la
[sesión 02](../../sessions/week_02/) al dataset del Titanic para responder:
**¿qué tipo de personas tenían más probabilidades de sobrevivir?**

## Enunciado

Realizar un análisis exploratorio en un notebook según lo visto en clase:

1. Análisis descriptivo.
2. Ajuste de tipos de variables.
3. Detección y tratamiento de datos ausentes.
4. Identificación de datos atípicos.
5. Correlación de variables.

Además, generar el EDA automático con YData Profiling. El notebook incluye
también el análisis univariado, bivariado y multivariado de la supervivencia y
una pequeña ingeniería de variables.

## Datos

- **Archivo:** `titanic3.csv` (1309 pasajeros, 14 variables), del material de
  la sesión 02.
- **Ubicación:** [`data/sample/titanic3.csv`](../../data/sample/titanic3.csv).
  Pesa 107 KB, así que se versiona como muestra pequeña.
- **Salida:** el notebook guarda el dataset limpio en
  `data/processed/titanic_eda.csv`, que Git ignora.

## Ejecución

El desarrollo está en [`main.ipynb`](main.ipynb). Se ejecuta de principio a fin
desde esta carpeta, en el ambiente `dsmlia` (Python 3.12) con pandas, NumPy,
Matplotlib, Seaborn y `ydata-profiling`. Las gráficas se exportan a
[`figures/`](figures/) y el informe automático a `reporte_titanic.html`.

```bash
conda activate dsmlia
pip install ydata-profiling "setuptools<81"
python -m ipykernel install --user --name dsmlia
jupyter nbconvert --to notebook --execute --inplace main.ipynb
```

## Resultados y conclusiones

| Factor | Hallazgo |
|---|---|
| Sexo | Sobrevivió el 72.7 % de las mujeres y el 19.1 % de los hombres. |
| Clase | 61.9 % en 1.ª clase, 43.0 % en 2.ª y 25.5 % en 3.ª. |
| Sexo × clase | Mujeres de 1.ª: 96.5 %. Mujeres de 3.ª: 49.1 %. Hombres de 2.ª y 3.ª: alrededor de 15 %. |
| Edad | Niños de 0 a 12 años: 55.9 %. *Master*: 50.8 %, frente a *Mr*: 16.2 %. |
| Familia | Familias de 2 a 4 personas: 54 % a 70 %. Viajar solo: 30.3 %. |
| Embarque | Cherbourg: 55.6 %, explicado por su mayor proporción de pasajeros de 1.ª clase (52.2 % frente a 19.5 % en Southampton). |

Decisiones sobre la calidad de los datos:

- Se eliminaron `boat` y `body` por **fuga de información**: solo se conocen
  después del desenlace.
- La edad se imputó con la mediana por título y se dejó un indicador de
  imputación.
- Los atípicos de la tarifa son reales: al filtrarlos con el IQR la media cae
  de 33.3 a 18.0 y se pierde casi toda la primera clase, así que se conservan
  y se suavizan con `log(1 + fare)`. En las categóricas, la cubierta `T` (un
  solo pasajero) se pasó a `Desconocida`.

![Supervivencia por sexo y clase](figures/09_sexo_clase.png)
