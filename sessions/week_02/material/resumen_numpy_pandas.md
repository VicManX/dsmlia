# resumen numpy pandas

> Transcripción literal de `resumen numpy pandas.pdf`.

## Resumen Numpy y Pandas 

Curso Introductorio al Lenguaje de Programación Python 

Tutor 

Pedro Julio Vargas Barrios 

Universidad Distrital Francisco José de Caldas Doctorado en Ingeniería 

##### **ÍNDICE** 

|**Introducción**|**3**|
|---|---|
|**Numpy**|**3**|
|Import numpy as|4|
|Dimensiones de arreglos o matrices|6|
|Accediendo a elementos de los arreglos|7|
|Machine Learning con Python|8|
|Comparación entre Numpy y las listas de python|9|
|Ejemplo de consumo de memoria entre numpy y las listas de python|9|
|Comparación de tiempos de ejecución entre numpy y listas de python|10|
|Crear matrices con numpy|13|
|Crear arreglos usando la función array()|13|
|Matriz de unos|13|
|Matriz de ceros|14|
|Matriz con números aleatorios|14|
|Matriz vacía|17|
|Matriz con un valor en todas las posiciones|17|
|Crear matrices con arange() y linspace()|18|
|Crear matrices identidad|19|
|Inspeccionar matrices|20|
|conocer dimensiones de la matriz|20|
|conocer el tipo de datos|21|
|Conocer tamaño y forma de la matriz|22|
|Cambio de tamaño y forma de las matrices|23|
|Cambiar forma de la matriz|23|
|Extraer un solo valor de la matriz|23|
|Extraer varios valores de una matriz|24|
|Operaciones matemáticas entre matrices, algunas de ellas|25|
|Valor máximo, mínimo y suma|26|
|Raíz cuadrada y desviación estándar|27|
|**Pandas**|**27**|
|Pasos típicos en el procesamiento y análisis de datos|28|
|Series|28|
|Dataframe|31|
|Convertir una matriz de Numpy en un Dataframe de Pandas|31|
|Dataframe con Pandas usando arreglo Numpy|32|
|Datos/estadísticas de la estructura de un dataframe|32|
|Seleccionar datos, índices o columnas|35|
|Importar datos|37|
|Limpiar datos|38|
|**Diferencia entre Numpy y Pandas**|**40**|

# Introducción 

La capacitación del “Curso Introductorio al Lenguaje de Programación Python” se desarrolló con el fin que los investigadores aprendieran conceptos y desarrollaran habilidades básicas de programación en python. Durante las sesiones se tocaron temas como: estructura y elementos básicos de python, operadores lógicos, operadores aritméticos, estructuras de control, colecciones (listas, tuplas y diccionarios), funciones, numpy y pandas. Sobre el último par de temas mencionados, se presenta una recopilación de los ejemplos realizados y enlaces de interés donde se pueden ampliar los conceptos. 

# Numpy 

NumPy es una biblioteca de Python que se usa para trabajar con matrices. También tiene funciones para trabajar en el dominio de álgebra lineal, transformada de Fourier y matrices. 

<u>W3SCHOOL The Python LAB</u> 

Crear arreglo con numpy a partir de una lista 

```python
import numpy
#creando arreglo con numpy a partir de una lista
arreglo = numpy.array([1,2,3,4,5])
print(arreglo)
#creando lista tradicional de python
arreglo_dos= [6,7,8,9,10]
print(arreglo_dos)
```

```text
[1 2 3 4 5]
[6, 7, 8, 9, 10]
```

Variación del ejemplo anterior 

```python
import numpy
#creando arreglo con numpy a partir de una lista
arreglo = numpy.array([1,"abc",3,4,5])
print(arreglo)
#creando lista tradicional de python
arreglo_dos= [6,"def",8,9,10]
print(arreglo_dos)
```

```text
['1' 'abc' '3' '4' '5']
[6, 'def', 8, 9, 10]
```

### Import numpy as 

```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5])

print(arr)
```

NumPy es usado para trabajar con arreglos. El objeto Array in NumPy es llamado ​ **ndarray** ​ . 

```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5])

print(arr)

print(type(arr))
```

```text
[1 2 3 4 5]
<class 'numpy.ndarray'>
```

Creando arreglo a partir de tupla

```python
#creando arreglo a partir de una tupla
import numpy as np
arr = np.array((2, 4, 6, 8, 10))
print(arr)
```

```text
[ 2  4  6  8 10]
```

### Dimensiones de arreglos o matrices 

```python
import numpy as np
a = np.array(42)
# 0-D: Las matrices 0-D, o escalares, son los elementos de una matriz
# Each value in an array is a 0-D array.
b = np.array([1, 2, 3, 4, 5])
# 1-D: Una matriz que tiene matrices 0-D como sus elementos se denomina
# matriz unidimensional o 1-D.
c = np.array([[1, 2, 3], [4, 5, 6]])
# Una matriz que tiene matrices 1-D como sus elementos se denomina matriz 2-D.
d = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])
# Una matriz que tiene matrices 2-D (matrices) como sus elementos se llama matriz 3-D
#ndim is a attribute that returns an integer that tells us
# how many dimensions the array have
print("a:",a.ndim)
print("b:",b.ndim)
print("c:",c.ndim)
print("d:",d.ndim)
```

```text
a: 0
b: 1
c: 2
d: 3
```

### Accediendo a elementos de los arreglos 

Se puede acceder al elemento de un arreglo a través de su índice 

```python
import numpy as np

arreglo = np.array([1, 2, 3, 4])

print(arreglo[0])
```

```text
1
```

Accediendo a un elemento en una segunda dimensión 

```python
import numpy as np

arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])
#Access the 5th element on 2nd dim:
print('5th element on 2nd dim: ', arr[1, 4])
```

```text
5th element on 2nd dim:  10
```

### Machine Learning con Python 

**Numpy: NUM** ​ erical ​ **PY** ​ thon, es una librería que proporciona potentes estructuras de datos, implementa matrices y matrices multidimencionales, estas estructuras de datos garantizan cálculos eficientes con matrices. 

**Numpy array:** ​ Potente objeto de matrices N-dimensonal que tiene forma de filas y columnas, en que tenemos varios elementos que están almacenados en sus respectivas ubicaciones de memoria. 

```python
import numpy as np

matriz_a = np.array([1,2,3])
print("matriz 1-D")
print(matriz_a)
matriz_b = np.array([[4,5,6],[7,8,9]])
print("matriz 2-D")
print(matriz_b)
```

```text
matriz 1-D
[1 2 3]
matriz 2-D
[[4 5 6]
 [7 8 9]]
```

### Comparación entre Numpy y las listas de python 

Numpy ocupa menos memoria Numpy es más rápido en términos de ejecución 

**Tip:** ​ El tipo range es una ​ **lista inmutable de números enteros en sucesión aritmética.** 

- **Inmutable** ​ significa que, a diferencia de las listas, los range no se pueden modificar. 

- Una ​ **sucesión artimética** ​ es una sucesión en la que la diferencia entre dos términos consecutivos es siempre la misma. 

Un range se crea llamando al tipo de datos con uno, dos o tres argumentos numéricos. 

El tipo range() con un único argumento se escribe range(n) y crea una lista inmutable de n números enteros consecutivos que empieza en 0 y acaba en n - 1. 

Para ​ **ver los valores** ​ del range(), es necesario ​ **convertirlo a lista** ​ mediante la función list(). 

```python
A = range(10)
B = range(11,20)
C = range(1,24,3)
print(list(A))
print(list(B))
print(list(C))
```

```text
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
[11, 12, 13, 14, 15, 16, 17, 18, 19]
[1, 4, 7, 10, 13, 16, 19, 22]
```

Ejemplo de consumo de memoria entre numpy y las listas de python 

<u>Ver explicación listas vs numpy</u> 

```python
# importing numpy package
import numpy as np
# importing system module
import sys
# declaring a list of 1000 elements
S= range(1000)
# printing size of each element of the list
```

```python
print("Size of each element of list in bytes: ",sys.getsizeof(S))
# printing size of the whole list
print("Size of the whole list in bytes: ",sys.getsizeof(S)*len(S))
# declaring a Numpy array of 1000 elements
D= np.arange(1000)
# printing size of each element of the Numpy array
print("Size of each element of the Numpy array in bytes: ",D.itemsize)
# printing size of the whole Numpy array
print("Size of the whole Numpy array in bytes: ",D.size*D.itemsize)
```

```text
Size of each element of list in bytes:  48
Size of the whole list in bytes:  48000
Size of each element of the Numpy array in bytes:  8
Size of the whole Numpy array in bytes:  8000
```

Comparación de tiempos de ejecución entre numpy y listas de python <u>Ver explicación listas vs numpy</u> 

```
# importing required packages
import numpy
import time
# size of arrays and lists
size = 1000000
# declaring lists
list1 = range(size)
list2 = range(size)
# declaring arrays
array1 = numpy.arange(size)
array2 = numpy.arange(size)
# capturing time before the multiplication of Python lists
initialTime = time.time()
```

```
# multiplying  elements of both the lists and stored in another list
resultantList = [(a * b) for a, b in zip(list1, list2)]
```

```
# calculating execution time
print("Time taken by Lists to perform multiplication:",
      (time.time() - initialTime),
      "seconds")
# capturing time before the multiplication of Numpy arrays
initialTime = time.time()
# multiplying  elements of both the Numpy arrays and stored in another Numpy array
resultantArray = array1 * array2
# calculating execution time
print("Time taken by NumPy Arrays to perform multiplication:",
      (time.time() - initialTime),
      "seconds")
```

```text
Time taken by Lists to perform multiplication:
0.08123946189880371 seconds
Time taken by NumPy Arrays to perform
multiplication: 0.003489255905151367 seconds
```

### Crear matrices con numpy 

Crear arreglos usando la función array() 

```python
import numpy as np
#arreglo con lista
arr_list = np.array((1, 2, 3, 4, 5))
print(arr_list)
#arreglo con tupla
arr_tuple = np.array((6, 7, 8, 9, 10))
print(arr_tuple)
```

```text
[1 2 3 4 5]
[ 6  7  8  9 10]
```

Matriz:  Se puede definir una matriz, como un conjunto de elementos (números) ordenados en filas y columnas. 

Matriz de unos 

```python
#matriz de unos
import numpy as np
matriz_unos = np.ones((3,4)) #3 filas, 4 columnas
print(matriz_unos)
```

```text
[[1. 1. 1. 1.]
 [1. 1. 1. 1.]
 [1. 1. 1. 1.]]
```

Matriz de ceros 

```python
#matriz de ceros
import numpy as np
matriz_unos = np.zeros((3,4)) #3 filas, 4 columnas
print(matriz_unos)
```

```text
[[0. 0. 0. 0.]
 [0. 0. 0. 0.]
 [0. 0. 0. 0.]]
```

Matriz con números aleatorios 

```python
import numpy as np
#matriz de aleatorios
aleatorios_a = np.random.random(2)
print(aleatorios_a)
aleatorios_b = np.random.random((3,2))
print("\n3x2\n",aleatorios_b)
aleatorios_b2 = np.around(aleatorios_b, decimals=2)
print("\n3x2 con dos decimales",aleatorios_b2)
aleatorios_c= np.random.randint(0, 50, 7)
print("\n0,50,7\n",aleatorios_c)
```

```text
[0.0433 0.6519]

3x2
 [[0.6815 0.9913]
 [0.058  0.0763]
 [0.5066 0.1812]]

3x2 con dos decimales [[0.68 0.99]
 [0.06 0.08]
 [0.51 0.18]]

0,50,7
 [ 0  9 30 15 35 41 16]
```

Otro ejemplo 

```python
import numpy as np
#Generate a 2 x 4 array of ints between 0 and 4, inclusive:
print("a\n",np.random.randint(5, size=(2, 4)))
#Generate a 3 x 4 array of ints between 0 and 4, not inclusive:
print("b\n",np.random.randint(1,5, size=(3, 4)))
```

```text
a
 [[1 4 0 3]
 [0 4 2 3]]
b
 [[2 2 1 2]
 [2 2 1 2]
 [2 2 3 3]]
```

Matriz vacía 

```python
import numpy as np
vacia = np.empty((3,2))
print(vacia)
```

```text
[[4.65317047e-310 0.00000000e+000]
 [0.00000000e+000 0.00000000e+000]
 [0.00000000e+000 0.00000000e+000]]
```

Matriz con un valor en todas las posiciones

```python
import numpy as np
matriz_full= np.full((3,3),5)
print(matriz_full)
```

```text
[[5 5 5]
 [5 5 5]
 [5 5 5]]
```

Crear matrices con arange() y linspace() 

```python
import numpy as np
#matriz con valores entre 1 y 4 (no incluye el 5)
matriz_arange= np.arange(1,5)
print(matriz_arange)
#matriz que comienza en 0 y en pasos de 4 termina en 20
matriz_arange_4= np.arange(0,20,4)
print(matriz_arange_4)
#matriz con 5 valores entre 0 y 2
matriz_linspace= np.linspace(0,2,5)
print(matriz_linspace)
```

```text
[1 2 3 4]
[ 0  4  8 12 16]
[0.  0.5 1.  1.5 2. ]
```

#### Crear matrices identidad 

```python
import numpy as np
identidad_one= np.eye(4,4)
print("identity one\n",identidad_one)
identidad_two= np.identity(4)
print("\nidentity two\n",identidad_two)
```

```text
identity one
 [[1. 0. 0. 0.]
 [0. 1. 0. 0.]
 [0. 0. 1. 0.]
 [0. 0. 0. 1.]]

identity two
 [[1. 0. 0. 0.]
 [0. 1. 0. 0.]
 [0. 0. 1. 0.]
 [0. 0. 0. 1.]]
```

### Inspeccionar matrices 

conocer dimensiones de la matriz 

```python
import numpy as np
#Conocer dimensiones de la matriz
m1 = np.array(34)
m2 = np.array([32,53])
m3 = np.array([5,64,21])
m4 = np.array([[5,64,21]])
m5 = np.array([[34,64],[61,7]])
print(m1.ndim)
print(m2.ndim)
print(m3.ndim)
print(m4.ndim)
print(m5.ndim)
```

```text
0
1
1
2
2
```

conocer el tipo de datos 

```python
import numpy as np
m1 = np.array([2,53])
m2 = np.array(["Colombia","64","21"])
m3 = np.array([21.4,342.3,15])
print(m1.dtype)
print(m2.dtype)
print(m3.dtype)
```

```text
int64
<U8
float64
```

Conocer tamaño y forma de la matriz 

```python
import numpy as np
#conocer tamaño y forma de la matriz
m1 = np.array([[2,4,6,8,10,12]])
m2 = np.array([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15]])
print(m1)
print(m1.size)#Numero de "elementos"
print(m1.shape)#forma, para este caso 1x6
print("\n",m2)
print(m2.size)#Numero de "elementos"
print(m2.shape)#forma, para este caso 3x5
```

```text
[[ 2  4  6  8 10 12]]
6
(1, 6)

 [[ 1  2  3  4  5]
 [ 6  7  8  9 10]
 [11 12 13 14 15]]
15
(3, 5)
```

### Cambio de tamaño y forma de las matrices 

Cambiar número de filas y columnas que le da una nueva vista a un objeto 

Cambiar forma de la matriz 

```python
#cambiar forma de matriz
import numpy as np
matriz_inicial= np.array([[3,6,9,12],[0,5,10,15]])
print (matriz_inicial)#imprime la matriz de 2x4
matriz_cambiada= matriz_inicial.reshape(4,2)#se crea una nueva con otra forma 4x2
print (matriz_cambiada)
```

Extraer un solo valor de la matriz 

```python
import numpy as np
#Extraer un valor de la matriz
a= np.array([[3,5,7,1],[2,4,0,9]])
print(a)#imprime toda la matriz
print(a[0,2])#imprime el valor de la fila 0, columna 2
```

```text
[[3 5 7 1]
 [2 4 0 9]]
7
```

Extraer varios valores de una matriz 

```python
import numpy as np
#Extraer varios valores de la matriz
#Extraer todos los valores que están en la posición 2 de las columnas
a= np.array([[3,5,7,1],[2,4,0,9],[34,2,6,20]])
print(a)#imprime todos los valores que están en la posición 2 de las columnas
print(a[0:,2])
```

```text
[[ 3  5  7  1]
 [ 2  4  0  9]
 [34  2  6 20]]
[7 0 6]
```

Operaciones matemáticas entre matrices, algunas de ellas suma, resta, multiplicación y división entre matrices 

```python
import numpy as np
a = np.array([[2,3,5,7],[4,7,2,0,]])
b = np.array([[6,1,2,4],[1,7,3,5]])
print(a+b,"\n")
print(a-b,"\n")
print(a*b,"\n")
print(a/b)
```

```text
[[ 8  4  7 11]
 [ 5 14  5  5]]

[[-4  2  3  3]
 [ 3  0 -1 -5]]

[[12  3 10 28]
 [ 4 49  6  0]]

[[0.33333333 3.         2.5        1.75      ]
 [4.         1.         0.66666667 0.        ]]
```

Valor máximo, mínimo y suma 

```python
import numpy as np
#valor maximo, mínimo y suma de elementos de una matriz
m1= np.array([[9,5,0,4],[3,8,2,1],[4,12,7,10]])
print(m1.min())
print(m1.max())
print(m1.sum())
```

```text
0
12
65
```

Raíz cuadrada y desviación estándar 

```python
import numpy as np
#Raiz cuadrada y desviación estándar
m= np.array([[9,5,0,4],[3,8,2,1],[4,12,7,10]])
print("\nRaiz cuadrada:\n",np.sqrt(m))
print("\nDesviación estándar:\n",np.std(m))
```

```text

Raiz cuadrada:
 [[3.         2.23606798 0.         2.        ]
 [1.73205081 2.82842712 1.41421356 1.        ]
 [2.         3.46410162 2.64575131 3.16227766]]

Desviación estándar:
 9.399689711190826
```

# Pandas 

Su nombre se deriva de **PANel DAta** ​ , y es una Librería de Python para ciencia de datos y machine learning. Pandas proporciona unas estructuras de datos flexibles y que permiten trabajar con ellos de forma muy eficiente. Pandas ofrece las siguientes estructuras de datos: 

**Series:** ​ Son arrays unidimensionales con indexación (arrays con índice o etiquetados), similar a los diccionarios. Pueden generarse a partir de ​ <u>diccionarios o de listas.</u> 

**DataFrame** ​ : Son estructuras de datos similares a las tablas de bases de datos relacionales como SQL; es decir que son estructuras de datos etiquetados bidimensionales. Sus componentes son: 

- Datos 

- índices: 

- Columnas: 

Se pueden especificar los nombres de índices (filas) y columnas 

**Panel, Panel4D y PanelND:** ​ Estas estructuras de datos permiten trabajar con más de dos dimensiones. 

Pasos típicos en el procesamiento y análisis de datos 

1. Cargar 

2. Preparar 

3. Manipular 

4. Modelar 

5. Analizar 

#### Series 

<u>Ver más información sobre series</u> 

```python
import pandas as pd
#serie a partir de una lista
serie_a = pd.Series([1,3,5,7])
print(serie_a)
#serie a partir de una lista asignando indices
serie_b = pd.Series([2,4,6,8,10], index=['a','b','c','d','e'])
print(serie_b)
#seria a partir de un diccionario
serie_c= pd.Series({"nombre":"juan", "edad":23, "color preferido":"rojo", "ciudad":"Bogotá"})
print(serie_c)
#seleccion de datos según posiciones
serie_d= pd.Series([3,4,3,6,32], index=['a','b','c','d','e'])
print("elemento en la posicion 3 de la serie d:",serie_d[2])
print("elemento en la con el indice d de la serie d:",serie_d['c'])
```

```python
#seleccionando con condiciones
serie_e= pd.Series([10,41,7,6,32,23,76,234,0])
print(serie_e[(serie_e>10) & (serie_e<100)])
```

```text
0    1
1    3
2    5
3    7
dtype: int64
a     2
b     4
c     6
d     8
e    10
dtype: int64
nombre               juan
edad                   23
color preferido      rojo
ciudad             Bogotá
dtype: object
elemento en la posicion 3 de la serie d: 3
elemento en la con el indice d de la serie d: 3
1    41
4    32
5    23
6    76
dtype: int64
```

```python
import pandas as pd

#Creando Series a partir de listas
mi_equipo= pd.Series(["Higuita","Yepes","James","Tino","Falcao"],index=[1,3,10,11,9])
print(mi_equipo)
```

```python
#Creando una lista a partir de diccionarios
diccionario={1:"Higuita",3:"Yepes",10:"james",11:"Tino",9:"Falcao"}
mi_equipo_diccionario =pd.Series(diccionario)
print(mi_equipo_diccionario)
```

#### Dataframe 

Nota: ​ _Para machine learning se utilizan estructuras de datos de dos dimensiones, por ello los siguientes pasos se presentarán ejemplos de dataframes_ 

Convertir una matriz de Numpy en un Dataframe de Pandas 

```python
# Convertir una matriz de Numpy en un Dataframe de Pandas
import numpy as np
import pandas as pd
```

```python
data = np.array([['','col1','col2'],['fila1',23,76],['fila2',91,10]])
print("matriz con numpy:\n",data)
print("\nDataframe:\n",pd.DataFrame(data=data[1:,1:],index=data[1:,0], columns=data[0,1:]))
```

```text
matriz con numpy:
 [['' 'col1' 'col2']
 ['fila1' '23' '76']
 ['fila2' '91' '10']]

Dataframe:
       col1 col2
fila1   23   76
fila2   91   10
```

Dataframe con Pandas usando arreglo Numpy 

```python
# Dataframe usando Numpy
import numpy as np
import pandas as pd
dtf= pd.DataFrame(np.array([[20,30,40],[12,13,15],[22,33,55]]))
print(dtf)
```

```text
    0   1   2
0  20  30  40
1  12  13  15
2  22  33  55
```

Datos/estadísticas de la estructura de un dataframe 

```python
import numpy as np
import pandas as pd
dtf= pd.DataFrame(np.array([[1,2,54],[2,0,55],[3,43,5],[10,20,30]]))
print("DATAFRAME\n",dtf)
```

```python
print('\ntamano del dataframe:',dtf.shape)#muestra (numFilas, numColumnas) (4,3)
print('altura: ',len(dtf.index)) #conocer la altura del dataframe (4)
print("\nmedia o promedio de las columnas:\n", dtf.mean())
print("\nmediana de cada columna:\n", dtf.median())
print("\ndesviación estándar:\n",dtf.std())
print("\ncorrelacion de las columnas:\n", dtf.corr())
```

```python
print("\nnumeros de valores no nulos en cada columna\n", dtf.count())
print("\nvalor más alto en cada colúmna:\n", dtf.max())
print("\nvalor más bajo en cada colúmna:\n", dtf.min())
print("estadisticas resumen:\n", dtf.describe()) #estadisticas de resumen para col numericas
```

```text
DATAFRAME
     0   1   2
0   1   2  54
1   2   0  55
2   3  43   5
3  10  20  30

tamano del dataframe: (4, 3)
altura:  4
```

```text
media o promedio de las columnas:
 0     4.00
1    16.25
2    36.00
dtype: float64

mediana de cada columna:
 0     2.5
1    11.0
2    42.0
dtype: float64

desviación estándar:
 0     4.082483
1    19.972898
2    23.678401
dtype: float64
```

```text
correlacion de las columnas:
           0         1         2
0  1.000000  0.290250 -0.334483
1  0.290250  1.000000 -0.998746
2 -0.334483 -0.998746  1.000000
```

```text
numeros de valores no nulos en cada columna
 0    4
1    4
2    4
dtype: int64
```

```text
valor más alto en cada colúmna:
 0    10
1    43
2    55
dtype: int64
```

```text
valor más bajo en cada colúmna:
 0    1
1    0
2    5
dtype: int64
estadisticas resumen:
```

```text
estadisticas resumen:
                0          1          2
count   4.000000   4.000000   4.000000
mean    4.000000  16.250000  36.000000
std     4.082483  19.972898  23.678401
min     1.000000   0.000000   5.000000
25%     1.750000   1.500000  23.750000
50%     2.500000  11.000000  42.000000
75%     4.750000  25.750000  54.250000
max    10.000000  43.000000  55.000000
```

Seleccionar datos, índices o columnas 

```python
import numpy as np
import pandas as pd
dtf= pd.DataFrame(np.array([[1,2,54],[2,0,55],[3,43,5],[10,20,30]]))
print("DATAFRAME\n",dtf)
print("\nseleccionar la primera columna:\n", dtf[0])
print("\nseleccionar la primera y tercera columna:\n", dtf[[0,2]])#retorna un nuevo dataframe
```

```python
print("\nTomar un valor especifico (fila y columna):", dtf.iloc[3][1])
print("\nobtener valroes de la primera fila:\n", dtf.loc[0])
print("\nobtener valroes de la primera fila con iloc:\n", dtf.iloc[0,:])
```

```text
DATAFRAME
     0   1   2
0   1   2  54
1   2   0  55
2   3  43   5
3  10  20  30
```

```text
seleccionar la primera columna:
 0     1
1     2
2     3
3    10
Name: 0, dtype: int64
```

```text
seleccionar la primera y tercera columna:
     0   2
0   1  54
1   2  55
2   3   5
3  10  30
```

```text
Tomar un valor especifico (fila y columna): 20
```

```text
obtener valroes de la primera fila:
 0     1
1     2
2    54
Name: 0, dtype: int64
```

```text
obtener valroes de la primera fila con iloc:
 0     1
1     2
2    54
Name: 0, dtype: int64
```

#### Importar datos 

Archivo local 

```python
import pandas as pd
datos=pd.read_csv('techogar.csv',header=0)
print (datos)
print (datos['Cable'])
print (datos.ix[0:3])
print (datos.sort_values(by='Teléfono',ascending=…
print (datos[datos.ix[:,5]<10])
tel=datos['Teléfono']
print (tel[tel>10])
```

Datos remotos (url, bases de datos) 

#### Limpiar datos 

```python
#Limpiar datos
import numpy as np
import pandas as pd
dataframe_one= pd.DataFrame(np.array([[1,2,np.NaN],[2,0,55],[0,43,5],[10,20,30]]))
dataframe_one.columns=['a','b','c']
print("DATAFRAME ONE\n",dataframe_one)
dataframe_two= pd.DataFrame(np.array([[0,2,np.NaN],[np.nan,np.nan,55],[23,43,np.nan]]))
dataframe_two.columns=['a','b','c']
print("\nDATAFRAME TWO\n",dataframe_two)
```

```python
print("\nReemplazar todos los datos NaN con 0:\n", dataframe_two.fillna(0))
print("\nRemplazar los NaN de las columnas a,b y c  con los valores 1,2, y 3\n")
values = {'a': 1, 'b': 2, 'c': 3}
print(dataframe_two.fillna(value=values))
```

```text
DATAFRAME ONE
       a     b     c
0   1.0   2.0   NaN
1   2.0   0.0  55.0
2   0.0  43.0   5.0
3  10.0  20.0  30.0

DATAFRAME TWO
       a     b     c
0   0.0   2.0   NaN
1   NaN   NaN  55.0
2  23.0  43.0   NaN
```

```text
Reemplazar todos los datos NaN con 0:
       a     b     c
0   0.0   2.0   0.0
1   0.0   0.0  55.0
2  23.0  43.0   0.0

Remplazar los NaN de las columnas a,b y c  con
los valores 1,2, y 3

      a     b     c
0   0.0   2.0   3.0
1   1.0   2.0  55.0
2  23.0  43.0   3.0
```

Teniendo en cuenta las matrices anteriores, obtener un matriz de boleana con valores isnull o NaN 

```python
print("\ndataframe one\n",dataframe_one.isnull())
print("\ndataframe two\n",dataframe_two.isna())
```

```text
DATAFRAME ONE
       a     b     c
0   1.0   2.0   NaN
1   2.0   0.0  55.0
2   0.0  43.0   5.0
3  10.0  20.0  30.0

DATAFRAME TWO
       a     b     c
0   0.0   2.0   NaN
1   NaN   NaN  55.0
2  23.0  43.0   NaN
```

```text
dataframe one
        a      b      c
0  False  False   True
1  False  False  False
2  False  False  False
3  False  False  False

dataframe two
        a      b      c
0  False  False   True
1   True   True  False
2  False  False   True
```

# Diferencia entre Numpy y Pandas 

Los datos en ​ **<u>Numpy</u>** <u>se almacenan como arreglos muy parecidos a las matrices</u> ​ <u>,</u> donde no se tienen las etiquetas de columnas ni filas. **Pandas** ​ por su parte estructura sus datos como ​ <u>series</u> ​ <u>(</u> creadas a partir tanto de listas como de diccionarios), que serían como matrices de una sola dimensión, pero ​ <u>con un</u> “índice” <u>o</u> “nombre” 

para las columnas el cual es asignado directamente por Pandas ​ y que puede ser manipulada por el programador. Por su parte los ​ <u>dataframe</u> de Pandas son estructuras de ​ <u>dos dimensiones</u> con columnas potencialmente diferentes que cuenta con ​ <u>índices tanto en las columnas como en las filas</u> ​ <u>,</u> tienen datos heterogéneos y el tamaño y los datos pueden ser mutables. 

| Data Structure | Dimensions | Description |
|---|---|---|
| Series | 1 | 1D labeled homogeneous array, sizeimmutable. |
| Data Frames | 2 | General 2D labeled, size-mutable tabular structure with potentially heterogeneously typed columns. |
| Panel | 3 | General 3D labeled, size-mutable array. |
