# 📌 YOLOv8 Object Detection App

A simple and interactive object detection web app built using YOLOv8, allowing users to detect objects from uploaded images or webcam input.

---

## 🚀 Features

- 📷 Upload images for object detection  
- 🎥 Capture images using webcam  
- 🧠 Detects 80+ object classes (COCO dataset)  
- 🖼️ Displays bounding boxes with labels  
- ⚡ Fast inference using lightweight YOLOv8 model  
- 🌐 Interactive UI using Streamlit / Gradio  

---

## 🛠️ Tech Stack

- Python  
- YOLOv8 (Ultralytics)  
- OpenCV  
- NumPy  
- Streamlit / Gradio  
- PIL (Python Imaging Library)  

## 🧠 How It Works

1. Loads pre-trained YOLOv8 model (yolov8n.pt)  
2. Takes input (image upload or webcam capture)  
3. Converts image to NumPy array  
4. Runs object detection using YOLO  
5. Draws bounding boxes and labels  
6. Displays results in the UI  

---

## 📸 Sample Output

Detects objects like:
- Person  
- Car  
- Dog  
- Chair  
(and 80+ more classes)

---

## ⚠️ Limitations

- Not continuous real-time video streaming (frame-based detection only)  
- Performance depends on system hardware  
- Uses pre-trained model (no custom training)  

---

## 🚀 Future Improvements

- Add real-time video detection (OpenCV)  
- Deploy on cloud (Render / AWS / Hugging Face Spaces)  
- Train on custom datasets  
- Improve UI/UX  
- Convert into full-stack application  


Give it a ⭐ on GitHub!
