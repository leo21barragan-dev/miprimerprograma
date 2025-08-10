import streamlit as st

# Título de la app
st.title("Mi primera aplicación con Streamlit")

# Texto de bienvenida
st.write("¡Hola! Esta es mi primera aplicación web con Streamlit.")

# Entrada de usuario
nombre = st.text_input("¿Cuál es tu nombre?")

# Botón para mostrar mensaje
if st.button("Saludar"):
    st.success(f"¡Hola, {nombre}! Bienvenido a mi app.")

# Ejemplo de gráfico
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.DataFrame(
    np.random.randn(10, 2),
    columns=['Columna 1', 'Columna 2']
)

st.line_chart(data)
