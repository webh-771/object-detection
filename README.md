# Simple Object Detection App

A basic Streamlit web application that identifies objects in uploaded images using YOLOv8.

## Features

- Upload images (JPG, PNG, BMP formats)
- Automatic object detection using YOLOv8n model
- Simple text-based results showing detected objects
- Object counting for multiple instances

## Installation
   pip install streamlit ultralytics pillow opencv-python

## Usage
1. Run the app:
   streamlit run app.py
2. Open your browser (usually opens automatically)
3. Upload an image using the file uploader
4. View detected objects in a simple list format

## Requirements

- Python 3.7+
- Streamlit
- Ultralytics YOLOv8
- OpenCV
- Pillow

## Model

Uses YOLOv8n (nano) pre-trained model that can detect 80 different object classes from the COCO dataset including people, vehicles, animals, and household items.

## Example Output

<img width="1365" height="767" alt="Screenshot 2025-09-19 111636" src="https://github.com/user-attachments/assets/e7b1ca84-8a59-4654-9cdc-3d5ec33b1232" />
<img width="1365" height="767" alt="Screenshot 2025-09-19 111630" src="https://github.com/user-attachments/assets/c332e7c8-3bdb-41a6-9803-e46f7ba1fd0d" />

