import streamlit as st
import pandas as pd

# 1. CONFIGURACION Y BASE DE DATOS
st.set_page_config(page_title="Dashboard Suelos Bolivia", layout="wide")

# Datos simplificados para evitar errores de caracteres
cultivos_db = {
    "Papa": {"N": 120, "P2O5": 140, "K2O": 180, "pH": "5.5 - 6.5"},
    "Quinua": {"N": 80, "P2O5": 60, "K2O": 90, "pH": "6.0 - 8.5"},
    "Maiz": {"N": 140, "P2O5": 60, "K2O": 100, "pH": "5.8 - 7.0"},
    "Trigo": {"N": 90, "P2O5": 40, "K2O": 60, "pH": "6.0 - 7.0"}
}

st.title("Dashboard Academico de Fertilidad de Suelos - Bolivia")

# 2. ENTRADA DE DATOS (SIDEBAR)
st.sidebar.header("Parametros del Suelo")
cultivo_sel = st.sidebar.selectbox("Seleccione Cultivo", list(cultivos_db.keys()))
prof = st.sidebar.number_input("Profundidad (cm)", 10, 40, 20)
da = st.sidebar.number_input("Densidad Aparente (g/cm3)", 1.0, 1.6, 1.45)
mo = st.sidebar.number_input("Materia Organica (%)", 0.0, 10.0, 2.5)
ph = st.sidebar.number_input("pH del Suelo", 3.0, 9.0, 6.5)

# 3. CALCULOS INTERNOS
pca = 100 * prof * da
nt_kg = (mo * 0.05 * 1000) * (pca / 2000)
n_disponible = nt_kg * 0.02 # Mineralizacion estimada

# 4. PESTAÑAS (TABS)
tab1, tab2, tab3 = st.tabs(["Ficha de Cultivo", "Indice de Storie", "Fertilizacion"])

with tab1:
    st.subheader(f"Requerimientos para {cultivo_sel}")
    cdata = cultivos_db[cultivo_sel]
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Demanda N", f"{cdata['N']} kg/ha")
    col_b.metric("Demanda P2O5", f"{cdata['P2O5']} kg/ha")
    col_c.metric("Demanda K2O", f"{cdata['K2O']} kg/ha")
    st.info(f"Rango de pH optimo: {cdata['pH']}")

with tab2:
    st.subheader("Calculo de Aptitud (Indice de Storie)")
    # Simulacion de factores A, B, C, X
    st.write("Evaluacion cualitativa basada en perfil y pendiente:")
    factor_a = st.slider("Factor A (Perfil)", 0, 100, 90)
    factor_b = st.slider("Factor B (Textura)", 0, 100, 85)
    storie = (factor_a / 100) * (factor_b / 100) * (80 / 100) * 100
    st.metric("Indice de Storie Final", f"{storie:.2f}%")
    
    if storie > 80: st.success("Clase I: Muy Bueno")
    elif storie > 60: st.info("Clase II: Bueno")
    else: st.warning("Clase III o inferior: Limitaciones moderadas")

with tab3:
    st.subheader("Plan de Fertilizacion")
    balance_n = cdata['N'] - n_disponible
    st.write(f"Suministro de Nitrogeno del suelo: {n_disponible:.2f} kg/ha")
    
    if balance_n > 0:
        st.error(f"Deficit de Nitrogeno detectado: {balance_n:.2f} kg/ha")
        urea_necesaria = balance_n / 0.46
        st.write(f"Recomendacion: Aplicar **{urea_necesaria:.2f} kg de Urea/ha**")
    else:
        st.success("El suelo tiene suficiente Nitrogeno para este ciclo.")