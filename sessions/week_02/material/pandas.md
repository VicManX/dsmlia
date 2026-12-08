# pandas

> Transcripción literal de `pandas.pdf`.

# La librería Pandas 

<u><mark>Pandas</mark></u> <mark>es una librería de Python especializada en el</mark> manejo y análisis de estructuras de datos. 

<mark>Las principales características de esta librería son:</mark> 

- <mark>Define nuevas estructuras de datos basadas en los arrays de la librería NumPy pero con nuevas funcionalidades.</mark> 

- <mark>Permite leer y escribir fácilmente ficheros en formato CSV, Excel y bases de datos SQL.</mark> 

- <mark>Permite acceder a los datos mediante índices o nombres para filas y columnas.</mark> 

- <mark>Ofrece métodos para reordenar, dividir y combinar conjuntos de datos.</mark> 

- <mark>Permite trabajar con series temporales.</mark> 

- <mark>Realiza todas estas operaciones de manera muy eficiente.</mark> 

Tipos de datos de Pandas 

<mark>Pandas dispone de tres estructuras de datos diferentes:</mark> 

- <mark>Series: Estructura de una dimensión.</mark> 

- <mark>DataFrame: Estructura de dos dimensiones (tablas).</mark> 

- <mark>Panel: Estructura de tres dimensiones (cubos).</mark> 

<mark>Estas estructuras se construyen a partir de arrays de la</mark> librería NumPy, añadiendo nuevas funcionalidades. 

La clase de objetos Series 

<mark>Son estructuras similares a los arrays de una dimensión. Son homogéneas, es decir, sus elementos tienen que ser del mismo tipo, y su tamaño es inmutable, es decir, no se</mark> puede cambiar, aunque si su contenido. 

<mark>Dispone de un índice que asocia un nombre a cada elemento del la serie, a través de la cuál se accede al</mark> elemento. 

<mark>Ejemplo. La siguiente serie contiene las asignaturas de un</mark> curso. 

Estructura de la serie: la primera fila es el **índice** y la segunda los **valores**.

| Índice | A1 | A2 | A3 | A4 |
|---|---|---|---|---|
| **Valores** | Matemáticas | Economía | Programación | Inglés |

## <mark>Creación de una serie a partir de una lista</mark> 

- <mark>`Series(data=lista, index=indices, dtype=tipo)` : Devuelve un objeto de tipo Series con los datos de la lista</mark> <mark>`lista` , las filas especificados en la lista</mark> <mark>`indices` y el tipo de datos indicado en</mark> <mark>`tipo` . Si no se pasa la lista de índices se utilizan como índices los enteros del 0 al n−1, done n es el tamaño de la serie. Si no se pasa el tipo de dato se infiere.</mark> 

```
>>> import pandas as pd
>>> s = pd.Series(['Matemáticas', 'Historia', 'Economía',
'Programación', 'Inglés'], dtype='string')
>>> print(s)
0     Matemáticas
1        Historia
2        Economía
3    Programación
4          Inglés
dtype: string
```

Creación de una serie a partir de un diccionario 

- <mark>`Series(data=diccionario, index=indices)` : Devuelve un objeto de tipo Series con los valores del diccionario</mark> <mark>`diccionario` y las filas especificados en la</mark> 

<mark>lista</mark> <mark>`indices` . Si no se pasa la lista de índices se utilizan como índices las claves del diccionario.</mark> 

```
>>> import pandas as pd
>>> s = pd.Series({'Matemáticas': 6.0,  'Economía': 4.5,
'Programación': 8.5})
>>> print(s)
Matemáticas     6.0
Economía        4.5
Programación    8.5
dtype: float64
```

## Atributos de una serie 

<mark>Existen varias propiedades o métodos para ver las características de una serie.</mark> 

- <mark>`s.size` : Devuelve el número de elementos de la serie</mark> <mark>`s` .</mark> 

- <mark>`s.index` : Devuelve una lista con los nombres de las filas del DataFrame</mark> <mark>`s` .</mark> 

- <mark>`s.dtype` : Devuelve el tipo de datos de los elementos de la serie</mark> <mark>`s` .</mark> 

```
>>> import pandas as pd
>>> s = pd.Series([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
>>> s.size
10
>>> s.index
RangeIndex(start=0, stop=10, step=1)
>>> s.dtype
dtype('int64')
```

## Acceso a los elementos de una serie 

<mark>El acceso a los elementos de un objeto del tipo Series puede ser a través de posiciones o través de índices</mark> (nombres). 

#### **Acceso por posición** 

<mark>Se realiza de forma similar a como se accede a los elementos de un array.</mark> 

- <mark>`s[i]` : Devuelve el elemento que ocupa la posición</mark> <mark>`i+1` en la serie</mark> <mark>`s` .</mark> 

- <mark>`s[nombres]` : Devuelve otra serie con los elementos con los nombres de la lista</mark> <mark>`nombres` en el índice.</mark> 

#### **<mark>Acceso por índice</mark>** 

- <mark>`s[nombre]` : Devuelve el elemento con el nombre</mark> <mark>`nombre` en el índice.</mark> 

- <mark>`s[nombres]` : Devuelve otra serie con los elementos correspondientes a los nombres indicadas en la lista</mark> <mark>`nombres` en el índice.</mark> 

```
>>> s[1:3]
Economía        4.5
Programación    8.5
dtype: float64
>>> s['Economía']
4.5
>>> s[['Programación', 'Matemáticas']]
Programación    8.5
Matemáticas     6.0
dtype: float64
```

## Resumen descriptivo de una serie 

<mark>Las siguientes funciones permiten resumir varios aspectos de una serie:</mark> 

- <mark>`s.count()` : Devuelve el número de elementos que no son nulos ni</mark> <mark>`NaN` en la serie</mark> <mark>`s` .</mark> 

- <mark>`s.sum()` : Devuelve la suma de los datos de la serie</mark> <mark>`s` cuando los datos son de un tipo numérico, o la concatenación de ellos cuando son del tipo cadena</mark> <mark>`str` .</mark> 

- <mark>`s.cumsum()` : Devuelve una serie con la suma acumulada de los datos de la serie</mark> <mark>`s` cuando los datos son de un tipo numérico.</mark> 

- <mark>`s.value`</mark> `_` <mark>`counts()` : Devuelve una serie con la frecuencia (número de repeticiones) de cada valor de la serie</mark> <mark>`s` .</mark> 

- <mark>`s.min()` : Devuelve el menor de los datos de la serie</mark> <mark>`s` .</mark> 

- <mark>`s.max()` : Devuelve el mayor de los datos de la serie</mark> <mark>`s` .</mark> 

- <mark>`s.mean()` : Devuelve la media de los datos de la serie</mark> <mark>`s` cuando los datos son de un tipo numérico.</mark> 

- <mark>`s.std()` : Devuelve la desviación típica de los datos de la serie</mark> <mark>`s` cuando los datos son de un tipo numérico.</mark> 

- <mark>`s.describe()` : Devuelve una serie con un resumen descriptivo que incluye el número de datos, su suma, el mínimo, el máximo, la media, la desviación típica y los cuartiles.</mark> 

```
>>> import pandas as pd
>>> s = pd.Series([1, 1, 1, 1, 2, 2, 2, 3, 3, 4])
>>> s.count()
10
>>> s.sum()
20
>>> s.cumsum()
0     1
1     2
2     3
3     4
4     6
5     8
6    10
7    13
8    16
9    20
dtype: int64
>>> s.value_counts()
1    4
2    3
3    2
4    1
dtype: int64
>>> s.value_counts(normalize=True)
1    0.4
2    0.3
3    0.2
4    0.1
dtype: float64
>>> s.min()
1
>>> s.max()
4
>>> s.mean()
2.0
>>> s.std()
1.0540925533894598
>>> s.describe()
count    10.000000
mean      2.000000
std       1.054093
```

```
min       1.000000
25%       1.000000
50%       2.000000
75%       2.750000
max       4.000000
dtype: float64
```

Aplicar operaciones a una serie 

<mark>Los operadores binarios (</mark> <mark>`+` ,</mark> <mark>`*` ,</mark> <mark>`/` , etc.) pueden utilizarse con una serie, y devuelven otra serie con el resultado de aplicar</mark> la operación a cada elemento de la serie. 

```
>>> import pandas as pd
s = pd.Series([1, 2, 3, 4])
>>> s*2
0    2
1    4
2    6
3    8
dtype: int64
>>> s%2
0    1
1    0
2    1
3    0
dtype: int64
>>> s = pd.Series(['a', 'b', 'c'])
>>> s*5
0    aaaaa
1    bbbbb
2    ccccc
dtype: object
```

Aplicar funciones a una serie 

<mark>También es posible aplicar una función a cada elemento de la serie mediante el siguiente método:</mark> 

- <mark>`s.apply(f)` : Devuelve una serie con el resultado de aplicar la función</mark> <mark>`f` a cada uno de los elementos de la serie</mark> <mark>`s` .</mark> 

```
>>> import pandas as pd
>>> from math import log
>>> s = pd.Series([1, 2, 3, 4])
>>> s.apply(log)
0    0.000000
1    0.693147
2    1.098612
3    1.386294
dtype: float64
>>> s = pd.Series(['a', 'b', 'c'])
```

```
>>> s.apply(str.upper)
0    A
1    B
2    C
dtype: object
```

## Filtrado de una serie 

<mark>Para filtrar una serie y quedarse con los valores que cumplen una determinada condición se utiliza el siguiente método:</mark> 

- <mark>`s[condicion]` : Devuelve una serie con los elementos de la serie</mark> <mark>`s` que se corresponden con el valor</mark> <mark>`True` de la lista booleana</mark> <mark>`condicion` .</mark> <mark>`condicion` debe ser una lista de valores booleanos de la misma longitud que la serie.</mark> 

```
>>> import pandas as pd
>>> s = pd.Series({'Matemáticas': 6.0,  'Economía': 4.5,
'Programación': 8.5})
>>> print(s[s > 5])
Matemáticas     6.0
Programación    8.5
dtype: float64
```

## Ordenar una serie 

<mark>Para ordenar una serie se utilizan los siguientes métodos:</mark> 

- <mark>`s.sort`</mark> `_` <mark>`values(ascending=booleano` ) : Devuelve la serie que resulta de ordenar los valores la serie</mark> <mark>`s` . Si argumento del parámetro</mark> <mark>`ascending` es</mark> <mark>`True` el orden es creciente y si es</mark> <mark>`False` decreciente.</mark> 

- <mark>`df.sort`</mark> `_` <mark>`index(ascending=booleano` ) : Devuelve la serie que resulta de ordenar el índice de la serie</mark> <mark>`s` . Si el argumento del parámetro</mark> <mark>`ascending` es</mark> <mark>`True` el orden es creciente y si es</mark> <mark>`False` decreciente.</mark> 

```
>>> import pandas as pd
>>> s = pd.Series({'Matemáticas': 6.0,  'Economía': 4.5,
'Programación': 8.5})
>>> print(s.sort_values())
Economía        4.5
Matemáticas     6.0
Programación    8.5
dtype: float64
>>> print(s.sort_index(ascending = False))
```

```
Programación    8.5
Matemáticas     6.0
Economía        4.5
dtype: float64
```

Eliminar los dados desconocidos en una serie 

<mark>Los datos desconocidos representan en Pandas por</mark> <mark>`NaN` y los nulos por</mark> <mark>`None` . Tanto unos como otros suelen ser un problema a la hora de realizar algunos análisis de datos, por lo que es habitual eliminarlos. Para eliminarlos de una serie se utiliza el siguiente método:</mark> 

- <mark>`s.dropna()` : Elimina los datos desconocidos o nulos de la serie</mark> <mark>`s` .</mark> 

```
>>> import pandas as pd
>>> import numpy as np
>>> s = pd.Series(['a', 'b', None, 'c', np.NaN,  'd'])
>>> s
0       a
1       b
2    None
3       c
4     NaN
5       d
dtype: object
>>> s.dropna()
0    a
1    b
3    c
5    d
dtype: object
```

La clase de objetos DataFrame 

<mark>Un objeto del tipo DataFrame define un conjunto de datos estructurado en forma de tabla donde cada columna es un objeto de tipo Series, es decir, todos los datos de una misma columna son del mismo tipo, y las filas son registros</mark> que pueden contender datos de distintos tipos. 

<mark>Un DataFrame contiene dos índices, uno para las filas y otro para las columnas, y se puede acceder a sus elementos mediante los nombres de las filas y las</mark> columnas. 

**<mark>Ejemplo</mark>** <mark>. El siguiente DataFrame contiene información sobre los alumnos de un curso. Cada fila corresponde a un</mark> alumno y cada columna a una variable. 

Estructura del DataFrame: la cabecera contiene los **nombres de las columnas** (Nombre, Edad, Grado, Correo), la primera columna contiene los **nombres de las filas** (1–4) y cada fila corresponde a un alumno.

|   | Nombre | Edad | Grado | Correo |
|---|---|---|---|---|
| 1 | María | 18 | Economía | maria@gmail.com |
| 2 | Luis | 22 | Medicina | luis@yahoo.es |
| 3 | Carmen | 20 | Arquitectura | carmen@gmail.com |
| 4 | Antonio | 21 | Economía | antonio@gmail.com |

<mark>Creación de un DataFrame a partir de un diccionario</mark> de listas 

<mark>Para crear un DataFrame a partir de un diccionario cuyas claves son los nombres de las columnas y los valores son listas con los datos de las columnas se utiliza el método:</mark> 

- <mark>`DataFrame(data=diccionario, index=filas, columns=columnas, dtype=tipos)` : Devuelve un objeto del tipo DataFrame cuyas columnas son las listas contenidas en los valores del</mark> 

<mark>diccionario</mark> <mark>`diccionario` , los nombres de filas indicados en la lista</mark> <mark>`filas` , los nombres de columnas indicados en la lista</mark> <mark>`columnas` y los tipos indicados en la lista</mark> <mark>`tipos` . La lista</mark> <mark>`filas` tiene que tener el mismo tamaño que las listas del diccionario, mientras que las listas</mark> <mark>`columnas` y</mark> <mark>`tipos` tienen que tener el mismo tamaño que el diccionario. Si no se pasa la lista de filas se utilizan como nombres los enteros empezando en 0. Si no se pasa la lista de columnas se utilizan como nombres las claves del diccionario. Si no se pasa la lista de tipos, se infiere.</mark> 

<mark>Los valores asociados a las claves del diccionario deben</mark> ser listas del mismo tamaño. 

```
>>> import pandas as pd
>>> datos = {'nombre':['María', 'Luis', 'Carmen', 'Antonio'],
... 'edad':[18, 22, 20, 21],
... 'grado':['Economía', 'Medicina', 'Arquitectura', 'Economía'],
... 'correo':['maria@gmail.com', 'luis@yahoo.es', 'carmen@gmail.com',
'antonio@gmail.com']
... }
>>> df = pd.DataFrame(datos)
>>> print(df)
    nombre  edad         grado             correo
0    María    18      Economía    maria@gmail.com
1     Luis    22      Medicina      luis@yahoo.es
2   Carmen    20  Arquitectura   carmen@gmail.com
3  Antonio    21      Economía  antonio@gmail.com
```

Creación de un DataFrame a partir de una lista de listas 

<mark>Para crear un DataFrame a partir de una lista de listas con los datos de las columnas se utiliza el siguiente método:</mark> 

• <mark>`DataFrame(data=listas, index=filas, columns=columnas, dtype=tipos)` : Devuelve un objeto del tipo DataFrame cuyas columnas son los valores de las listas de la lista</mark> <mark>`listas` , los nombres de filas indicados en la lista</mark> <mark>`filas` , los nombres de columnas indicados en la lista</mark> <mark>`columnas` y los tipos indicados en la lista</mark> <mark>`tipos` . La lista</mark> <mark>`filas` , tiene que tener el mismo tamaño que la lista</mark> <mark>`listas` mientras que las listas</mark> <mark>`columnas` y</mark> <mark>`tipos` tienen que tener el mismo tamaño que las listas anidadas en</mark> <mark>`listas` . Si no se pasa la lista de filas o de columnas se utilizan enteros empezando en 0. Si no se pasa la lista de tipos, se infiere.</mark> 

<mark>Si las listas anidadas en</mark> <mark>`listas` no tienen el mismo</mark> tamaño, las listas menores se rellenan con valores <mark>`NaN` .</mark> 

```
>>> import pandas as pd
```

```
>>> df = pd.DataFrame([['María', 18], ['Luis', 22], ['Carmen', 20]],
columns=['Nombre', 'Edad'])
>>> print(df)
   Nombre   Edad
```

```
0   María     18
1    Luis     22
2  Carmen     20
```

Creación de un DataFrame a partir de una lista de diccionarios 

<mark>Para crear un DataFrame a partir de una lista de diccionarios con los datos de las filas, se utiliza el siguiente método:</mark> 

• <mark>`DataFrame(data=diccionarios, index=filas, columns=columnas, dtype=tipos)` : Devuelve un objeto del tipo DataFrame cuyas filas contienen los valores de los diccionarios de la lista</mark> <mark>`diccionarios` , los nombres de filas indicados en la lista</mark> <mark>`filas` , los nombres de columnas indicados en la lista</mark> <mark>`columnas` y los tipos indicados en la lista</mark> <mark>`tipos` . La lista</mark> <mark>`filas` tiene que tener el mismo tamaño que la lista</mark> <mark>`lista` . Si no se pasa la lista de filas se utilizan enteros empezando en 0. Si no se pasa la lista de columnas se utilizan las claves de los diccionarios. Si no se pasa la lista de tipos, se infiere.</mark> 

<mark>Si los diccionarios no tienen las mismas claves, las claves que no aparecen en el diccionario se rellenan con</mark> valores <mark>`NaN` .</mark> 

```
>>> import pandas as pd
>>> df = pd.DataFrame([{'Nombre':'María', 'Edad':18},
{'Nombre':'Luis', 'Edad':22}, {'Nombre':'Carmen'}])
>>> print(df)
0   María  18.0
1    Luis  22.0
2  Carmen   NaN
```

Creación de un DataFrame a partir de un array 

<mark>Para crear un DataFrame a partir de un array de NumPy se utiliza el siguiente método:</mark> 

- <mark>`DataFrame(data=array, index=filas, columns=columnas, dtype=tipo)` : Devuelde un</mark> 

<mark>objeto del tipo DataFrame cuyas filas y columnas son las del array</mark> <mark>`array` , los nombres de filas indicados en la lista</mark> <mark>`filas` , los nombres de columnas indicados en la lista</mark> <mark>`columnas` y el tipo indicado en</mark> <mark>`tipo` . La lista</mark> <mark>`filas` tiene que tener el mismo tamaño que el número de filas del array y la lista</mark> <mark>`columnas` el mismo tamaño que el número de columnas del array. Si no se pasa la lista de filas se utilizan enteros empezando en 0. Si no se pasa la lista de columnas se utilizan las claves de los diccionarios. Si no se pasa la lista de tipos, se infiere.</mark> 

```
>>> import pandas as pd
>>> df = pd.DataFrame(np.random.randn(4, 3), columns=['a', 'b', 'c'])
>>> print(df)
          a         b         c
0 -1.408238  0.644706  1.077434
1 -0.279264 -0.249229  1.019137
2 -0.805470 -0.629498  0.935066
3  0.236936 -0.431673 -0.177379
```

## Creación de un DataFrame a partir de un fichero CSV o Excel 

<mark>Dependiendo del tipo de fichero, existen distintas funciones para importar un DataFrame desde un fichero.</mark> 

• <mark>`read_csv(fichero.csv, sep=separador, header=n, index_col=m, na_values=no-validos, decimal=separador-decimal)` : Devuelve un objeto del tipo DataFrame con los datos del fichero CSV</mark> <mark>`fichero.csv` usando como separador de los datos la cadena</mark> <mark>`separador` . Como nombres de columnas se utiliza los valores de la fila</mark> <mark>`n` y como nombres de filas los valores de la columna</mark> <mark>`m` . Si no se indica</mark> <mark>`m` se utilizan como nombres de filas los enteros empezando en 0. Los valores incluídos en la lista</mark> <mark>`novalidos` se convierten en</mark> <mark>`NaN` . Para los datos numéricos se utiliza como separador de decimales el carácter indicado en</mark> <mark>`separador-decimal` .</mark> 

• read_excel(fichero.xlsx, sheet_name=hoja,

```python
header=n, index_col=m, na_values=no-validos,
decimal=separador-decimal) : Devuelve un objeto
```

del tipo DataFrame con los datos de la hoja de cálculo hoja del fichero Excel fichero.xlsx. Como nombres de columnas se utiliza los valores de la fila n y como nombres de filas los valores de la columna m. Si no se indica m se utilizan como nombres de filas los enteros empezando en 0. Los valores incluídos en la lista no-validos se convierten en NaN. Para los datos numéricos se utiliza como separador de decimales el carácter indicado en separador-

### <mark>`decimal` .</mark> 

```python
>>> import pandas as pd
>>> # Importación del fichero datos-colesteroles.csv
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesteroles.csv', sep=';', decimal=',')
>>> print(df.head())
                              nombre  edad sexo    peso    altura
```

colesterol 0       José Luis Martínez Izquierdo    18    H    85.0    1.79 182.0 1                     Rosa Díaz Díaz    32    M    65.0    1.73 232.0 2              Javier García Sánchez    24    H     NaN    1.81 191.0 3                Carmen López Pinzón    35    M    65.0    1.70 200.0 4               Marisa López Collado    46    M    51.0    1.58 148.0

## Exportación de ficheros 

<mark>También existen funciones para exportar un DataFrame a un fichero con diferentes formatos.</mark> 

- <mark>`df.to_csv(fichero.csv, sep=separador, columns=booleano, index=booleano)` : Exporta el DataFrame</mark> <mark>`df` al fichero</mark> <mark>`fichero.csv` en formato CSV usando como separador de los datos la cadena</mark> <mark>`separador` . Si se pasa</mark> <mark>`True` al parámetro</mark> <mark>`columns` se exporta también la fila con los nombres de columnas y si se pasa</mark> <mark>`True` al</mark> 

<mark>parámetro</mark> <mark>`index` se exporta también la columna con los nombres de las filas.</mark> 

• <mark>`df.to_excel(fichero.xlsx, sheet_name = hoja, columns=booleano, index=booleano)` : Exporta el DataFrame</mark> <mark>`df` a la hoja de cálculo</mark> <mark>`hoja` del fichero</mark> <mark>`fichero.xlsx` en formato Excel. Si se pasa</mark> <mark>`True` al parámetro</mark> <mark>`columns` se exporta también la fila con los nombres de columnas y si se pasa</mark> <mark>`True` al parámetro</mark> <mark>`index` se exporta también la columna con los nombres de las filas.</mark> 

## Atributos de un DataFrame 

<mark>Existen varias propiedades o métodos para ver las características de un DataFrame.</mark> 

- <mark>`df.info()` : Devuelve información (número de filas, número de columnas, índices, tipo de las columnas y memoria usado) sobre el DataFrame</mark> <mark>`df` .</mark> 

- <mark>`df.shape` : Devuelve una tupla con el número de filas y columnas del DataFrame</mark> <mark>`df` .</mark> 

- <mark>`df.size` : Devuelve el número de elementos del DataFrame.</mark> 

- <mark>`df.columns` : Devuelve una lista con los nombres de las columnas del DataFrame</mark> <mark>`df` .</mark> 

- <mark>`df.index` : Devuelve una lista con los nombres de las filas del DataFrame</mark> <mark>`df` .</mark> 

- <mark>`df.dtypes` : Devuelve una serie con los tipos de datos de las columnas del DataFrame</mark> <mark>`df` .</mark> 

- <mark>`df.head(n)` : Devuelve las</mark> <mark>`n` primeras filas del DataFrame</mark> <mark>`df` .</mark> 

- <mark>`df.tail(n)` : Devuelve las</mark> <mark>`n` últimas filas del DataFrame</mark> <mark>`df` .</mark> 

```
>>> import pandas as pd
```

```
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> df.info()
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 14 entries, 0 to 13
```

```
Data columns (total 6 columns):
 #   Column      Non-Null Count  Dtype
---  ------      --------------  -----
 0   nombre      14 non-null     object
 1   edad        14 non-null     int64
 2   sexo        14 non-null     object
 3   peso        13 non-null     float64
 4   altura      14 non-null     float64
 5   colesterol  13 non-null     float64
dtypes: float64(3), int64(1), object(2)
memory usage: 800.0+ bytes
>>> df.shape
(14, 6)
>>> df.size
84
>>> df.columns
Index(['nombre', 'edad', 'sexo', 'peso', 'altura', 'colesterol'],
dtype='object')
>>> df.index
RangeIndex(start=0, stop=14, step=1)
>>> df.dtypes
nombre         object
edad            int64
sexo           object
peso          float64
altura        float64
colesterol    float64
dtype: object
```

Renombrar los nombres de las filas y columnas 

<mark>Para cambiar el nombre de las filas y las columnas de un DataFrame se utiliza el siguiente método:</mark> 

• <mark>`df.rename(columns=columnas, index=filas)` : Devuelve el DataFrame que resulta de renombrar las columnas indicadas en las claves del diccionario</mark> <mark>`columnas` con sus valores y las filas indicadas en las claves del diccionario</mark> <mark>`filas` con sus valores en el DataFrame</mark> <mark>`df` .</mark> 

```
>>> import pandas as pd
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> print(df.loc[2, 'colesterol']
191
>>> print(df.rename(columns={'nombre':'nombre y apellidos',
'altura':'estatura'}, index={0:1000, 1:1001, 2:1002}))
                    nombre y apellidos  edad sexo    peso  estatura
colesterol
1000      José Luis Martínez Izquierdo    18    H    85.0      1.79
182.0
```

```
1001                    Rosa Díaz Díaz    32    M    65.0      1.73
232.0
1002             Javier García Sánchez    24    H     NaN      1.81
191.0
3                  Carmen López Pinzón    35    M    65.0      1.70
200.0
4                 Marisa López Collado    46    M    51.0      1.58
148.0
...
```

## Reindexar un DataFrame 

<mark>Para reordenar los índices de las filas y las columnas de un DataFrame, así como añadir o eliminar índices, se utiliza el siguiente método:</mark> 

- <mark>`df.reindex(index=filas, columns=columnas, fill`</mark> `_` <mark>`value=relleno)` : Devuelve el DataFrame que resulta de tomar del DataFrame</mark> <mark>`df` las filas con nombres en la lista</mark> <mark>`filas` y las columnas con nombres en la lista</mark> <mark>`columnas` . Si alguno de los nombres indicados en</mark> <mark>`filas` o</mark> <mark>`columnas` no existía en el DataFrame</mark> <mark>`df` , se crean filan o columnas nuevas rellenas con el valor</mark> <mark>`relleno` .</mark> 

```
>>> import pandas as pd
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> print(df.reindex(index=[4, 3, 1], columns=['nombre', 'tensión',
'colesterol']))
                  nombre  tensión  colesterol
4   Marisa López Collado      NaN       148.0
3    Carmen López Pinzón      NaN       200.0
1         Rosa Díaz Díaz      NaN       232.0
```

## Acceso a los elementos de un DataFrame 

<mark>El acceso a los datos de un DataFrame se puede hacer a través de posiciones o través de los nombres de las filas y</mark> columnas. 

## <mark>Accesos mediante posiciones</mark> 

- <mark>`df.iloc[i, j]` : Devuelve el elemento que se encuentra en la fila</mark> <mark>`i` y la columna</mark> <mark>`j` del</mark> 

<mark>DataFrame</mark> <mark>`df` . Pueden indicarse secuencias de índices para obtener partes del DataFrame.</mark> 

- <mark>`df.iloc[filas, columnas]` : Devuelve un DataFrame con los elementos de las filas de la lista</mark> <mark>`filas` y de las columnas de la lista</mark> <mark>`columnas` .</mark> 

- <mark>`df.iloc[i]` : Devuelve una serie con los elementos de la fila</mark> <mark>`i` del DataFrame</mark> <mark>`df` .</mark> 

```
>>> import pandas as pd
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> print(df.iloc[1, 3])
65
>>> print(df.iloc[1, :2])
nombre     Rosa Díaz Díaz
edad                   32
```

## Acceso a los elementos mediante nombres 

- <mark>`df.loc[fila, columna]` : Devuelve el elemento que se encuentra en la fila con nombre</mark> <mark>`fila` y la columna de con nombre</mark> <mark>`columna` del DataFrame</mark> <mark>`df` .</mark> 

<mark>`df.loc[filas, columnas]` : Devuelve un DataFrame con los elemento que se encuentra en las filas con los nombres de la lista</mark> <mark>`filas` y las columnas con los nombres de la lista</mark> <mark>`columnas` del DataFrame</mark> <mark>`df` .</mark> 

- <mark>`df[columna]` : Devuelve una serie con los elementos de la columna de nombre</mark> <mark>`columna` del DataFrame</mark> <mark>`df` .</mark> 

- <mark>`df.columna` : Devuelve una serie con los elementos de la columna de nombre</mark> <mark>`columna` del DataFrame</mark> <mark>`df` . Es similar al método anterior pero solo funciona cuando el nombre de la columna no tiene espacios en blanco.</mark> 

```
>>> import pandas as pd
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> print(df.loc[2, 'colesterol'])
191
>>> print(df.loc[:3, ('colesterol','peso')])
     colesterol    peso
1         232.0    65.0
2         191.0     NaN
```

```
3         200.0    65.0
>>> print(df['colesterol'])
0     182.0
1     232.0
2     191.0
3     200.0
...
```

Operaciones con las columnas de un DataFrame Añadir columnas a un DataFrame 

<mark>El procedimiento para añadir una nueva columna a un DataFrame es similar al de añadir un nuevo par aun diccionario, pero pasando los valores de la columna en una lista o serie.</mark> 

- <mark>`d[nombre] = lista` : Añade al DataFrame</mark> <mark>`df` una nueva columna con el nombre</mark> <mark>`nombre` y los valores de la lista</mark> <mark>`lista` . La lista debe tener el mismo tamaño que el número de filas de</mark> <mark>`df` .</mark> 

- <mark>`d[nombre] = serie` : Añade al DataFrame</mark> <mark>`df` una nueva columna con el nombre</mark> <mark>`nombre` y los valores de la serie</mark> <mark>`serie` . Si el tamaño de la serie es menor que el número de filas de</mark> <mark>`df` se rellena con</mark> <mark>valores</mark> <mark>`NaN` mientras que si es mayor se recorta.</mark>

```python
>>> import pandas as pd
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> df['diabetes'] = pd.Series([False, False, True, False, True])
>>> print(df)
                              nombre  edad sexo    peso  altura
colesterol diabetes
0       José Luis Martínez Izquierdo    18    H    85.0    1.79
182.0    False
1                     Rosa Díaz Díaz    32    M    65.0    1.73
232.0    False
2              Javier García Sánchez    24    H   NaN.0    1.81
191.0     True
3                Carmen López Pinzón    35    M    65.0    1.70
200.0    False
4               Marisa López Collado    46    M    51.0    1.58
148.0     True
5                  Antonio Ruiz Cruz    68    H    66.0    1.74
249.0      NaN
...
```

## Operaciones sobre columnas 

<mark>Puesto que los datos de una misma columna de un DataFrame son del mismo tipo, es fácil aplicar la misma</mark> operación a todos los elementos de la columna. 

```
>>> import pandas as pd
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> print(df['altura']*100)
0     179
1     173
2     181
...
>>> print(df['sexo']=='M')
0     False
1      True
2     False
...
```

Aplicar funciones a columnas 

<mark>Para aplicar funciones a todos los elementos de una columna se utiliza el siguiente método:</mark> 

- <mark>`df[columna].apply(f)` : Devuelve una serie con los valores que resulta de aplicar la función</mark> <mark>`f` a los elementos de la columna con nombre</mark> <mark>`columna` del DataFrame</mark> <mark>`df` .</mark> 

```
>>> import pandas as pd
>>> from math import log
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> print(df['altura'].apply(log))
0     0.582216
1     0.548121
2     0.593327
...
```

Convertir una columna al tipo <mark>`datetime`</mark> 

<mark>A menudo una columna contiene cadenas que representan fechas. Para convertir estas cadenas al tipo</mark> <mark>`datetime` se utiliza el siguiente método:</mark> 

- <mark>`to`</mark> `_` <mark>`datetime(columna, formato)` : Devuelve la serie que resulta de convertir las cadenas de la columna con el nombre</mark> <mark>`columna` en fechas del tipo</mark> <mark>`datetime` con el formado especificado en</mark> <mark>`formato` . ( Ver librería datetime)</mark> 

```
>>> import pandas as pd
>>> df = pd.DataFrame({'Name': ['María', 'Carlos', 'Carmen'],
'Nacimiento':['05-03-2000', '20-05-2001', '10-12-1999']})
>>> print(pd.to_datetime(df.Nacimiento, format = '%d-%m-%Y'))
0   2000-03-05
1   2001-05-20
2   1999-12-10
Name: Nacimiento, dtype: datetime64[ns]
```

## Resumen descriptivo de un DataFrame 

<mark>Al igual que para las series, los siguientes métodos permiten resumir la información de un DataFrame por columnas:</mark> 

- <mark>`df.count()` : Devuelve una serie número de elementos que no son nulos ni</mark> <mark>`NaN` en cada columna del DataFrame</mark> <mark>`df` .</mark> 

- <mark>`df.sum()` : Devuelve una serie con la suma de los datos de las columnas del DataFrame</mark> <mark>`df` cuando los datos son de un tipo numérico, o la concatenación de ellos cuando son del tipo cadena</mark> <mark>`str` .</mark> 

- <mark>`df.cumsum()` : Devuelve un DataFrame con la suma acumulada de los datos de las columnas del DataFrame</mark> <mark>`df` cuando los datos son de un tipo numérico.</mark> 

- <mark>`df.min()` : Devuelve una serie con los menores de los datos de las columnas del DataFrame</mark> <mark>`df` .</mark> 

- <mark>`df.max()` : Devuelve una serie con los mayores de los datos de las columnas del DataFrame</mark> <mark>`df` .</mark> 

- <mark>`df.mean()` : Devuelve una serie con las media de los datos de las columnas del DataFrame</mark> <mark>`df` cuando los datos son de un tipo numérico.</mark> 

- <mark>`df.std()` : Devuelve una serie con las desviaciones típicas de los datos de las columnas del</mark> 

<mark>DataFrame</mark> <mark>`df` cuando los datos son de un tipo numérico.</mark> 

• <mark>`df.describe(include = tipo)` : Devuelve un DataFrame con un resumen estadístico de las columnas del DataFrame</mark> <mark>`df` del tipo</mark> <mark>`tipo` . Para los datos numéricos (</mark> <mark>`number` ) se calcula la media, la desviación típica, el mínimo, el máximo y los cuartiles de las columnas numéricas. Para los datos no numéricos (</mark> <mark>`object` ) se calcula el número de valores, el número de valores distintos, la moda y su frecuencia. Si no se indica el tipo solo se consideran las columnas numéricas.</mark> 

```
>>> import pandas as pd
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> print(df.describe())
            edad        peso     altura  colesterol
count  14.000000   13.000000  14.000000   13.000000
mean   38.214286   70.923077   1.768571  220.230769
std    15.621379   16.126901   0.115016   39.847948
min    18.000000   51.000000   1.580000  148.000000
25%    24.750000   61.000000   1.705000  194.000000
50%    35.000000   65.000000   1.755000  210.000000
75%    49.750000   78.000000   1.840000  249.000000
max    68.000000  109.000000   1.980000  280.000000
>>> print(df.describe(include='object'))
                          nombre sexo
count                         14   14
unique                        14    2
top      Antonio Fernández Ocaña    H
freq                           1    8
```

## Eliminar columnas de un DataFrame 

<mark>Para eliminar columnas de un DataFrame se utilizan los siguientes métodos:</mark> 

- <mark>`del d[nombre]` : Elimina la columna con nombre</mark> <mark>`nombre` del DataFrame</mark> <mark>`df` .</mark> 

- <mark>`df.pop(nombre)` : Elimina la columna con nombre</mark> <mark>`nombre` del DataFrame</mark> <mark>`df` y la devuelve como una serie.</mark> 

```
>>> import pandas as pd
>>> df = pd.read_csv(
```

```
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> edad = df.pop('edad')
>>> print(df)
                              nombre    sexo  peso  altura
colesterol
0       José Luis Martínez Izquierdo     H    85.0    1.79
182.0
1                     Rosa Díaz Díaz     M    65.0    1.73
232.0
2              Javier García Sánchez     H
NaN    1.81         191.0
...
print(edad)
0     18
1     32
2     24
...
```

Operaciones con las filas de un DataFrame 

Añadir una fila a un DataFrame 

<mark>Para añadir una fila a un DataFrame se utiliza el siguiente método:</mark> 

- <mark>`df.append(serie, ignore`</mark> `_` <mark>`index=True)` : Devuelve el DataFrame que resulta de añadir una fila al DataFrame</mark> <mark>`df` con los valores de la serie</mark> <mark>`serie` . Los nombres del índice de la serie deben corresponderse con los nombres de las columnas de</mark> <mark>`df` . Si no se pasa el parámetro</mark> <mark>`ignore`</mark> `_` <mark>`index` entonces debe pasarse el parámetro</mark> <mark>`name` a la serie, donde su argumento será el nombre de la nueva fila.</mark> 

```
>>> import pandas as pd
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> df = df.append(pd.Series(['Carlos Rivas', 28, 'H', 89.0, 1.78,
245.0], index=['nombre','edad','sexo','peso','altura','colesterol']),
ignore_index=True)
>>> print(df.tail())
```

```
                              nombre  edad sexo    peso  altura
colesterol
10             Macarena Álvarez Luna    53    M    55.0    1.62
262.0
11        José María de la Guía Sanz    58    H    78.0    1.87
198.0
12   Miguel Angel Cuadrado Gutiérrez    27    H   109.0    1.98
210.0
```

```
13             Carolina Rubio Moreno    20    M    61.0    1.77
194.0
14                      Carlos Rivas    28    H    89.0    1.78
245.0
```

## Eliminar filas de un DataFrame 

<mark>Para eliminar filas de un DataFrame se utilizan el siguiente método:</mark> 

- <mark>`df.drop(filas)` : Devuelve el DataFrame que resulta de eliminar las filas con los nombres indicados en la lista</mark> <mark>`filas` del DataFrame</mark> <mark>`df` .</mark> 

```
>>> import pandas as pd
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> print(df.drop([1, 3]))
                              nombre  edad sexo   peso  altura
colesterol
0       José Luis Martínez Izquierdo    18    H   85.0    1.79
182.0
2              Javier García Sánchez    24    H    NaN    1.81
191.0
4               Marisa López Collado    46    M   51.0    1.58
148.0
...
```

## Filtrado de las filas de un DataFrame 

<mark>Una operación bastante común con un DataFrame es obtener las filas que cumplen una determinada condición.</mark> 

- <mark>`df[condicion]` : Devuelve un DataFrame con las filas del DataFrame</mark> <mark>`df` que se corresponden con el valor</mark> <mark>`True` de la lista</mark> 

<mark>booleana</mark> <mark>`condicion` .</mark> <mark>`condicion` debe ser una lista de valores booleanos de la misma longitud que el número de filas del DataFrame.</mark> 

```
>>> import pandas as pd
```

```
>>> df = pd.read_csv(
```

```
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
```

```
>>> print(df[(df['sexo']=='H') & (df['colesterol'] > 260)])
                     nombre  edad sexo    peso  altura    colesterol
6   Antonio Fernández Ocaña    51    H    62.0    1.72         276.0
9   Santiago Reillo Manzano    46    H    75.0    1.85         280.0
```

## Ordenar un DataFrame 

<mark>Para ordenar un DataFrame de acuerdo a los valores de una determinada columna se utilizan los siguientes métodos:</mark> 

- <mark>`df.sort`</mark> `_` <mark>`values(columna, ascending=booleano` ) : Devuelve el DataFrame que resulta de ordenar las filas del DataFrame</mark> <mark>`df` según los valores del la columna con nombre</mark> <mark>`columna` . Si argumento del parámetro</mark> <mark>`ascending` es</mark> <mark>`True` el orden es creciente y si es</mark> <mark>`False` decreciente.</mark> 

- <mark>`df.sort`</mark> `_` <mark>`index(ascending=booleano` ) : Devuelve el DataFrame que resulta de ordenar las filas del DataFrame</mark> <mark>`df` según los nombres de las filas. Si el argumento del parámetro</mark> <mark>`ascending` es</mark> <mark>`True` el orden es creciente y si es</mark> <mark>`False` decreciente.</mark> 

```
>>> import pandas as pd
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> print(df.sort_values('colesterol'))
                              nombre  edad sexo   peso  altura
colesterol
4               Marisa López Collado    46    M   51.0    1.58
148.0
0       José Luis Martínez Izquierdo    18    H   85.0    1.79
182.0
2              Javier García Sánchez    24    H    NaN    1.81
191.0
13             Carolina Rubio Moreno    20    M   61.0    1.77
194.0
...
```

## Eliminar las filas con dados desconocidos en un DataFrame 

<mark>Para eliminar las filas de un DataFrame que contienen datos desconocidos</mark> <mark>`NaN` o nulos</mark> <mark>`None` se utiliza el siguiente método:</mark> 

- <mark>`s.dropna(subset=columnas)` : Devuelve el DataFrame que resulta de eliminar las filas que contienen algún dato desconocido o nulo en las</mark> 

<mark>columnas de la lista</mark> <mark>`columna` del DataFrame</mark> <mark>`df` . Si no se pasa un argumento al parámetro</mark> <mark>`subset` se aplica a todas las columnas del DataFrame.</mark> 

```
>>> import pandas as pd
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> print(df.dropna())
                              nombre  edad sexo   peso  altura
colesterol
0       José Luis Martínez Izquierdo    18    H   85.0    1.79
182.0
1                     Rosa Díaz Díaz    32    M   65.0    1.73
232.0
3                Carmen López Pinzón    35    M   65.0    1.70
200.0
4               Marisa López Collado    46    M   51.0    1.58
148.0
...
```

## Agrupación de un DataFrame 

<mark>En muchas aplicaciones es útil agrupar los datos de un DataFrame de acuerdo a los valores de una o varias</mark> columnas (categorías), como por ejemplo el sexo o el país. 

División en grupos: el DataFrame original se divide según los valores de la columna `Sexo`.

DataFrame original:

| Carmen | Sexo | Edad |
|---|---|---:|
| Carmen | Mujer | 22 |
| Luis | Hombre | 18 |
| María | Mujer | 25 |
| Pedro | Hombre | 30 |

Grupo `Sexo = Hombre`:

| Nombre | Edad |
|---|---:|
| Luis | 18 |
| Pedro | 30 |

Grupo `Sexo = Mujer`:

| Nombre | Edad |
|---|---:|
| Carmen | 22 |
| María | 25 |

## Dividir un DataFrame en grupos 

<mark>Para dividir un DataFrame en grupos se utiliza el siguiente método:</mark> 

- <mark>`df.groupby(columnas).groups` : Devuelve un diccionario con cuyas claves son las tuplas que resultan de todas las combinaciones de los valores de las columnas con nombres en la lista</mark> <mark>`columnas` , y valores las listas de los nombres de las filas que contienen esos valores en las correspondientes columnas del DataFrame</mark> <mark>`df` .</mark> 

```
>>> import pandas as pd
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> print(df.groupby('sexo').groups)
{'H': Int64Index([0, 2, 5, 6, 8, 9, 11, 12], dtype='int64'), 'M':
Int64Index([1, 3, 4, 7, 10, 13], dtype='int64')}
>>> print(df.groupby(['sexo','edad']).groups)
{('H', 18): Int64Index([0], dtype='int64'), ('H', 24): Int64Index([2],
dtype='int64'), ('H', 27): Int64Index([12], dtype='int64'), ('H', 35):
Int64Index([8], dtype='int64'), ('H', 46): Int64Index([9],
dtype='int64'), ('H', 51): Int64Index([6], dtype='int64'), ('H', 58):
Int64Index([11], dtype='int64'), ('H', 68): Int64Index([5],
dtype='int64'), ('M', 20): Int64Index([13], dtype='int64'), ('M', 22):
Int64Index([7], dtype='int64'), ('M', 32): Int64Index([1],
dtype='int64'), ('M', 35): Int64Index([3], dtype='int64'), ('M', 46):
Int64Index([4], dtype='int64'), ('M', 53): Int64Index([10],
dtype='int64')}
```

### <mark>Para obtener un grupo concreto se utiliza el siguiente método:</mark> 

• <mark>`df.groupby(columnas).get`</mark> `_` <mark>`group(valores)` : Devuelve un DataFrame con las filas del DataFrame</mark> <mark>`df` que cumplen que las columnas de la lista</mark> <mark>`columnas` presentan los valores de la tupla</mark> <mark>`valores` . La lista</mark> <mark>`columnas` y la tupla</mark> <mark>`valores` deben tener el mismo tamaño.</mark> 

```
>>> import pandas as pd
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> print(df.groupby('sexo').get_group('M'))
                    nombre  edad sexo    peso   altura    colesterol
1           Rosa Díaz Díaz    32    M    65.0     1.73         232.0
3      Carmen López Pinzón    35    M    65.0     1.70         200.0
4     Marisa López Collado    46    M    51.0     1.58         148.0
7    Pilar Martín González    22    M    60.0     1.66           NaN
```

```
10   Macarena Álvarez Luna    53    M    55.0     1.62         262.0
13   Carolina Rubio Moreno    20    M    61.0     1.77         194.0
```

Aplicar una función de agregación por grupos 

<mark>Una vez dividido el DataFame en grupos, es posible aplicar funciones de agregación a cada grupo mediante el siguiente método:</mark> 

- <mark>`df.groupby(columnas).agg(funciones)` : Devuelve un DataFrame con el resultado de aplicar las funciones de agregación de la lista</mark> <mark>`funciones` a cada uno de los DataFrames que resultan de dividir el DataFrame según las columnas de la lista</mark> <mark>`columnas` .</mark> 

<mark>Una función de agregación toma como argumento una lista y devuelve una único valor. Algunas de las funciones de agregación más comunes son:</mark> 

- <mark>`np.min` : Devuelve el mínimo de una lista de valores.</mark> 

- <mark>`np.max` : Devuelve el máximo de una lista de valores.</mark> 

- <mark>`np.count`</mark> `_` <mark>`nonzero` : Devuelve el número de valores no nulos de una lista de valores.</mark> 

- <mark>`np.sum` : Devuelve la suma de una lista de valores.</mark> 

- <mark>`np.mean` : Devuelve la media de una lista de valores.</mark> 

- <mark>`np.std` : Devuelve la desviación típica de una lista de valores.</mark> 

```
>>> import pandas as pd
>>> df = pd.read_csv(
'https://raw.githubusercontent.com/asalber/manual-
python/master/datos/colesterol.csv')
>>> print(df.groupby('sexo').agg(np.mean))
           edad       peso    altura  colesterol
sexo
H     40.875000  80.714286  1.837500     228.375
M     34.666667  59.500000  1.676667     207.200
```

Reestructurar un DataFrame 

<mark>A menudo la disposición de los datos en un DataFrame no es la adecuada para su tratamiento y es necesario reestructurar el DataFrame. Los datos que contiene un</mark> 

### <mark>DataFrame pueden organizarse en dos formatos: ancho y</mark> largo. 

Formato ancho:

| Nombre | Economía | Matemáticas | Programación |
|---|---:|---:|---:|
| Carmen | 5.0 | 3.5 | 9.0 |
| Luis | 6.5 | 7.0 | 4.0 |
| María | 8.0 | 8.5 | 6.5 |

Formato largo:

| Nombre | Asignatura | Nota |
|---|---|---:|
| Carmen | Economía | 5.0 |
| Luis | Economía | 6.5 |
| María | Economía | 8.0 |
| Carmen | Matemáticas | 3.5 |
| Luis | Matemáticas | 7.0 |
| María | Matemáticas | 8.5 |
| Carmen | Programación | 9.0 |
| Luis | Programación | 4.0 |
| María | Programación | 6.5 |

## Convertir un DataFrame a formato largo 

<mark>Para convertir un DataFrame de formato ancho a formato largo (columnas a filas) se utiliza el siguiente método:</mark> 

- <mark>`df.melt(id_vars=id-columnas, value_vars=columnas, var_name=nombre-columnas, var`</mark> `_` <mark>`value=nombre-valores)` : Devuelve el</mark> 

<mark>DataFrame que resulta de convertir el DataFrame</mark> <mark>`df` de formato ancho a formato largo. Todas las columnas de lista</mark> <mark>`columnas` se reestructuran en dos nuevas columnas con nombres</mark> <mark>`nombrecolumnas` y</mark> <mark>`nombre-valores` que contienen los nombres de las columnas originales y sus valores, respectivamente. Las columnas en la lista</mark> <mark>`idcolumnas` se mantienen sin reestructurar. Si no se pasa la lista</mark> <mark>`columnas` entonces se reestructuran todas las columnas excepto las columnas de la lista</mark> <mark>`idcolumnas` .</mark> 

```
>>> import pandas as pd
>>> datos = {'nombre':['María', 'Luis', 'Carmen'],
... 'edad':[18, 22, 20],
... 'Matemáticas':[8.5, 7, 3.5],
... 'Economía':[8, 6.5, 5],
... 'Programación':[6.5, 4, 9]}
>>> df = pd.DataFrame(datos)
```

```
>>> df1 = df.melt(id_vars=['nombre', 'edad'], var_name='asignatura',
value_name='nota')
>>> print(df1)
   nombre  edad    asignatura  nota
0   María    18   Matemáticas   8.5
1    Luis    22   Matemáticas   7.0
2  Carmen    20   Matemáticas   3.5
3   María    18      Economía   8.0
4    Luis    22      Economía   6.5
5  Carmen    20      Economía   5.0
6   María    18  Programación   6.5
7    Luis    22  Programación   4.0
8  Carmen    20  Programación   9.0
```

Convertir un DataFrame a formato ancho 

<mark>Para convertir un DataFrame de formato largo a formato ancho (filas a columnas) se utiliza el siguiente método:</mark> 

• <mark>`df.pivot(index=filas, columns=columna, values=valores)` : Devuelve el DataFrame que resulta de convertir el DataFrame</mark> <mark>`df` de formato largo a formato ancho. Se crean tantas columnas nuevas como valores distintos haya en la columna</mark> <mark>`columna` . Los nombres de estas nuevas columnas son los valores de la columna</mark> <mark>`columna` mientras que sus valores se toman de la columna</mark> <mark>`valores` . Los nombres del índice del nuevo DataFrame se toman de los valores de la columna</mark> <mark>`filas` .</mark> 

```
# Continuación del código anterior
>>> print(df1.pivot(index='nombre', columns='asignatura',
values='nota'))
asignatura  Economía  Matemáticas  Programación
nombre
Carmen           5.0          3.5           9.0
Luis             6.5          7.0           4.0
María            8.0          8.5           6.5
```

