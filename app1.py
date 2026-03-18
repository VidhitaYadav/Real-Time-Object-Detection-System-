import streamlit as st
import numpy as np
import cv2
from ultralytics import YOLO
from PIL import Image

# Title and description
st.title("YOLOv8 Object Detection App")
st.write(
    "Upload an image or use your webcam to detect objects in real-time using YOLOv8."
)

# Load the YOLOv8 model (nano for speed)
@st.cache_resource
def load_model():
    return YOLO("yolov8n.pt")
model = load_model()

# Choose input source
source = st.radio("Choose input source:", ["Image Upload", "Webcam"])

# Image upload section
if source == "Image Upload":
    uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        img_array = np.array(image)
        results = model(img_array)
        result_img = results[0].plot()  # Draw bounding boxes and labels
        st.image(result_img, caption="Detection Result", use_column_width=True)

# Webcam section
if source == "Webcam":
    picture = st.camera_input("Capture an image from your webcam")
    if picture is not None:
        img = Image.open(picture)
        img_array = np.array(img)
        results = model(img_array)
        result_img = results[0].plot()
        st.image(result_img, caption="Detection Result", use_column_width=True)
