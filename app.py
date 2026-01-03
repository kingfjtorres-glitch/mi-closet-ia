import streamlit as st
import os
import random
from PIL import Image

# Configuración de página
st.set_page_config(page_title="IA Closet Pro", layout="wide")
st.title("🤖 Mi Clóset con IA")

# Crear carpeta de almacenamiento
if not os.path.exists("mi_ropa"):
    os.makedirs("mi_ropa")

# --- BARRA LATERAL ---
st.sidebar.header("Añadir Prenda")
nombre = st.sidebar.text_input("Nombre de la prenda")
tipo = st.sidebar.selectbox("Categoría", ["Superior", "Inferior", "Calzado"])
archivo = st.sidebar.file_uploader("Sube una foto", type=["jpg", "png", "jpeg", "webp"])

if st.sidebar.button("Procesar IA y Guardar"):
    if archivo and nombre:
        with st.spinner("La IA está trabajando..."):
            # Importamos aquí para evitar errores al inicio
            from rembg import remove
            import numpy as np
            
            # Procesar imagen (quitar fondo)
            img_input = Image.open(archivo)
            img_output = remove(img_input)
            
            # Guardar en la carpeta
            ruta = os.path.join("mi_ropa", f"{tipo}_{nombre}.png")
            img_output.save(ruta)
            st.sidebar.success(f"¡{nombre} guardado!")
            st.rerun()
    else:
        st.sidebar.warning("Falta el nombre o la foto.")

# --- CONSEJERO DE MODA ---
st.header("✨ Consejero de Moda")
if st.button("¿Qué me pongo hoy?"):
    fotos = [f for f in os.listdir("mi_ropa") if f.endswith(".png")]
    sups = [f for f in fotos if f.startswith("Superior")]
    infs = [f for f in fotos if f.startswith("Inferior")]
    
    if sups and infs:
        c1, c2 = st.columns(2)
        c1.image(os.path.join("mi_ropa", random.choice(sups)), caption="Sugerencia Arriba")
        c2.image(os.path.join("mi_ropa", random.choice(infs)), caption="Sugerencia Abajo")
        st.info("💡 Tip: Los outfits monocromáticos están muy de moda este año.")
    else:
        st.warning("Necesitas al menos una prenda Superior y una Inferior guardada.")

# --- GALERÍA ---
st.divider()
st.subheader("Tu Clóset Inteligente")
galeria = [f for f in os.listdir("mi_ropa") if f.endswith(".png")]
columnas = st.columns(5)
for i, foto in enumerate(galeria):
    with columnas[i % 5]:
        st.image(os.path.join("mi_ropa", foto))