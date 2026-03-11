# Dog Breed Classifier App

An ML-based dog breed classification project using **TensorFlow**, **FastAPI**, and **Flutter**.

## Features

- Upload dog images from gallery
- Capture dog images using camera
- Predict dog breed using a trained deep learning model
- Show confidence score
- Hide low-confidence predictions below 50%
- Display top-5 predictions

## Tech Stack

### Machine Learning
- TensorFlow / Keras
- Transfer Learning (InceptionV3)
- Python

### Backend
- FastAPI
- Uvicorn

### Mobile App
- Flutter
- Dart

## Project Structure

```bash
dog_breed_project/
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── label_classes.pkl
│
├── mobile_app/
│   └── dog_breed_app/
│
└── README.md
