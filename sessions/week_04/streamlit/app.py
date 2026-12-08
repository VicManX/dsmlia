# -*- coding: utf-8 -*-
"""Paso 3 — Dashboard de control presupuestal de RRHH con Streamlit.

Aplicación del docente (sesión 04), adaptada para leer el Excel desde
data/sample/ del repositorio. Ejecutar desde la raíz del repositorio:

    streamlit run sessions/week_04/streamlit/app.py
"""

from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ---------------------------------------------------------
# 1. CONFIGURACIÓN DE LA PÁGINA
# ---------------------------------------------------------
st.set_page_config(
    page_title="Control Presupuestal - Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------------------------------------------------
# 2. CARGA Y PROCESAMIENTO DE DATOS CON CACHÉ
# ---------------------------------------------------------
@st.cache_data
def load_data():
    # Ruta relativa al propio archivo: funciona desde cualquier carpeta
    file_path = Path(__file__).resolve().parents[3] / "data" / "sample" / "rrhh_gastos_2019.xlsx"
    gastos = pd.read_excel(file_path, sheet_name="Gastos")
    presupuesto = pd.read_excel(file_path, sheet_name="Presupuesto")
    calendario = pd.read_excel(file_path, sheet_name="Tabla Calendario")

    gastos['Fecha'] = pd.to_datetime(gastos['Fecha'])
    calendario['Fecha'] = pd.to_datetime(calendario['Fecha'])

    df = gastos.merge(presupuesto, left_on='Cuenta', right_on='cuenta', how='left')
    df = df.merge(calendario, on='Fecha', how='left')
    return df, presupuesto, calendario

df_full, df_presupuesto, df_calendario = load_data()

# ---------------------------------------------------------
# 3. BARRA LATERAL (SIDEBAR) - FILTROS
# ---------------------------------------------------------
st.sidebar.header("🔍 Filtros de Selección")

# Filtro por Trimestre
trimestres = ["Todos"] + list(df_full['Trimestre'].dropna().unique())
trimestre_sel = st.sidebar.selectbox("Seleccionar Trimestre:", trimestres)

# Filtro por Categoría
categorias = ["Todas"] + list(df_full['Categoría'].dropna().unique())
categoria_sel = st.sidebar.selectbox("Seleccionar Categoría:", categorias)

# Aplicación de Filtros
df_filtered = df_full.copy()

if trimestre_sel != "Todos":
    df_filtered = df_filtered[df_filtered['Trimestre'] == trimestre_sel]

if categoria_sel != "Todas":
    df_filtered = df_filtered[df_filtered['Categoría'] == categoria_sel]

# ---------------------------------------------------------
# 4. CÁLCULO DE KPIS REALES Y PRORRATEADOS
# ---------------------------------------------------------
gastos_totales = df_filtered['Gastos'].sum()

# Cálculo del Presupuesto Proporcional basado en meses activos
meses_seleccionados = df_filtered['Mes Num'].unique()
num_meses = len(meses_seleccionados) if len(meses_seleccionados) > 0 else 8

if categoria_sel == "Todas":
    presupuesto_base = df_presupuesto['Presupuesto Anual'].sum()
else:
    presupuesto_base = df_presupuesto[df_presupuesto['Categoría'] == categoria_sel]['Presupuesto Anual'].sum()

presupuesto_proporcional = (presupuesto_base / 12) * num_meses
variacion = presupuesto_proporcional - gastos_totales
pct_ejecucion = (gastos_totales / presupuesto_proporcional * 100) if presupuesto_proporcional > 0 else 0

# ---------------------------------------------------------
# 5. ESTRUCTURA DEL DASHBOARD WEB
# ---------------------------------------------------------
st.title("📊 Control Presupuestal y Ejecución de Gastos 2019")
st.markdown("---")

# BLOQUE DE KPIS PRINCIPALES
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    label="Gastos Reales",
    value=f"S/ {gastos_totales:,.2f}"
)

col2.metric(
    label=f"Presupuesto ({num_meses} Meses)",
    value=f"S/ {presupuesto_proporcional:,.2f}"
)

col3.metric(
    label="Variación Presupuestal",
    value=f"S/ {variacion:,.2f}",
    delta=f"S/ {variacion:,.2f}"
)

col4.metric(
    label="% Ejecución Presupuestal",
    value=f"{pct_ejecucion:.2f}%",
    delta=f"{pct_ejecucion - 100:.2f}%",
    delta_color="inverse"
)

st.markdown("---")

# BLOQUE DE GRÁFICOS
g1, g2 = st.columns(2)

with g1:
    st.subheader("📈 Evolución Mensual vs Presupuesto")
    df_m = df_filtered.groupby(['Mes Num', 'Mes'])['Gastos'].sum().reset_index().sort_values('Mes Num')
    pm_valor = presupuesto_base / 12

    fig_line = go.Figure()
    fig_line.add_trace(go.Bar(x=df_m['Mes'], y=df_m['Gastos'], name="Gasto Real", marker_color="#1f77b4"))
    fig_line.add_trace(go.Scatter(x=df_m['Mes'], y=[pm_valor]*len(df_m), name="Presupuesto Mensual", mode="lines", line=dict(color="red", dash="dash")))
    fig_line.update_layout(template="plotly_white", height=380, margin=dict(l=20, r=20, t=30, b=20))
    st.plotly_chart(fig_line, width="stretch")

with g2:
    st.subheader("📊 Gastos Acumulados por Categoría")
    df_c = df_filtered.groupby('Categoría')['Gastos'].sum().reset_index().sort_values('Gastos', ascending=True)
    fig_bar = px.bar(df_c, x='Gastos', y='Categoría', orientation='h', color='Gastos', color_continuous_scale='Blues')
    fig_bar.update_layout(template="plotly_white", height=380, margin=dict(l=20, r=20, t=30, b=20))
    st.plotly_chart(fig_bar, width="stretch")

# TABLA DETALLADA DE TRANSACCIONES
st.markdown("---")
st.subheader("📋 Detalle de Transacciones de Gastos")
st.dataframe(
    df_filtered[['Fecha', 'Cuenta', 'Categoría', 'Gastos', 'Mes', 'Trimestre']],
    width="stretch"
)