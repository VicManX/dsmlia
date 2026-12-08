UNALM - PDE Data Science, ML e IA | Caso Práctico N° 2

# Predicción de Fuga de Clientes / Churn (Redes Neuronales / Deep Learning)

**Descripción General:** El conjunto de datos (`dataset_churn_telecom_10k.csv`) recopila información comportamental y comercial de 10,000 abonados de una empresa de telecomunicaciones en el Perú. El objetivo consiste en construir y optimizar una Perceptrón Multicapa (MLP) en `Keras/TensorFlow` o `PyTorch` para predecir la cancelación del servicio (**Churn = 1**).

## 1. Especificación del Arreglo de Datos

| Variable | Tipo | Propiedades / Valores | Interpretación de Negocio |
|---|---|---|---|
| `id_socio` | Entero | 50001 - 60000 | Identificador correlativo del cliente abonado. |
| `antiguedad_meses` | Entero | 1 - 72 meses | Tiempo total de permanencia ininterrumpida en la compañía. |
| `cargo_mensual_pen` | Continuo | S/ 45.00 - S/ 130.00 | Monto de la tarifa plana cobrada mensualmente. |
| `cargos_totales_pen` | Continuo | S/ 45.00 - S/ 9,360.00 | Acumulado histórico facturado y pagado por el usuario. |
| `soporte_tecnico_tickets` | Entero | 0 - 8 tickets | Reclamos e incidencias técnicas registradas en el último año. |
| `contrato_tipo` | Categórico | Mes a Mes, Un Anio, Dos Anios | Modalidad contractual pactada. |
| `metodo_pago` | Categórico | Tarjeta Credito, Debito Automatico, Efectivo | Canal habitual de pago de facturación. |
| `servicio_internet` | Categórico | DSL, Fibra Optica, Ninguno | Tecnología de conexión contratada. |
| `uso_datos_gb` | Continuo | 2.0 - 250.0 GB | Consumo promedio mensual de ancho de banda. |
| **`target_churn`** | **Binario (Target)** | 0 (Retenido), 1 (Fuga / Canceló) | **Variable a Predecir.** Tasa base de cancelación: ~26.5%. |

## 2. Guía de Diseño de la Red Neuronal (Deep Learning)

1. **Escalado Estricto de Entradas:** Las Redes Neuronales requieren que todas las entradas estén escaladas. Aplicar `StandardScaler` a numéricas e `One-Hot Encoding` a cualitativas.
2. **Arquitectura del Modelo (Dense Layers):**
   - **Input Layer:** Dimensión adecuada según número final de columnas transformadas.
   - **Capa Oculta 1:** 64 a 128 neuronas con activación `ReLU` + capa de regularización `Dropout(0.3)`.
   - **Capa Oculta 2:** 32 neuronas con activación `ReLU` + `BatchNormalization()`.
   - **Output Layer:** 1 neurona con función de activación `Sigmoide` para probabilidad $P(Y=1) \in [0, 1]$.

<sub>UNALM - PDE Data Science, Machine Learning e Inteligencia Artificial — Página 1 de 2</sub>

---

3. **Compilación y Optimización:** Utilizar optimizador `Adam(learning_rate=0.001)` y función de pérdida `BinaryCrossentropy` (*Log-Loss*). Ajustar épocas (e.g. 50 Épocas) usando callback de `EarlyStopping(patience=5, monitor='val_loss')`.
4. **Evaluación Post-Inferencia:** Visualizar las curvas de aprendizaje (*Loss vs Val_Loss* y *Accuracy vs Val_Accuracy*) para verificar la presencia de *Overfitting*.

> **Regla Técnica de Deep Learning:** La capa de Dropout y la Normalización por Lotes (Batch Normalization) permiten estabilizar el descenso de gradiente (evitando *Vanishing Gradient*) y garantizan la generalización del modelo sobre datos no vistos.

<sub>UNALM - PDE Data Science, Machine Learning e Inteligencia Artificial — Página 2 de 2</sub>
