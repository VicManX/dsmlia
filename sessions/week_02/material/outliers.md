# QUE SON LOS OUTLIERS

> Transcripción literal de `QUE SON LOS OUTLIERS.pdf`.

# ¿Qué son los Outliers? 

<mark>Es interesante ver las traducciones de “outlier” -según su contextoen inglés:</mark> 

- <mark>Atípico</mark> 

- <mark>Destacado</mark> 

- <mark>Excepcional</mark> 

- <mark>Anormal</mark> 

- <mark>Valor Extremo, Valor anómalo, valor aberrante!!</mark> 

Eso nos da una idea, ¿no? 

<mark>Es decir, que los outliers en nuestro dataset serán los valores que se “escapan al rango en donde se concentran la mayoría de muestras”. Según Wikipedia son</mark> _<mark>las muestras que están distantes de otras observaciones</mark>_ <mark>.</mark> 

# Detección de Outliers 

<mark>¿Y por qué nos interesa detectar esos Outliers? Por que pueden afectar considerablemente a los resultados que pueda obtener un modelo de Machine Learning … Para mal… ó para bien! Por eso hay que detectarlos, y tenerlos en cuenta. Por ejemplo en Regresión Lineal ó algoritmos de Ensamble puede tener un impacto negativo en sus predicciones.</mark> 

# Outliers Buenos vs Outliers Malos 

<mark>Los Outliers pueden significar varias cosas:</mark> 

   <mark>1.</mark> **<mark>ERROR</mark>** <mark>: Si tenemos un grupo de “edades de personas” y tenemos una persona con 160 años, seguramente sea un error de carga de datos. En este caso, la detección de outliers nos ayuda a detectar errores.</mark> 

   <mark>2.</mark> **<mark>LIMITES</mark>** <mark>: En otros casos, podemos tener valores que se escapan del “grupo medio”, pero queremos mantener el dato modificado, para que no perjudique al aprendizaje del modelo de ML.</mark> 

   <mark>3.</mark> **<mark>Punto de Interés</mark>** <mark>: puede que sean los casos “anómalos” los que queremos detectar y que sean nuestro objetivo (y no nuestro enemigo!)</mark> 

- <mark>Instala tu ambiente de desarrollo python con Anaconda, aquí explicamos</mark> cómo 

<mark>Muchas veces es sencillo identificar los outliers en gráficas. Veamos</mark> ejemplos de Outliers en 1, 2 y 3 dimensiones. 

# Outliers en 1 dimensión 

<mark>Si analizáramos una sola variable, por ejemplo “edad”, veremos donde se concentran la mayoría de muestras y los posibles valores</mark> “extremos”. 

Pasemos a un ejemplo en Python! 

```python
import matplotlib.pyplot as plt
import numpy as np

edades = np.array([22,22,23,23,23,23,26,27,27,28,30,30,30,30,31,32,33,34,80])
edad_unique, counts = np.unique(edades, return_counts=True)

sizes = counts*100
colors = ['blue']*len(edad_unique)
colors[-1] = 'red'

plt.axhline(1, color='k', linestyle='--')
plt.scatter(edad_unique, np.ones(len(edad_unique)), s=sizes, color=colors)
plt.yticks([])
plt.show()
```

<img src="../figures/outliers/que_son_los_outliers_p0003-00.png" width="600" alt="que_son_los_outliers_p0003-00">

En azul los valores donde se concentra la mayoría de nuestras filas. En rojo un outlier, ó “valor extremo”. <mark>En el código, importamos librerías, creamos un array de edades</mark> con Numpy y luego contabilizamos las ocurrencias. 

<mark>Al graficar vemos donde se concentran la mayoría de edades, entre</mark> 20 y 35 años. Y una muestra aislada con valor 80. 

# Outliers en 2 Dimensiones 

<mark>Ahora supongamos que tenemos 2 variables: edad e ingresos. Hagamos una gráfica en 2D. Además, usaremos una fórmula para trazar un círculo que delimitará los valores outliers: Los valores que superen el valor de la “media más 2 desvíos estándar” (el área del</mark> círculo) quedarán en rojo. 

```python
from math import pi

salario_anual_miles = np.array([16,20,15,21,19,17,33,22,31,32,56,30,22,31,30,16,2,22,23])
media = (salario_anual_miles).mean()
std_x = (salario_anual_miles).std()*2
media_y = (edades).mean()
std_y = (edades).std()*2

colors = ['blue']*len(salario_anual_miles)
for index, x in enumerate(salario_anual_miles):
   if abs(x-media) > std_x:
       colors[index] = 'red'

for index, x in enumerate(edades):
   if abs(x-media_y) > std_y:
       colors[index] = 'red'

plt.scatter(edades, salario_anual_miles, s=100, color=colors)
plt.axhline(media, color='k', linestyle='--')
plt.axvline(media_y, color='k', linestyle='--')

v=media     #y-position of the center
u=media_y    #x-position of the center
b=std_x     #radius on the y-axis
a=std_y    #radius on the x-axis

t = np.linspace(0, 2*pi, 100)
plt.plot( u+a*np.cos(t) , v+b*np.sin(t) )

plt.xlabel('Edad')
plt.ylabel('Salario Anual (miles)')
plt.show()
```

<img src="../figures/outliers/que_son_los_outliers_p0004-00.png" width="600" alt="que_son_los_outliers_p0004-00">

Dentro del circulo azul, los 

valores que están en la media y en rojo los outliers: 3 valores que superan en más de 2 veces el desvío estándar. 

<mark>Veamos -con la ayuda de seaborn -,</mark> **<mark>la línea de tendencia de la misma distribución</mark>** <mark>con y sin outliers:</mark> 

<img src="../figures/outliers/que_son_los_outliers_p0004-04.png" width="600" alt="que_son_los_outliers_p0004-04">

<mark>CON OUTLIERS: La línea de tendencia se mantiene plana sobre todo por el outlier de la edad</mark> 

<img src="../figures/outliers/que_son_los_outliers_p0005-01.png" width="600" alt="que_son_los_outliers_p0005-01">

<mark>SIN OUTLIERS: Al quitar los outliers la tendencia empieza a tener</mark> pendiente 

<mark>Con esto nos podemos dar una idea de qué distinto podría resultar entrenar un modelo de Machine Learning con ó sin esas muestras</mark> anormales. 

# Visualizar Outliers en 3D 

<mark>Vamos viendo que algunas de las muestras del dataset inicial van</mark> quedando fuera! 

<mark>¿Qué pasa si añadimos una 3ra dimensión nuestro dataset? Por</mark> ejemplo, la dimensión de “compras por mes” de cada usuario. 

```python
from mpl_toolkits.mplot3d import Axes3D
fig = plt.figure(figsize=(7,7))
ax = fig.gca(projection='3d')

compras_mes = np.array([1,2,1,20,1,0,3,2,3,0,5,3,2,1,0,1,2,2,2])
media_z = (compras_mes).mean()
std_z = (compras_mes).std()*2

for index, x in enumerate(compras_mes):
   if abs(x-media_z) > std_z:
       colors[index] = 'red'

ax.scatter(edades, salario_anual_miles, compras_mes, s=20, c=colors)
plt.xlabel('Edad')
plt.ylabel('Salario Anual (miles)')
ax.set_zlabel('Compras mensuales')

plt.show()
```

<img src="../figures/outliers/que_son_los_outliers_p0006-00.png" width="600" alt="que_son_los_outliers_p0006-00">

Vemos en 3 dimensiones que hay valores que escapan a la <<distribución normal>>. Valores atípicos en rojo. 

<mark>En el caso de las compras mensuales, vemos que aparece un nuevo “punto rojo” en el eje Z. Debemos pensar si es un usuario que</mark> queremos descartar ó que por el contrario, nos interesa analizar. 

# Outliers en N-dimensiones 

<mark>La realidad es que en los modelos con los que trabajamos constan de muchas dimensiones, podemos tener 30, 100 ó miles. Entonces</mark> ya no parece tan sencillo visualizar los outliers. 

<mark>Podemos seguir detectando los outliers “a ciegas” y manejarlos. O</mark> mediante una librería (más adelante se comenta en el artículo). 

<mark>Podemos graficar múltiples dimensiones haciendo una reducción de dimensiones con PCA ó con T-SNE.</mark> 

**<mark>NOTA</mark>** <mark>: tenemos que pensar que -suponiendo que no hay error en los datos- un valor que analizado en 1 sóla dimensión es un Outlier, analizado en conjunto en “N-dimensiones” puede que NO LO SEA. Entonces no siempre es válida la estrategia de analizar la variable aislada del resto.</mark> 

<mark>Imaginemos que luego de aplicar PCA sobre un conjunto obtenemos los siguientes clusters :</mark> 

<img src="../figures/outliers/que_son_los_outliers_p0007-06.png" width="600" alt="que_son_los_outliers_p0007-06">

<mark>Aquí vemos claramente que hay valores que no “encajan” en ningún conjunto: los outliers. Esto a veces se podría corresponder</mark> con “Anomaly detection”. 

# <mark>Una gráfica de detección sencilla:</mark> Boxplots 

<mark>Una gráfica bastante interesante de conocer es la de los Boxplots, muy utilizados en el mundo financiero. En nuestro caso, podemos visualizar las variables y en esa “cajita” veremos donde se concentra el 50 por ciento de nuestra distribución (percentiles 25 a 75), los valores mínimos y máximos (las rayas en “T”) y -por</mark> supuesto- los outliers, esos “valores extraños” y alejados. 

```python
green_diamond = dict(markerfacecolor='g', marker='D')
fig, ax = plt.subplots()
ax.set_title('Boxplot por Edades')
ax.boxplot(edades, flierprops=green_diamond, labels=["Edad"])
```

<img src="../figures/outliers/que_son_los_outliers_p0008-05.png" width="600" alt="que_son_los_outliers_p0008-05">

Ese diamante verde está muy alejado de nuestra media! 

# Una vez detectados, ¿qué hago? 

Según la lógica de negocio podemos actuar de una manera u otra. 

<mark>Por ejemplo podríamos decidir:</mark> 

- <mark>Las edades fuera de la distribución normal, eliminar.</mark> 

- <mark>El salario que sobrepasa el límite, asignar el valor máximo (media + 2 sigmas).</mark> 

- <mark>Las compras mensuales, mantener sin cambios.</mark> 


# <mark>PyOD: Librería Python para</mark> Detección de Outliers 

<mark>En el código utilicé una medida conocida para la detección de outliers que puede servir:</mark> **<mark>la media de la distribución más 2 sigmas como frontera</mark>** <mark>. Pero existen otras estrategias para delimitar outliers.</mark> 

<mark>Una librería muy recomendada es PyOD . Posee diversas estrategias para detectar Outliers. Ofrece distintos algoritmos, entre ellos Knn que tiene mucho sentido, pues analiza la cercanía entre muestras, PCA , Redes Neuronales , veamos cómo utilizarla en nuestro ejemplo.</mark> 

```python
!pip install pyod  # instala la librería

from pyod.models.knn import KNN
import pandas as pd

X = pd.DataFrame(data={'edad':edades,'salario':salario_anual_miles, 'compras':compras_mes})

clf = KNN(contamination=0.18)
clf.fit(X)
y_pred = clf.predict(X)
X[y_pred == 1]
```

| | compras | edad | salario |
|---:|---:|---:|---:|
| **3** | 20 | 23 | 21 |
| **10** | 5 | 30 | 56 |
| **16** | 2 | 33 | 2 |
| **18** | 2 | 80 | 23 |

La librería PyOd detecta los registros anómalos <mark>Para problemas en la vida real, con múltiples dimensiones conviene apoyarnos en una librería como esta que nos facilitará la tarea de detección y limpieza/transformación del dataset.</mark> 

