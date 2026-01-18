import streamlit as st
from PIL import Image
import numpy as np
import cv2 # OpenCV for image processing


st.title("Analyse d'images")
st.write("Cette section vous permet de télécharger et d'analyser des images.")
uploaded_file = st.file_uploader("Choisissez un fichier image", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    # Display image dimensions and metadata
    st.write("### Informations sur l'image")
    st.write(f"Format de l'image: {image.format}")
    st.write(f"Mode de l'image: {image.mode}")
    st.write(f"Dimensions de l'image: {image.size[1]} x {image.size[0]} pixels")
    
    # Convert image to numpy array for processing
    img_array = np.array(image)

    st.write("### Options de traitement d'image")

    # Basic image processing: Convert to grayscale and edge detection
    col1, col2 = st.columns(2, gap="small")
    with col1:
        # Convert to a certain levels of gray with a slider
        gray_levels = st.slider("Niveaux de gris", min_value=2, max_value=256, value=128)
        gray_image = cv2.cvtColor(img_array, cv2.COLOR_BGR2GRAY)
        gray_image = cv2.convertScaleAbs(gray_image, alpha=(gray_levels / 256.0))
        st.image(gray_image, caption='Image en niveaux de gris', width = "content")

        # rotate image with a slider
        angle = st.slider("Rotation de l'image", min_value=0, max_value=360, value=0)
        (h, w) = img_array.shape[:2]
        center = (w // 2, h // 2)
        M = cv2.getRotationMatrix2D(center, angle, 1.0)
        rotated_image = cv2.warpAffine(img_array, M, (w, h))
        st.image(rotated_image, caption='Image tournée', width = "content")

    with col2:
        # Edge detection using Canny with adjustable thresholds values
        low_threshold = st.slider("Seuil des contours", min_value=0, max_value=255, value=100)
        edges = cv2.Canny(img_array, low_threshold, low_threshold * 2)
        st.image(edges, caption='Détection des contours', width = "content")

        # Zoom effect
        zoom_factor = st.slider("Facteur de zoom", min_value=1.0, max_value=5.0, value=1.0)
        h, w = img_array.shape[:2]
        center_x, center_y = w // 2, h // 2
        new_w, new_h = int(w / zoom_factor), int(h / zoom_factor)
        x1, y1 = center_x - new_w // 2, center_y - new_h // 2
        x2, y2 = center_x + new_w // 2, center_y + new_h // 2
        zoomed_image = img_array[y1:y2, x1:x2]
        zoomed_image = cv2.resize(zoomed_image, (w, h), interpolation=cv2.INTER_LINEAR)
        st.image(zoomed_image, caption='Image zoomée', width = "content")
else:
    st.write("Veuillez déposer une image pour l'analyser.")