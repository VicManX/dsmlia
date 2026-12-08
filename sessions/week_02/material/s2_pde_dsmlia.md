# Sesión 02 — PDE en Data Science, Machine Learning e IA

> Transcripción de `S2_PDE_DSMLIA.pdf` (Ing. Jorge Rodríguez). Los diagramas se redibujaron en Mermaid y las salidas de código se pasaron a texto; solo se conservan como imagen las diapositivas cuyo contenido es gráfico (diapositivas 22, 23 y 34).

## Diapositiva 1

**“PDE en Data Science, Machine Learning e Inteligencia Artificial Ing. Jorge Rodríguez**

## Diapositiva 2

**OBJETIVO**

**Contenido de la SESIÓN**

El objetivo principal del curso Análisis Exploratorio de Datos es capacitar a los estudiantes para que puedan utilizar librerías de Python que les permitan analizar los datos de forma univariada, bivariada y multivariada. 

**TEMA DE LA SESIÓN: ANÁLISIS EXPLORATORIO DE DATOS** 

1. Introducción a Python. 

2. Análisis Exploratorio de Datos (EDA)

## Diapositiva 3

**TEMA 1**

**Introducción a Python**

## Diapositiva 4

**Conceptos de Python**

Python fue creado por el informático Guido van Rossum.

Es un lenguaje de programación orientado a objetos, con una semántica dinámica integrada para el **desarrollo web y aplicaciones informáticas.**

Python es **fácil de aprender**, ya que requiere una **sintaxis única** que se entra en la legibilidad. Siendo así el más usado por los desarrolladores que otros lenguajes.

*UNO DE SUS BENEFICIOS MÁS IMPORTANTES:*

Tanto la librería estándar como el intérprete están **disponibles gratuitamente**, es una opción multiplataforma sin altos costos de desarrollo.

**VERSIONES DE PYTHON**

Haciendo un breve repaso sobre las **versiones más importantes de Python**. Se tiene en cuenta las siguientes versiones:

**VERSIONES MÁS IMPORTANTES**

- **Versión 0.9.0:** Es la primera versión pública, lanzada en el año 1991.
- **Versión 2:** Se trata de una de las **versiones más extendidas** de Python, utilizada **hasta 2019**. Fue la versión con más paquetes disponibles.
- **Versión 3:** Es la **actual versión** grande de Python, versión en la que **se encuentran funcionando** la mayor parte de **distribuciones de software.**

## Diapositiva 5

**¿Por qué Python para Data Science?**

- **Facilidad de Aprendizaje:** Python es ideal para principiantes debido a su sintaxis intuitiva y su curva de aprendizaje gradual.
- **Comunidad y Recursos:** Cuenta con una amplia comunidad de desarrolladores y una vasta cantidad de recursos educativos.
- **Versatilidad:** Se utiliza en diversas áreas, desde el desarrollo web y la ciencia de datos.
- **Demanda:** La búsqueda de profesional de ingeniería con capacidades en Python se hace cada vez más frecuente.

## Diapositiva 6

**Usos de Python en Data Science**

- **Manipulación de Datos:** Numpy, Pandas, Polars.
- **Visualización de Datos:** Matplotlib, Seaborn, Plotly.
- **Web Scraping:** Beautiful Soup, Selenium, Scrapy.
- **Análisis de Series Temporales:** Kats, Darts, TSFresh.
- **Procesamiento de Lenguaje Natural:** TextBlob, NLTK, Bert.
- **Análisis Estadístico:** Statsmodels, Scipy, Pingouin.

**PYTHON LIBRARIES AND FRAMEWORKS**

- **MACHINE LEARNING:** Numpy, TensorFlow, Theano, Pandas, PyTorch, Keras, Scikit-Learn, Matplotlib, Scipy, Seaborn.
- **WEB DEVELOPMENT:** Django, Flask, Bottle, CherryPy, Pyramid, Web2Py, TurboGears, CubicWeb, Dash, Falcon.
- **AUTOMATION TESTING:** Pyunit, Behave, Splinter, Robot, Pytest.
- **IMAGE PROCESSING:** OpenCV, Mahotas, Pgmagick, SimpleITK, Scikit-Image.
- **GAME DEVELOPMENT:** Panda3D, PyGame, PyOpenGL, PyGlet, Arcade.
- **WEB SCRAPPING:** lxml, Requests, Selenium, Scrapy, Beautiful Soup.

## Diapositiva 7

**Elementos fundamentales de Python**

- **Palabras clave (keywords):** Son palabras reservadas con un significado específico en el lenguaje, como if, else, for, while, def, etc. No pueden ser utilizadas como nombres de variables o funciones. 

- **Identificadores:** Son nombres que se asignan a variables, funciones, clases, etc. Deben comenzar con una letra o un guion bajo (_) y pueden contener letras, números y guiones bajos. 

- **Literales:** Representan valores directos en el código, como números (enteros, flotantes), cadenas de texto (entre comillas simples o dobles), valores booleanos (True, False) y otros tipos de datos. 

- **Operadores:** Se utilizan para realizar operaciones matemáticas, lógicas y de comparación. Por ejemplo, +, -, *, /, ==, !=, >, &lt;. 

- **Expresiones:** Combinan variables, literales, operadores y llamadas a funciones para producir un valor. 

- **Instrucciones:** Son las unidades básicas de código que realizan una tarea específica. Pueden ser asignaciones, llamadas a funciones, condicionales, bucles, etc. 

- **Comentarios:** Se utilizan para explicar el código y mejorar su legibilidad. Se inician con el símbolo #.

## Diapositiva 8

**Características principales de Python**

- **Sintaxis clara y legible:** La sintaxis de Python se asemeja al lenguaje natural, lo que facilita su aprendizaje y comprensión. 

- **Tipado dinámico:** No es necesario declarar el tipo de dato de una variable antes de usarla, Python lo infiere automáticamente. 

- **Orientado a objetos:** Permite modelar el mundo real en términos de objetos con atributos y métodos. 

- **Interpretado:** El código se ejecuta línea por línea, lo que facilita la depuración. 

- **Alto nivel:** Se enfoca en la lógica del programa, abstraiendo los detalles de bajo nivel. 

- **Multiplataforma:** Puede ejecutarse en diferentes sistemas operativos (Windows, Linux, macOS). 

- **Amplia biblioteca estándar:** Incluye módulos para realizar una gran variedad de tareas, como trabajar con archivos, redes, bases de datos, etc. 

- **Gran comunidad:** Cuenta con una comunidad activa de desarrolladores que contribuyen al lenguaje y crean nuevas librerías.

## Diapositiva 9

**Interfaz para trabajar con Python**

Google Colaboratory, PyCharm, Visual Studio Code, Sublime Text, Vim, GNU Emacs, Zeppelin, Spyder, Atom, Jupyter, Eclipse, IntelliJ IDEA, Notepad++.

## Diapositiva 10

**IDE para programar en Python**

**VS Code**

**Sublime Text**

## Diapositiva 11

**Notebook para programar en Python**

**Jupyter Notebook**

**Google Colab**

## Diapositiva 12

**Tipos de datos básicos con Python**

**Tipos de datos**

A continuación, se muestran los distintos tipos de datos que podemos encontrar en Python, sin incluir aquellos que proveen paquetes externos: 

**AMPLIAR CONOCIMIENTOS**

- <u>Basic Data Types in Python</u> 

- <u>Variables in Python</u> 

- <u>Immutability in Python</u>

**Tipos de datos en Python**

| Nombre | Tipo | Ejemplos |
|---|---|---|
| Booleano | bool | `True, False` |
| Entero | int | `21, 34500, 34_500` |
| Flotante | float | `3.14, 1.5e3` |
| Complejo | complex | `2j, 3 + 5j` |
| Cadena | str | `'tfn', '''tenerife - islas canarias'''` |
| Tupla | tuple | `(1, 3, 5)` |
| Lista | list | `['Chrome', 'Firefox']` |
| Conjunto | set | `set([2, 4, 6])` |
| Diccionario | dict | `{'Chrome': 'v79' , 'Firefox': 'v71'}` |

## Diapositiva 13

**Operadores Relacionales**

Los operadores relacionales que podemos utilizar en Python son: 

|**OPERADOR**|**DEFINICIÓN**|**EJEMPLO**<br>**PYTHON**|**RESULTADO**<br>**PYTHON**|
|---|---|---|---|
|**>**|El elemento de la izquierda es mayor al de la<br>derecha|10>5|True|
|**<**|El elemento de la izquierda es menor al<br>de la derecha|10<5|False|
|**==**|El elemento de la izquierda es igual al de la<br>derecha|10==5|False|
|**>=**|El elemento de la izquierda es mayor o igual<br>al de la derecha|10>=5|True|
|**<=**|El elemento de la izquierda es menor o igual<br>al de la derecha|10<=5|False|
|**!=**|El elemento de la izquierda es diferente al de la<br>derecha|10!=5|True|

## Diapositiva 14

**Operadores Lógicos**

Los operadores lógicos se utilizan para comparar declaraciones condicionales en Python. **Dependiendo de los resultados de cada condición estos devolverán los valores booleanos** ( **True** o **False** ). 

|**OPERADOR**|**DEFINICIÓN**|**EJEMPLO**<br>**PYTHON**|
|---|---|---|
|**and**|Evalúa si la condición del lado izquierdo y la del<br>lado derecho se cumplen|a and b|
|**or**|Evalúa si la condición del lado izquierdo o la del lado<br>derecho se cumplen|a or b|
|**not**|Devuelve el valor opuesto de la condición<br>evaluada|not a|

```python
#Evaluar si se cumplen que a sea menor que b; y que a sea diferente de b
(a < b) and (a != b)
```

```text
[1] True
```

## Diapositiva 15

**Keywords en Python**

Las **keywords** (palabras clave) no son más que **nombres especiales que ya están presentes en Python** . Podemos  usar estas palabras clave para funciones específicas mientras escribimos un programa. 

**KEYWORDS IN PYTHON PROGRAMMING LANGUAGE**

| | | | | |
|---|---|---|---|---|
|False|await|else|import|pass|
|None|break|except|in|raise|
|True|class|finally|is|return|
|and|continue|for|lambda|try|
|as|def|from|nonlocal|while|
|assert|del|global|not|with|
|async|elif|if|or|yield|

## Diapositiva 16

**Variables en Python**

**Variables**

Las **variables** son fundamentales ya que permiten definir **nombres** para los **valores** que tenemos en memoria y que vamos a usar en nuestro programa. 

```python
nombre = valor
```

*Uso de un nombre de variable*

**Reglas para nombrar variables**

En Python existen una serie de reglas para los nombres de variables: 

1. Sólo pueden **contener los siguientes caracteres** : 

   - Letras minúsculas. 

   - Letras mayúsculas. 

   - Dígitos. 

   - Guiones bajos (_). 

2. Deben **empezar con una letra o un guión bajo** , nunca con un dígito. 

3. No pueden ser una **palabra reservada** del lenguaje («keywords»). 

**Ejemplos de nombres de variables**

Veamos a continuación una tabla con nombres de variables: 

| Válido | Inválido | Razón |
|---|---|---|
| `a` | `3` | Empieza por un dígito |
| `a3` | `3a` | Empieza por un dígito |
| `a_b_c___95` | `another-name` | Contiene un carácter no permitido |
| `_abc` | `with` | Es una palabra reservada del lenguaje |
| `_3a` | `3_a` | Empieza por un dígito |

**Asignación**

En Python se usa el símbolo = para **asignar** un valor a una variable: 

```python
nombre = valor   # el valor (derecha) se asigna al nombre (izquierda)
```

*Asignación de valor a nombre de variable*

## Diapositiva 17

**Operadores aritméticos en Python**

Dentro de Python podemos aplicar **operaciones aritméticas** , las cuales **se utilizan entre dos valores o variables** . Estas se pueden realizar a través de los siguientes comandos: 

|**OPERADOR**|**SIGNIFICADO**|**EJEMPLO**|**RESULTADO**|
|---|---|---|---|
|**+**|Adición|5+3|8|
|**-**|Sustracción|5-3|2|
|**\***|Multiplicación|5\*3|15|
|**/**|División|5/3|1.667|
|**//**|División Entera|5//3|1|
|**%**|Residuo|5%3|2|
|**\*\***|Potenciación|5\*\*3|125|

## Diapositiva 18

**Instalación de librerías**

**Objetivo:** Ampliar las capacidades de Python integrando librerías externas. 

**Uso de pip en Python**

- pip es el gestor de paquetes de Python. 

- Sintaxis para instalar una librería: 

```bash
pip install nombre_libreria
```

Los **módulos** son simplemente ficheros de texto que contienen código Python y representan unidades con las que _evitar la repetición_ y _favorecer la reutilización_ . 

Los módulos pueden agruparse en carpetas denominadas **paquetes** mientras que estas carpetas, a su vez, pueden dar lugar a **librerías** .

```mermaid
flowchart TB
    subgraph LIB["Librería (p. ej. stdlib)"]
        subgraph PAQ["Paquete (p. ej. urllib)"]
            M1["Módulo: request"]
            M2["Módulo: response"]
            M3["Módulo: parse"]
            M4["Módulo: error"]
            M5["Módulo: robotparser"]
        end
    end
```

| `import os` | vs | `from os import *` |
|---|---|---|
| Importa el módulo completo como una "caja de herramientas" (se accede con `os.funcion`) | | Trae todas las herramientas sueltas al espacio de nombres actual |

## Diapositiva 19

**ESTRUCTURAS DE CONTROL**

Las **estructuras de control** permiten modificar el flujo de la ejecución de un conjunto de instrucciones. Se pueden distinguir tres tipos básicos de control de flujo: 

**Control secuencial**

```mermaid
flowchart TB
    S0(("Inicio")) --> S1["Instrucción 1<br>Instrucción 2<br>…<br>Instrucción N"]
```

**Control de selección**

```mermaid
flowchart TB
    C{"Condición"} -- Falso --> A["Instrucción 1A<br>Instrucción 2A<br>…<br>Instrucción NA"]
    C -- Verdadero --> B["Instrucción 1B<br>Instrucción 2B<br>…<br>Instrucción NB"]
```

**Control de repetición**

```mermaid
flowchart TB
    C{"Condición"} -- Verdadero --> A["Instrucción 1A<br>Instrucción 2A<br>…<br>Instrucción NA"]
    A --> C
    C -- Falso --> B["Instrucción 1B<br>Instrucción 2B<br>…<br>Instrucción NB"]
```

## Diapositiva 20

**COLECCIONES DE DATOS EN PYTHON**

Las **colecciones de datos** son objetos de Python que permiten guardar  varios  valores,  strings, números u otros objetos propiamente.

```mermaid
flowchart LR
    T[("Python Data Types")]
    T --> S["Strings"] --> s1["'python', &quot;python&quot;"]
    T --> N["Numbers"] --> n1["10<br>10.5<br>10+5j"]
    subgraph COL["Colecciones de datos"]
        L["Lists"] --> l1["['python', 'website']"]
        TU["Tuples"] --> t1["('python', 'website')"]
        D["Dictionary"] --> d1["{'name':'python', 'number':1}"]
        SE["Sets"] --> se1["{1,2,3}"]
    end
    T --> L
    T --> TU
    T --> D
    T --> SE
    T --> B["Boolean"] --> b1["0,1,True,False"]
```

## Diapositiva 21

**Librería Pandas y NumPy en PYTHON**

**Definición de las librerías**

- **Pandas** es una librería para el análisis de datos que cuenta con las estructuras de datos que necesitamos para limpiar los datos en bruto y que sean aptos para el análisis (por ejemplo, tablas), se ha convertido en una librería muy importante para procesar datos a alto nivel en Python (es decir, estadísticas ).
- **NumPy** es un paquete de Python que significa “Numerical Python”, es la librería principal para la informática científica, proporciona potentes estructuras de datos, implementando matrices y matrices multidimensionales. Estas estructuras de datos garantizan cálculos eficientes con matrices.

**Instalación e importación de Pandas y NumPy**

```
$ pip install pandas
$ pip install numpy
```

```python
import pandas as pd
import numpy as np
```

**Numpy Arrays to Pandas Dataframe**

**Ejemplo de uso**

```python
data = np.array([['','Col1','Col2'], ['Fila1',11,22], ['Fila2',33,44]])
print(pd.DataFrame(data = data[1:,1:], index = data[1:,0], columns = data[0,1:]))
```

```
      Col1 Col2
Fila1   11   22
Fila2   33   44
```

## Diapositiva 22

<img src="../figures/s2_pde_dsmlia/slide_22.jpg" width="720" alt="Diapositiva 22">

**MATPLOTLIB**

**Matplotlib** es una librería de Python extremadamente versátil y popular para crear todo tipo de visualizaciones de datos. Desde simples gráficos de línea hasta complejos diagramas 3D, Matplotlib te ofrece un gran control sobre la apariencia y el contenido de tus gráficos. 

**¿Por qué usar Matplotlib?**

- **Flexibilidad:** Personaliza cada aspecto de tus gráficos: colores, estilos de línea, etiquetas, leyendas, etc. 

- **Amplia variedad:** Crea gráficos de línea, dispersión, barras, histogramas, pie charts, y muchos más. 

- **Integración:** Funciona muy bien con otras librerías como NumPy y Pandas para el análisis de datos. 

- **Plataformas:** Genera gráficos estáticos, interactivos y hasta para publicación.

## Diapositiva 23

<img src="../figures/s2_pde_dsmlia/slide_23.jpg" width="720" alt="Diapositiva 23">

**SEABORN**

**Seaborn** es un módulo para hacer **gráficos estadísticos en Python** . Se basa en matplotlib y   se   integra   estrechamente   con   las estructuras de datos de pandas . 

Nos  ayudará  a  explorar  y  comprender  sus datos. Sus funciones de trazado operan en marcos de datos y matrices que contienen conjuntos  de  datos  completos  y  realizan internamente  el  mapeo  semántico  y  la agregación   estadística   necesarios   para producir gráficos informativos. 

**Posee  una  API  declarativa  orientada  a conjuntos de datos** le permite concentrarse en lo que significan los diferentes elementos de sus gráficos, en lugar de los detalles de cómo dibujarlos. 

Además, posee distintos **conjuntos de datos de prueba** a los que podemos acceder.

## Diapositiva 24

**_BREAK TIME_** Tomémonos un descanso de 15 mins.

## Diapositiva 25

**TEMA 2**

**Análisis Exploratorio de Datos**

## Diapositiva 26

**Análisis Exploratorio de Datos (EDA)**

El EDA se refiere al proceso crítico de realizar investigaciones iniciales sobre los datos para descubrir patrones, detectar anomalías, probar hipótesis y verificar suposiciones con la ayuda de estadísticas resumidas representaciones gráficas.

```mermaid
flowchart LR
    L[("Load Data")] --> S1["Step 1:<br>Distinguish Attributes"]
    S1 --> S2["Step 2:<br>Univariate Analysis"]
    S2 --> S3["Step 3:<br>Bi-/Multivariate Analysis"]
    S3 --> S4["Step 4:<br>Detect Aberrant and Missing Values"]
    S4 --> S5["Step 5:<br>Detect Outliers"]
    S5 --> S6["Step 6:<br>Feature Engineering"]
    S6 --> I["Show Business Insights"]
```

## Diapositiva 27

**ANÁLISIS EXPLORATORIO DE DATOS (AED)**

**1 ¿QUÉ ES?**

Conjunto de **técnicas estadísticas** dirigidas a explorar, describir y resumir la información que contienen los datos, maximizando su comprensión.

**Gracias a ello puedes:**

- Realizar un análisis descriptivo
- Identificar posibles errores
- Revelar la presencia de datos atípicos
- Comprobar la relación entre las variables

## Diapositiva 28

**ANÁLISIS EXPLORATORIO DE DATOS (AED)**

**¿POR QUÉ ES IMPORTANTE?**

- Las técnicas estadísticas de **análisis de datos y el machine learning** presuponen el cumplimiento de unas condiciones previas para garantizar la **objetividad e interoperabilidad** de los datos.
- El **AED** es esencial para garantizar que los resultados de cualquier análisis estadístico sean **consistentes y veraces**.
- Además, permite comprender exhaustivamente los **datos** antes de analizarlos, caracterizar sus **atributos** principales y descubrir las **interrelaciones entre variables**.

## Diapositiva 29

**2 ¿CUÁLES SON LOS PASOS A SEGUIR?**

*Fuente: se han tomado como referencia dos libros:*

- R for Data Science de Wickman y Grolemund (2017)
- Python Data Science Handbook" de Jake VanderPlas (segunda edición 2023)

```mermaid
flowchart LR
    DB["DATOS BRUTOS"] --> P1
    subgraph AED["ANÁLISIS EXPLORATORIO DE DATOS (AED)"]
        direction LR
        P1["1. Análisis descriptivo"] --> P2["2. Ajuste de tipos de variables"]
        P2 --> P3["3. Detección y tratamiento de datos ausentes"]
        P3 --> P4["4. Identificación de datos atípicos"]
        P4 --> P5["5. Correlación de variables"]
    end
    P5 --> C["CONCLUSIONES"]
```

## Diapositiva 30

**ANÁLISIS EXPLORATORIO DE DATOS (AED)**

**1 ANÁLISIS DESCRIPTIVO**

- **¿Qué es?** Síntesis de la información que proporciona el conjunto de datos, extrayendo sus características más representativas.
- **¿Por qué es necesario?** Permite conocer los tipos de datos, descubrir patrones y preparar los datos para futuros análisis.
- **Tratamiento:** Aplicar funciones de estadística descriptiva para explorar la estructura del conjunto de datos, examinar los datos y las variables que presenta.

**2 RE-AJUSTE DE LOS TIPOS DE VARIABLES**

- **¿Qué es?** Verificar que las variables se han almacenado con el tipo de valor correspondiente.
- **¿Por qué es necesario?** Una mala codificación de las variables puede influir negativamente en la agrupación de los datos o los resultados de los análisis.
- **Tratamiento:** Aplicar la codificación apropiada para cada una de las variables.

## Diapositiva 31

**ANÁLISIS EXPLORATORIO DE DATOS (AED)**

**3 DETECCIÓN Y TRATAMIENTO DE DATOS AUSENTES**

- **¿Qué es?** Identificar la falta de algunos de los datos en la variable.
- **¿Por qué es necesario?** Los datos ausentes pueden generar problemas a la hora de aplicar técnicas de machine learning, elaborar modelos predictivos, realizar análisis estadísticos o generar representaciones gráficas.
- **Tratamiento:** Existen varias maneras de tratar los valores ausentes, como por ejemplo sustituirlos por la media o la mediana, o completar los valores faltantes con el valor anterior o posterior de la columna.

**4 DETECCIÓN Y TRATAMIENTO DE DATOS ATÍPICOS**

- **¿Qué es?** Identificar datos con valores significativamente distintos a los que presenta la variable.
- **¿Por qué es necesario su tratamiento?** Pueden modificar los resultados y restar potencia a los análisis estadísticos o técnicas de machine learning aplicadas.
- **Tratamiento:** Disminuir su influencia en análisis posteriores o, en casos muy extremos, eliminarlos del conjunto de datos.

## Diapositiva 32

**ANÁLISIS EXPLORATORIO DE DATOS (AED)**

**5 ANÁLISIS DE CORRELACIÓN DE VARIABLES**

- **¿Qué es?** Analizar la relación entre dos o más variables.
- **¿Por qué es necesario?** Entre otras razones, para descartar posibles variables que aporten información redundante en el conjunto de datos, ocasionando ruido en los análisis.
- **Tratamiento:** Calcular los coeficientes de correlación para las variables para detectar coeficientes cercanos a 1 ó -1.

## Diapositiva 33

**3 TENDENCIA EMERGENTE — ANÁLISIS EXPLORATORIO DE DATOS AUTOMATIZADO**

Actualmente existen bibliotecas que ofrecen soluciones eficientes para **generar informes y visualizaciones de AED de manera automática.**

*Ejemplo:* YData Profiling.

No obstante, el AED automatizado tiene **limitaciones**. El científico de datos debe interpretar los resultados con criterio y conocimiento del contexto.

**VENTAJAS**

- EFICIENCIA Y RAPIDEZ.
- VISIÓN GENERAL COMPLETA.
- DETECCIÓN TEMPRANA DE PROBLEMAS.

## Diapositiva 34

<img src="../figures/s2_pde_dsmlia/slide_34.jpg" width="720" alt="Diapositiva 34">

**Contexto y la problemática del taller**

Captura del portal **Datos Abiertos de Castilla y León** (Junta de Castilla y León): conjunto de datos **CALIDAD DEL AIRE (POR DÍAS)**. Publicación en JCYL.ES del conjunto de datos — inicio de la publicación: 27 de marzo de 2012. Responsable del contenido: Dirección General de Infraestructuras y Sostenibilidad Ambiental - Consejería de Medio Ambiente, Vivienda y Ordenación del Territorio.

## Diapositiva 35

**Contexto y la problemática del taller**

*Machine Learning with the Titanic Dataset*

El hundimiento del Titanic es uno de los naufragios más infames de la historia.

El 15 de abril de 1912, durante su viaje inaugural, el RMS Titanic, considerado por muchos como un buque “insumergible”, se hundió tras chocar con un iceberg. Desafortunadamente, no había suficientes botes salvavidas para todos los que estaban a bordo, lo que provocó la muerte de 1502 de los 2224 pasajeros y tripulantes.

Si bien hubo cierto elemento de suerte en la supervivencia, parece que algunos grupos de personas tenían más probabilidades de sobrevivir que otros.

En este desafío, le pedimos que construya un modelo predictivo que responda a la pregunta: "¿qué tipo de personas tenían más probabilidades de sobrevivir?" utilizando datos de pasajeros (es decir, nombre, edad, género, clase socioeconómica, etc.).

## Diapositiva 36

**Taller Aplicativo: EDA usando Ydata Profiling**

**Variable descriptions**

- Pclass: Passenger Class (1 = 1st; 2 = 2nd; 3 = 3rd)
- survival: Survival (0 = No; 1 = Yes)
- name: Name
- sex: Sex
- age: Age
- sibsp: Number of Siblings/Spouses Aboard
- parch: Number of Parents/Children Aboard
- ticket: Ticket Number
- fare: Passenger Fare (British pound)
- cabin: Cabin
- embarked: Port of Embarkation (C = Cherbourg; Q = Queenstown; S = Southampton)
- boat: Lifeboat
- body: Body Identification Number
- home.dest: Home/Destination

<https://docs.profiling.ydata.ai/latest/>

## Diapositiva 37

**Taller Aplicativo: EDA usando Ydata Profiling**

```
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 446014 entries, 0 to 446013
Data columns (total 13 columns):
 #   Column        Non-Null Count   Dtype
---  ------        --------------   -----
 0   Fecha         446014 non-null  object
 1   CO (mg/m3)    101158 non-null  float64
 2   NO (ug/m3)    415030 non-null  float64
 3   NO2 (ug/m3)   413497 non-null  float64
 4   O3 (ug/m3)    275414 non-null  float64
 5   PM10 (ug/m3)  344579 non-null  float64
 6   PM25 (ug/m3)  53784 non-null   float64
 7   SO2 (ug/m3)   356277 non-null  float64
 8   Provincia     446014 non-null  object
 9   Estación      446014 non-null  object
 10  Latitud       445788 non-null  float64
 11  Longitud      445788 non-null  float64
 12  Posición      445788 non-null  object
dtypes: float64(9), object(4)
memory usage: 44.2+ MB
None
```

<https://docs.profiling.ydata.ai/latest/>

## Diapositiva 38

**“PDE en Data Science, Machine Learning e Inteligencia Artificial Ing. Jorge Rodríguez**
