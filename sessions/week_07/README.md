# Semana 07 — Deep Learning e IA Avanzada

> *Construyendo la fábrica cognitiva para datos no estructurados.* Hasta la
> semana 06 los modelos recibían variables ya diseñadas por una persona. Las
> redes neuronales aprenden sus propias representaciones a partir de datos
> crudos (píxeles, secuencias, texto). Esta semana se estudia cómo lo hacen,
> cuándo convienen y cuándo no.

## Objetivos de aprendizaje

Al terminar la semana, el estudiante será capaz de:

1. Describir la anatomía de una red neuronal (capas, pesos, sesgos y
   activaciones) y explicar por qué sin funciones de activación no lineales la
   red equivale a un modelo lineal.
2. Explicar el ciclo **forward pass → pérdida → backward pass** e implementar
   backpropagation para una red pequeña, verificándolo con gradientes
   numéricos.
3. Construir, entrenar y diagnosticar redes en **Keras/TensorFlow**: curvas de
   aprendizaje, sobreajuste, `Dropout`, `BatchNormalization` y
   `EarlyStopping`.
4. Explicar por qué una **CNN** supera a una red densa en imágenes y qué
   aprenden sus filtros.
5. Explicar el rol de la memoria en **RNN y LSTM** y aplicarlas a un
   pronóstico de series.
6. Comparar TensorFlow/Keras con PyTorch y elegir el **umbral de decisión** de
   un clasificador según los costos del negocio.

## Ruta de la semana

```mermaid
flowchart LR
    T["0. Teoría<br>material/s7_pde_dsmlia.md"] --> L["1. Laboratorio guiado<br>main.ipynb"]
    L --> R["2. Notebooks del<br>docente"]
    R --> U["3. Metodología<br>de umbral"]
    U --> A["4. Tarea 07<br>(churn con MLP)"]
    classDef paso fill:#94F8FD,stroke:#1B1B2D,color:#13121D
    class L,A paso
```

| Orden | Actividad | Material | Resultado esperado |
|---:|---|---|---|
| 0 | Estudiar la teoría de la sesión | [material/s7_pde_dsmlia.md](material/s7_pde_dsmlia.md) | Vocabulario: neurona, activación, backpropagation, CNN, RNN, LSTM, Keras vs. PyTorch |
| 1 | Ejecutar el laboratorio guiado | [main.ipynb](main.ipynb) | Backprop verificado, sobreajuste diagnosticado, CNN frente a red densa, LSTM frente a líneas base |
| 2 | Revisar los notebooks del docente | [s7_redes_neuronales.ipynb](material/s7_redes_neuronales.ipynb) y [s7_vision_computacional.ipynb](material/s7_vision_computacional.ipynb) | Tutorial de Fashion-MNIST y detección de objetos con YOLO |
| 3 | Estudiar la metodología de umbral óptimo | [material/metodologia_umbral_optimo.md](material/metodologia_umbral_optimo.md) | Elegir el umbral por F1, índice J de Youden o costo |
| 4 | Resolver la tarea | [assignment_07](../../assignments/assignment_07/) | MLP de churn con curvas de aprendizaje y umbral de negocio |

## Temas

1. El salto de los datos tabulares a los no estructurados.
2. Anatomía de la red neuronal: entradas, pesos, capas ocultas y salida.
3. Funciones de activación: ReLU, sigmoide y tanh.
4. Forward pass, función de pérdida y backward pass.
5. TensorFlow/Keras frente a PyTorch: matriz de decisión.
6. Redes convolucionales (CNN): filtros, pooling y jerarquía visual.
7. Redes recurrentes (RNN) y LSTM: memoria y compuertas.
8. Caso: control de calidad industrial con CNN y data augmentation.
9. Metodología para determinar el umbral óptimo (material complementario).

## Apuntes

- **Una neurona** calcula $z = w^\top x + b$ y aplica una activación
  $a = g(z)$. Una capa es un conjunto de neuronas; una red, capas apiladas.
- **Sin no linealidad no hay red profunda.** Dos capas lineales colapsan en
  una: $W_2(W_1x+b_1)+b_2 = (W_2W_1)x + b'$. ReLU domina en las capas ocultas
  porque su derivada es 1 en la zona activa. La sigmoide (derivada ≤ 0.25)
  provoca el **desvanecimiento del gradiente** en redes profundas.
- **Aprender es minimizar una pérdida.**
  - Clasificación binaria: entropía cruzada binaria con salida sigmoide.
  - Multiclase: entropía cruzada categórica con *softmax* (o *logits* y
    `from_logits=True`).
  - Backpropagation obtiene $\partial L/\partial W$ con la regla de la cadena,
    y el optimizador (SGD, **Adam**) actualiza los pesos.
- **Diagnóstico con curvas de aprendizaje.** Si `val_loss` sube mientras
  `loss` baja, hay sobreajuste. Las métricas de train que reporta `history`
  se calculan con Dropout activo y como promedio de la época, así que, para
  compararlas con las de validación, conviene re-evaluar train en modo
  inferencia.
- **Regularización.**
  - `Dropout` apaga neuronas al azar durante el entrenamiento.
  - `BatchNormalization` normaliza las activaciones por lote y estabiliza el
    entrenamiento.
  - `EarlyStopping(restore_best_weights=True)` detiene el entrenamiento y
    vuelve a la mejor época.
- **Escalar las entradas** es obligatorio: en la tarea, sin `StandardScaler`
  la pérdida de validación fue 8 veces peor.
- **CNN.** Los filtros convolucionales comparten pesos en toda la imagen y
  explotan la vecindad entre píxeles; *pooling* reduce la resolución. Un
  `Flatten` directo sobre los píxeles pierde esa estructura.
- **RNN/LSTM.** Procesan secuencias paso a paso con un estado oculto. La LSTM
  agrega un *cell state* con compuertas *forget*, *input* y *output* para
  conservar memoria de largo plazo.
- **Keras o PyTorch.** Keras usa `model.fit` y prioriza la productividad y el
  despliegue. PyTorch exige un bucle explícito (`loss.backward()`,
  `optimizer.step()`) y da flexibilidad para investigar.
- **Umbral de decisión.** El 0.5 por defecto rara vez es el óptimo con clases
  desbalanceadas. Se elige con probabilidades fuera de muestra, maximizando
  F1, el índice J de Youden o minimizando $FN \cdot C_{FN} + FP \cdot C_{FP}$.
  Ver la [metodología](material/metodologia_umbral_optimo.md) y su aplicación
  en las tareas [05](../../assignments/assignment_05/) y
  [07](../../assignments/assignment_07/).

## Archivos de trabajo

| Archivo | Ubicación | Origen |
|---|---|---|
| Teoría transcrita | [material/s7_pde_dsmlia.md](material/s7_pde_dsmlia.md) | `S7_PDE_DSMLIA.pdf` (diapositivas en imagen, transcritas) |
| Metodología de umbral óptimo | [material/metodologia_umbral_optimo.md](material/metodologia_umbral_optimo.md) | `Metodologia_Determinar_Umbral_Optimo.pdf` (código reconstruido con saltos de línea) |
| Notebook del docente: redes neuronales | [material/s7_redes_neuronales.ipynb](material/s7_redes_neuronales.ipynb) | `S7_Redes_Neuronales.ipynb`, sin cambios (tutorial de TensorFlow sobre Fashion-MNIST) |
| Notebook del docente: visión computacional | [material/s7_vision_computacional.ipynb](material/s7_vision_computacional.ipynb) | `S7_Vision_Computacional.ipynb` **sin salidas** (el original pesa 50 MB por las imágenes de cada cuadro) |
| Laboratorio guiado | [main.ipynb](main.ipynb) | Elaboración propia que amplía el tutorial del docente |
| Figuras del laboratorio | [figures/laboratorio/](figures/laboratorio/) | Generadas por `main.ipynb` |

El notebook de visión computacional detecta objetos cuadro a cuadro en un
video de escritorio con **YOLOv8n** (`ultralytics`) y dibuja las cajas con
`cvzone`. Requiere Google Colab (`google.colab.patches.cv2_imshow`) y el video
`escritorio.mp4` (12 MB), que no se incluye en el repositorio. En la ejecución
del docente el modelo detecta silla, sofá, cama, laptop y libros, con
≈ 250 ms de inferencia por cuadro en CPU.

## Desarrollo

`main.ipynb` se ejecuta de principio a fin desde esta carpeta en
**≈ 28 minutos en CPU**; las dos CNN toman la mitad de ese tiempo. Requiere
TensorFlow 2.x / Keras 3 (probado con TensorFlow 2.22 y Keras 3.16),
scikit-learn, pandas, matplotlib y seaborn. Fashion-MNIST se descarga
automáticamente la primera vez.

| Sección | Contenido |
|---|---|
| 1 | Activaciones y sus derivadas; desvanecimiento del gradiente |
| 2 | Lunas: red sin activación frente a tanh y ReLU |
| 3 | Backpropagation desde cero en NumPy con verificación de gradiente |
| 4 | Red densa del docente en Fashion-MNIST, con validación |
| 5 | Sobreajuste y regularización (Dropout + EarlyStopping) |
| 6 | CNN: entrenamiento, matriz de confusión, filtros y mapas de activación |
| 7 | Experimento de píxeles barajados: red densa frente a CNN |
| 8 | Serie de ventas: ingenuo estacional, red densa y LSTM |
| 9 | Data augmentation para inspección visual |
| 10 | El mismo modelo en PyTorch (código comentado) |
| 11–12 | Conclusiones y ejercicios |

| Resultado | Valor |
|---|---|
| Lunas: logística / red sin activación / red ReLU | 0.893 / 0.897 / 0.980 |
| Error relativo del gradiente analítico frente al numérico | ≤ 1.3 × 10⁻⁹ |
| Fashion-MNIST, red densa sin regularizar (25 épocas) | 0.870 en test, brecha train–validación de 4.4 puntos |
| Fashion-MNIST, red densa con Dropout + EarlyStopping | 0.875 en test, brecha de 1.2 puntos |
| Fashion-MNIST, CNN | **0.918** en test (clase más difícil: Camisa, 64 %) |
| Píxeles barajados (cambio en la accuracy de validación, época 5) | Red densa +0.002, CNN −0.027 |
| Pronóstico a un paso (MAE): ingenuo / red densa / LSTM | 4.04 / 3.60 / **3.01** |

<img src="figures/laboratorio/07_cnn_filtros_mapas.png" width="820" alt="Filtros de la primera capa convolucional y mapas de activación de un botín">

## Dudas o pendientes

- [ ] Resolver los ejercicios propuestos al final de `main.ipynb`.
- [ ] Ejecutar el notebook de visión computacional en Colab con un video
  propio.

## Recursos

- [Keras: guía de modelos secuenciales](https://keras.io/guides/sequential_model/)
- [TensorFlow: clasificación básica de imágenes](https://www.tensorflow.org/tutorials/keras/classification)
- [PyTorch: tutorial de inicio rápido](https://pytorch.org/tutorials/beginner/basics/quickstart_tutorial.html)
- [CS231n: redes convolucionales](https://cs231n.github.io/convolutional-networks/)

## Tareas relacionadas

- [Tarea 07 — Caso Práctico N° 2: predicción de churn con redes neuronales](../../assignments/assignment_07/)
