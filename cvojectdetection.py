import streamlit as st
from ultralytics import YOLO
from PIL import Image
import numpy as np
import cv2

st.set_page_config(
    page_title="Simple Object Detection",
    page_icon="👁️",
    layout="centered"
)

@st.cache_resource
def load_model():
    """Load YOLOv8 model"""
    return YOLO('yolov8n.pt')

def detect_objects(image, model):
    """Detect objects in image"""
    image_cv2 = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
    
    results = model(image_cv2)
    
    detected_objects = []
    if results[0].boxes is not None:
        for box in results[0].boxes:
            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            confidence = float(box.conf[0])
            detected_objects.append((class_name, confidence))
    
    return detected_objects

def main():
    st.title("👁️ What's in this image?")
    st.write("Upload an image and I'll tell you what objects I can see!")
    
    model = load_model()
    
    uploaded_file = st.file_uploader(
        "Choose an image:",
        type=["jpg", "jpeg", "png", "bmp"]
    )
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Your Image", use_container_width=True)
        
        with st.spinner("Looking at your image..."):
            detected_objects = detect_objects(image, model)
        
        if detected_objects:
            st.success("Here's what I found:")
            
            object_counts = {}
            for obj, conf in detected_objects:
                if obj in object_counts:
                    object_counts[obj] += 1
                else:
                    object_counts[obj] = 1
            
            for obj, count in object_counts.items():
                if count == 1:
                    st.write(f"• **{obj}**")
                else:
                    st.write(f"• **{obj}** ({count} found)")
                    
        else:
            st.info("I couldn't find any objects in this image. Try a different photo!")

if __name__ == "__main__":
    main()
