"""Interfaz Streamlit. Ejecutar: streamlit run src/app.py"""
import os
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Prediccion Precio Coches Usados", page_icon="car", layout="wide")

st.title("Predicción de Precio de Coches de Segunda Mano")
st.markdown(
    "Sistema inteligente basado en **Random Forest** para estimar el precio de un vehículo usado "
    "en el mercado español. Proyecto de **Inteligencia Artificial** - UAC.  \n"
    "**Hecho por: Kelma Ivonne Leva Ayte** y **Hamlet Nayeli Delgado Ccorihuaman**"
)

MODEL_PATH = "models/random_forest.pkl"

if not os.path.exists(MODEL_PATH):
    st.error(
        "No se encontro el modelo entrenado. Primero ejecuta en la terminal:\n\n"
        "`python src/train_model.py`"
    )
    st.stop()

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

with st.form("prediction_form"):
    st.subheader("Caracteristicas del vehiculo")
    col1, col2, col3 = st.columns(3)

    with col1:
        year = st.number_input("Ano de fabricacion", min_value=2005, max_value=2026, value=2020)
        kilometros = st.number_input("Kilometraje (km)", min_value=0, max_value=300000, value=50000, step=1000)
        potencia_cv = st.number_input("Potencia (CV)", min_value=50, max_value=500, value=120)

    with col2:
        cilindrada = st.number_input("Cilindrada (ccm)", min_value=600, max_value=4000, value=1500, step=100)
        num_puertas = st.selectbox("Numero de puertas", [3, 4, 5])
        num_asientos = st.selectbox("Numero de asientos", [2, 4, 5, 7, 8])

    with col3:
        fuel_type = st.selectbox("Combustible", ["Gasolina", "Diesel", "Hibrido"])
        transmission = st.selectbox("Transmision", ["manual", "automatico"])
        traction = st.selectbox("Traccion", ["delantera", "trasera", "total (4x4)"])

    col4, col5, col6 = st.columns(3)
    with col4:
        brand = st.text_input("Marca", value="Volkswagen")
    with col5:
        model_name = st.text_input("Modelo", value="Golf")
    with col6:
        vehicle_type = st.selectbox("Tipo de vehiculo",
                                     ["Coche pequeno", "SUV", "Monovolumen", "Familiar", "Berlina"])

    col7, col8 = st.columns(2)
    with col7:
        color = st.text_input("Color", value="Blanco")
    with col8:
        interior = st.text_input("Tapiceria", value="Tejido")

    submitted = st.form_submit_button("Predecir precio")

if submitted:
    antiguedad = 2026 - year
    input_df = pd.DataFrame([{
        "year": year, "antiguedad": antiguedad, "kilometros": kilometros,
        "potencia_cv": potencia_cv, "cilindrada": cilindrada,
        "num_puertas": num_puertas, "num_asientos": num_asientos,
        "ancho_coche": np.nan, "largo_coche": np.nan, "alto_coche": np.nan,
        "maletero": np.nan, "consumo_comb": np.nan,
        "fuel_type": fuel_type, "transmission": transmission,
        "traction": traction, "vehicle_type": vehicle_type,
        "brand": brand, "model": model_name, "color": color, "interior": interior,
    }])
    prediction = model.predict(input_df)[0]
    st.success(f"### Precio estimado: **{prediction:,.0f} EUR**")
    st.caption("Referencia generada por un modelo Random Forest. No constituye tasacion oficial.")