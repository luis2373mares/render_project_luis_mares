import streamlit as st
import pandas as pd
import plotly.express as px

# Leer el dataset 
df = pd.read_csv("vehicles_us.csv")

# Ordenar la columna 'model' de A-Z
df['model'] = df['model'].astype(str).str.strip()  # Asegurarse de que no haya espacios en blanco
df = df.sort_values(by='model')

# Convertir la columna 'model_year' a numérico
df['model_year'] = pd.to_numeric(df['model_year'], errors='coerce')  # Convertir a numérico, NaN para errores

# Llenar NaN con un valor que se puede gestionar
df['model_year'].fillna(-1, inplace=True)  # Usamos -1 como un valor indicativo

# Obtener años únicos y filtrar NaN
years = df['model_year'].unique()
years = years[years != -1]  # Filtrar el valor ficticio
years = years.astype(int)  # Convertir a enteros
years.sort()  # Ordenar los años

# Encabezado de la aplicación 
st.header("🚗🚙 EXPLORATORY ANALYSIS OF CAR DATA")

# Obtener los modelos únicos
models = df['model'].unique()  

# Crear un contenedor para los checkboxes de modelos
selected_model = []
st.write("SELECT THE MODEL YOU ARE INTERESTED IN 🚘:")
for model in models:
    if st.checkbox(model):
        selected_model.append(model)

# Si se selecciona al menos un modelo, proceder a filtrar
if selected_model:
    # Filtrar el DataFrame por los modelos seleccionados
    df_selected_models = df[df['model'].isin(selected_model)]

    # Obtener los años únicos para los modelos seleccionados y ordenarlos
    years = df_selected_models['model_year'].unique()
    years = years[years != -1]  # Filtrar el valor ficticio
    years = years.astype(int)  # Convertir a enteros
    years.sort()  # Ordenar los años

    # Crear un contenedor para los checkboxes de años
    selected_year = []
    st.write("SELECT THE DESIRED YEAR:")
    for year in years:
        if st.checkbox(str(year)):  # Convertir a string para que se muestre correctamente
            selected_year.append(year)

    # Si se selecciona al menos un año
    if selected_year:
        # Filtrar el DataFrame por los años seleccionados
        df_selected_years = df_selected_models[df_selected_models['model_year'].isin(selected_year)]

        # Si hay datos para los modelos y años seleccionados
        if not df_selected_years.empty:
            st.write("🔍 SHOW RESULTS: 📊📈")
            
            # Mostrar gráfico de precios (histograma)
            fig_hist = px.histogram(df_selected_years, x='price', title='Price Distribution of Selected Models')
            st.plotly_chart(fig_hist, use_container_width=True)

            # Mostrar gráfico de dispersión (scatter plot)
            if 'odometer' in df_selected_years.columns:
                fig_scatter = px.scatter(df_selected_years, x='odometer', y='price', title='Price vs Odometer')
                st.plotly_chart(fig_scatter, use_container_width=True)
            else:
                st.write("The 'odometer' column is not available in the dataset.")

            # Botón para mostrar detalles de los autos
            if st.button("Show car details"):
                st.write(df_selected_years[['price', 'model', 'model_year']])  # Muestra columnas relevantes
        else:
            st.write("No data available for the selected models and years.")
    else:
        st.write("No year has been selected.")
else:
    st.write("No model has been selected.")





# Enlace de render.com se encontrar el README como render_project_luis_mares
st.link_button("🔗 Ver repositorio en GitHub", "https://github.com/luis2373mares/render_project_luis_mares")
