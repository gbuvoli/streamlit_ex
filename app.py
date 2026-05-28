import pandas as pd
import streamlit as st
import plotly.express as px

# Cargar el dataset
df= px.data.gapminder()

st.header("Data Visualization with Streamlit and Plotly")
st.subheader("Ejercicio para la cohort 64 de tripleten")

#Añadimos un selectbox para elegir entre diferentes opciones de paises

options = df["continent"].unique()

selection = st.segmented_control(
    "Select Continents", options, selection_mode="multi", default=options
)

st.markdown(f"Your selected options: {selection}.")

#Segundo selector: Countries

countries_filtered = df[df["continent"].isin(selection)]["country"].unique()

options = st.multiselect(
    "Select Countries",
    countries_filtered,
    max_selections=5, #Limitar el numero de selecciones a 5 para evitar sobrecargar la app
    default=countries_filtered[:2], #Los primeros 5 paises del dataset como seleccion por defecto
)

filtered_df = df[(df["continent"].isin(selection)) & (df["country"].isin(options))]

visual = px.scatter(
    filtered_df,
    x="gdpPercap",
    y="lifeExp",
    size="pop",
    color="continent",
    hover_name="country")
st.plotly_chart(visual)
st.dataframe(filtered_df) # Este es el elemento que inserta el DF en mi app