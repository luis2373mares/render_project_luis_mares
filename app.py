import streamlit as st
import pandas as pd
import plotly.express as px

# Leer el dataset 
df = pd.read_csv("C:/Users/Dell/Downloads/vehicles_us.csv")

# Encabezado de la aplicación 
st.header("Análisis exploratorio de datos de automóviles")

# Obtener los modelos únicos
modelos = df['model'].unique()  

# Crear un contenedor para los checkboxes de modelos
modelo_seleccionado = []
st.write("Selecciona los modelos de auto:")
for modelo in modelos:
    if st.checkbox(modelo):
        modelo_seleccionado.append(modelo)

# Si se selecciona al menos un modelo, proceder a filtrar
if modelo_seleccionado:
    # Filtrar el DataFrame por los modelos seleccionados
    df_modelos_seleccionados = df[df['model'].isin(modelo_seleccionado)]

    # Obtener los años únicos para los modelos seleccionados
    años = df_modelos_seleccionados['model_year'].unique()  
    
    # Crear un contenedor para los checkboxes de años
    año_seleccionado = []
    st.write("Selecciona el año del modelo:")
    for año in años:
        if st.checkbox(str(año)):  # Convertir a string para que se muestre correctamente
            año_seleccionado.append(año)

    # Si se selecciona al menos un año
    if año_seleccionado:
        # Filtrar el DataFrame por los años seleccionados
        df_años_seleccionados = df_modelos_seleccionados[df_modelos_seleccionados['model_year'].isin(año_seleccionado)]

        # Si hay datos para los modelos y años seleccionados
        if not df_años_seleccionados.empty:
            st.write("Datos filtrados:")
            
            # Mostrar gráfico de precios (histograma)
            fig_hist = px.histogram(df_años_seleccionados, x='price', title='Distribución de Precios de los Modelos Seleccionados')
            st.plotly_chart(fig_hist, use_container_width=True)

            # Mostrar gráfico de dispersión (scatter plot)
            if 'odometer' in df_años_seleccionados.columns:
                fig_scatter = px.scatter(df_años_seleccionados, x='odometer', y='price', title='Precio vs Odómetro')
                st.plotly_chart(fig_scatter, use_container_width=True)
            else:
                st.write("La columna 'odometer' no está disponible en el dataset.")

            # Botón para mostrar detalles de los autos
            if st.button("Mostrar detalles de los autos"):
                st.write(df_años_seleccionados[['price', 'model', 'model_year']])  # Muestra columnas relevantes
        else:
            st.write("No hay datos disponibles para los modelos y años seleccionados.")
    else:
        st.write("No se ha seleccionado ningún año.")
else:
    st.write("No se ha seleccionado ningún modelo.")