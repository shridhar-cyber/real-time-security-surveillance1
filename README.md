# REAL TIME SECURITY SURVILLANCE SYSTEM

#Project Overview
-This project implements a real-time security surveillance system capable of detecting people and common objects from live video streams. The system uses a webcam or CCTV feed as input and performs object detection using a lightweight deep learning model. The detected results are displayed live through a web-based interface.

-The main objective of this project is to demonstrate how computer vision and deep learning can be applied to real-time monitoring and security applications.

# Technologies used:
- Python – Core programming language
- YOLOv8 – Object detection model
- OpenCV – Video processing and camera handling
- Flask – Web application framework
- NumPy – Numerical operations

# System Workflow
1. Capture live video frames from the camera
2. Process frames using the YOLOv8 object detection model
3. Draw bounding boxes and labels on detected objects
4. Stream the processed video to a web browser using Flask

# Project Structure:
|
|-app.py #flask operation
|-detect.py # Object detection and video processing
|-requirements.txt # Project dependencies
|-README.md # Project documentation
|-models/ # YOLO model files

# Steps:
1. cd security_survillance

2. python -m venv venv

3. venv\Scripts\activate

4. pip install -r requirements.txt

5. python app.py

# conclusion:
This project demonstrates a complete end-to-end real-time object detection pipeline suitable for security surveillance applications.

# author:
Developed by Shridhar
