import streamlit as st
from streamlit_geolocation import streamlit_geolocation
import rasterio



st.title("Sitema de Evaluación Estructural")

# --- Función para leer el raster ---

def obtener_valor_raster(lat, lon):
    with rasterio.open("VS30.tif") as src:
        #Convertir coordenadas (lon, lat) a fila y columna
        fila, col = src.index(lon, lat)
        valor = src.read(1)[fila, col]
    return valor 

# --- Clasificación de suelo según tabla ----
clasificación_suelo = {
  0: "D",
  1: "E",
  2: "C",
  3: "C",
  4: "D",
  5: "D",
  6: "A/B",
  7: "C",
  8: "D",
  9: "D",
  10:"C",
  11:"D",
  12:"D",
  13:"D"
}
   
# --- GPS ----
st.subheader("Detección automática de ubica")
location = streamlit_geolocation()

if location:
    lat = location["latitude"]
    lon = location["longitude"]
    
    st.success("Ubicación detectada correctamente")
    st.write("Latitud", lat)
    st.write("Longitud", lon)
    
    try:
        valor_raster = obtener_valor_raster(lat, lon)
        
        st.write("Valor del raster", valor_raster)
        
        tipo_suelo = clasificación_suelo.get(int(valor_raster), "No clasificado")
        
        st.succes(f"Tipo de suelo detectado:", valor_raster)
        
    except Exception as e: 
        st.error("La coordenada está fuera del área del raster o hay un problema de proyección.")

else:
    st.info("Permite acceso a ubicación para continuar")        

       
    
    

    

    
                
    