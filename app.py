import streamlit as st
import pandas as pd
import plotly.express as px 



# Encabezado
st.header("Análisis exploratorio - Anuncios de venta de vehículos en EE.UU.")

# Leer datos
car_data = pd.read_csv('vehicles_us.csv')

# Botón para histograma
hist_button = st.button('Mostrar histograma del odómetro')

if hist_button:
    st.write('Creación de un histograma para la columna odometer')
    fig_hist = px.histogram(car_data, x="odometer")
    st.plotly_chart(fig_hist, width="stretch")

# Botón para gráfico de dispersión
scatter_button = st.button('Mostrar gráfico de dispersión precio vs odómetro')

if scatter_button:
    st.write('Gráfico de dispersión: precio vs odómetro')
    fig_scatter = px.scatter(car_data, x="odometer", y="price")
    st.plotly_chart(fig_scatter, width="stretch")


st.header("Distribución de condición vs año del modelo")

hist_button = st.button("Mostrar histograma condition vs model_year")

if hist_button:

    fig = px.histogram(
        car_data,
        x="model_year",
        color="condition",
        title="Condición de vehículos por año del modelo",
        barmode="overlay"
    )

    st.plotly_chart(fig, use_container_width=True)


st.header("Distribución de tipos de vehículo")

hist_button = st.button("Mostrar gráfica de tipos de vehículo")

if hist_button:

    type_counts = car_data['type'].value_counts().reset_index()
    type_counts.columns = ['type', 'count']

    fig = px.bar(
        type_counts,
        x='type',
        y='count',
        color='type',
        title='Cantidad de vehículos por tipo'
    )

    st.plotly_chart(fig, use_container_width=True)


table_button = st.button('Mostrar cantidad de vehículos por tipo')

if table_button:
    type_counts = car_data['type'].value_counts().reset_index()
    type_counts.columns = ['type', 'count']

    st.write('Cantidad de vehículos por tipo')
    st.dataframe(type_counts)


st.header("Tipos de vehículos por año del modelo")

# eliminar valores faltantes
car_data = car_data.dropna(subset=["model_year", "type"])

# agrupar datos
data_grouped = (
    car_data
    .groupby(["model_year", "type"])
    .size()
    .reset_index(name="count")
)

# crear gráfica
fig = px.bar(
    data_grouped,
    x="model_year",
    y="count",
    color="type",
    title="Cantidad de vehículos por tipo y año del modelo"
)

fig.update_layout(barmode="stack")

st.plotly_chart(fig, use_container_width=True)

