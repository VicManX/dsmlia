# numpy

> Transcripción literal de `numpy.pdf`.

# La librería Numpy 

<mark>NumPy es una librería de Python especializada en el cálculo numérico y el análisis de datos, especialmente para un gran</mark> volumen de datos. 

<mark>Incorpora una nueva clase de objetos llamados</mark> **<mark>arrays</mark>** <mark>que permite representar colecciones de datos de un mismo tipo en varias dimensiones, y funciones muy eficientes para su</mark> manipulación. 

La clase de objetos <mark>`array`</mark> 

<mark>Un array es una estructura de datos de un mismo tipo organizada en forma de tabla o cuadrícula de distintas</mark> dimensiones. 

Las dimensiones de un array también se conocen como **ejes** . 

<img src="../figures/numpy/numpy_p0001-07.png" width="600" alt="numpy_p0001-07">

## Creación de arrays 

Para crear un array se utiliza la siguiente función de NumPy 

<mark>`np.array(lista)` : Crea un array a partir de la lista o tupla</mark> <mark>`lista` y devuelve una referencia a él. El número de dimensiones del array dependerá de las listas o tuplas anidadas en</mark> <mark>`lista` :</mark> 

- <mark>Para una lista de valores se crea un array de una dimensión, también conocido como</mark> **<mark>vector</mark>** <mark>.</mark> 

- <mark>Para una lista de listas de valores se crea un array de dos dimensiones, también conocido como</mark> **<mark>matriz</mark>** <mark>.</mark> 

- <mark>Para una lista de listas de listas de valores se crea un array de tres dimensiones, también conocido como</mark> **<mark>cubo</mark>** <mark>.</mark> 

- <mark>Y así sucesivamente. No hay límite en el número de dimensiones del array más allá de la memoria disponible en el sistema.</mark> 

Los elementos de la lista o tupla deben ser del mismo tipo. 

```python
>>> # Array de una dimensión
>>> a1 = np.array([1, 2, 3])
>>> print(a1)
[1 2 3]
>>> # Array de dos dimensiones
>>> a2 = np.array([[1, 2, 3], [4, 5, 6]])
>>> print(a2)
[[1 2 3]
 [4 5 6]]
>>> # Array de tres dimensiones
>>> a3 = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
>>> print(a3)
[[[ 1  2  3]
  [ 4  5  6]]
 [[ 7  8  9]
  [10 11 12]]]
Otras funciones útiles que permiten generar arrays son:
```

<mark>`np.empty(dimensiones)` : Crea y devuelve una referencia a un array vacío con las dimensiones especificadas en la</mark> tupla <mark>`dimensiones`</mark> . 

<mark>`np.zeros(dimensiones)` : Crea y devuelve una referencia a un array con las dimensiones especificadas en la</mark> tupla <mark>`dimensiones`</mark> cuyos elementos son todos ceros. 

<mark>`np.ones(dimensiones)` : Crea y devuelve una referencia a un array con las dimensiones especificadas en la</mark> tupla <mark>`dimensiones`</mark> cuyos elementos son todos unos. 

<mark>`np.full(dimensiones, valor)` : Crea y devuelve una referencia a un array con las dimensiones especificadas en la</mark> tupla <mark>`dimensiones`</mark> cuyos elementos son todos <mark>`valor`</mark> . 

<mark>`np.identity(n)` : Crea y devuelve una referencia a la matriz</mark> identidad de dimensión `n` . 

<mark>`np.arange(inicio, fin, salto)` : Crea y devuelve una referencia a un array de una dimensión cuyos elementos son la secuencia desde</mark> <mark>`inicio` hasta</mark> <mark>`fin` tomando valores</mark> cada <mark>`salto` .</mark> 

<mark>`np.linspace(inicio, fin, n)` : Crea y devuelve una referencia a un array de una dimensión cuyos elementos son la</mark> secuencia de `n` valores equidistantes desde <mark>`inicio`</mark> hasta <mark>`fin` .</mark> 

<mark>`np.random.random(dimensiones)` : Crea y devuelve una referencia a un array con las dimensiones especificadas en la</mark> tupla <mark>`dimensiones`</mark> cuyos elementos son aleatorios. 

```
>>> print(np.zeros(3,2))
[[0. 0. 0.]
 [0. 0. 0.]]
>>> print(np.idendity(3))
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]]
>>> print(np.arange(1, 10, 2))
[1 3 5 7 9]
>>> print(np.linspace(0, 10, 5))
[ 0.   2.5  5.   7.5 10. ]
```

## Atributos de un array 

<mark>Existen varios atributos y funciones que describen las</mark> características de un array. 

<mark>`a.ndi`</mark> : Devuelve el número de dimensiones del array `a` . 

<mark>`a.shape`</mark> : Devuelve una tupla con las dimensiones del array `a` . <mark>`a.size`</mark> : Devuelve el número de elementos del array `a` . 

<mark>`a.dtype` : Devuelve el tipo de datos de los elementos del</mark> array `a` . 

Acceso a los elementos de un array 

<mark>Para acceder a los elementos contenidos en un array se usan índices al igual que para acceder a los elementos de una lista, pero indicando los índices de cada dimensión separados por</mark> comas. 

<mark>Al igual que para listas, los índices de cada dimensión comienzn</mark> en 0. 

<mark>También es posible obtener subarrays con el operador dos puntos</mark> <mark>`:` indicando el índice inicial y el siguiente al final para</mark> cada dimensión, de nuevo separados por comas. 

```
>>> a = np.array([[1, 2, 3], [4, 5, 6]])
>>> print(a[1, 0])  # Acceso al elemento de la fila 1 columna 0
4
>>> print(a[1][0])  # Otra forma de acceder al mismo elemento
4
>>> print(a[:, 0:2])
[[1 2]
 [4 5]]
```

Filtrado de elementos de un array 

<mark>Una característica muy útil de los arrays es que es muy fácil obtener otro array con los elementos que cumplen una</mark> condición. 

<mark>`a[condicion]` : Devuelve una lista con los elementos del</mark> array `a` que cumplen la condición <mark>`condicion` .</mark> 

```
>>> a = np.array([[1, 2, 3], [4, 5, 6]])
>>> print(a[(a % 2 == 0)])
[2 4 6]
>>> print(a[(a % 2 == 0) &  (a > 2)])
[2 4]
```

Operaciones matemáticas con arrays 

<mark>Existen dos formas de realizar operaciones matemáticas con</mark> arrays: a nivel de elemento y a nivel de array. 

<mark>Las operaciones a nivel de elemento operan los elementos que ocupan la misma posición en dos arrays. Se necesitan, por tanto, dos arrays con las mismas dimensiones y el resultado es</mark> una array de la misma dimensión. 

<mark>Los operadores mamemáticos</mark> <mark>`+` ,</mark> <mark>`-` ,</mark> <mark>`*` ,</mark> <mark>`/` ,</mark> <mark>`%` ,</mark> <mark>`**` se utilizan para la realizar suma, resta, producto, cociente, resto y potencia a</mark> nivel de elemento. 

```
>>> a = np.array([[1, 2, 3], [4, 5, 6]])
>>> b = np.array([[1, 1, 1], [2, 2, 2]])
>>> print(a + b )
[[2 3 4]
 [6 7 8]]
>>> print(a / b)
[[1.  2.  3. ]
 [2.  2.5 3. ]]
>>> print(a ** 2)
[[ 1  4  9]
 [16 25 36]]
```

Operaciones matemáticas a nivel de array 

Para realizar el producto matricial se utiliza el método 

<mark>`a.dot(b)` : Devuelve el array resultado del producto matricial de los arrays</mark> <mark>`a` y</mark> <mark>`b` siempre y cuando sus dimensiones sean</mark> compatibles. 

Y para trasponer una matriz se utiliza el método 

<mark>`a.T`</mark> : Devuelve el array resultado de trasponer el array `a` . 

```
>>> a = np.array([[1, 2, 3], [4, 5, 6]])
>>> b = np.array([[1, 1], [2, 2], [3, 3]])
>>> print(a.dot(b))
[[14 14]
 [32 32]]
>>> print(a.T)
[[1 4]
 [2 5]
 [3 6]]
```

