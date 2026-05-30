# Fake News Detection using Machine Learning

## Overview

This project is a machine learning-based web application that classifies news articles as REAL or FAKE. It uses Natural Language Processing techniques to analyze text and predict whether the given news is trustworthy or misleading.

The system is built with a lightweight ML model and integrated into a Flask web application for real-time prediction.

---

## Features

- Classifies news as REAL or FAKE
- Real-time prediction through web interface
- Simple and interactive UI
- Fast response using lightweight ML model
- Trained on large dataset (WELFake)

---

## Tech Stack

### Backend
- Python
- Flask
- Flask-CORS

### Machine Learning
- Scikit-learn
- Pandas
- NumPy
- TF-IDF Vectorizer
- Passive Aggressive Classifier
- Joblib

### Frontend
- HTML
- CSS
- JavaScript

---

## Dataset

- Name: WELFake Dataset  
- Source: Kaggle  
- Contains labeled real and fake news articles  
- Size: 70,000+ samples  

---

## Project Workflow

1. Load dataset using Pandas  
2. Clean and preprocess text data  
3. Convert text into numerical features using TF-IDF Vectorizer  
4. Split dataset into training and testing sets  
5. Train model using Passive Aggressive Classifier  
6. Evaluate model accuracy  
7. Save trained model using Joblib  
8. Build Flask API for prediction  
9. Create frontend interface  
10. Connect frontend with backend API  
11. Display prediction result in real time  

---

## Model Details

- Model Used: Passive Aggressive Classifier  
- Feature Extraction: TF-IDF Vectorizer  

### Why this model?

This model is chosen because it is efficient for text classification problems and works well on large datasets with fast training time.

---

## Note on BERT

BERT (Transformer-based deep learning model) was initially considered for this project. However, due to low system storage and hardware limitations, it was not used. Instead, a lightweight machine learning model was implemented.

---

## Accuracy

The model achieves an accuracy of approximately 94% to 97% depending on the dataset split and training conditions.

---

## Project Structure
