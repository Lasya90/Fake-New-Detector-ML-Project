from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import re
import numpy as np

# ---------------------------------------------------
# Flask App
# ---------------------------------------------------

app = Flask(__name__)
CORS(app)

# ---------------------------------------------------
# Load Model & Vectorizer (ONLY ONE VECTORRIZER)
# ---------------------------------------------------

model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# ---------------------------------------------------
# Clean Text
# ---------------------------------------------------

def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

# ---------------------------------------------------
# Prediction Function
# ---------------------------------------------------

def predict_news(text):

    cleaned_text = clean_text(text)

    vectorized_text = vectorizer.transform([cleaned_text])

    score = model.decision_function(vectorized_text)[0]

    # Prediction

    prediction = "REAL" if score > 0 else "FAKE"

    # Confidence Level

    abs_score = abs(score)

    if abs_score > 2:
        confidence = "High"

    elif abs_score > 0.8:
        confidence = "Medium"

    else:
        confidence = "Low"

    return {
        "prediction": prediction
    }

# Home Route
# ---------------------------------------------------

@app.route("/")
def home():
    return "Fake News Detector Backend Running 🚀"

# ---------------------------------------------------
# Predict Route
# ---------------------------------------------------

@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "No JSON received"}), 400

        text = data.get("text", "").strip()

        if not text:
            return jsonify({"error": "Text is required"}), 400

        if len(text) < 20:
            return jsonify({"error": "Text too short"}), 400

        result = predict_news(text)

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ---------------------------------------------------
# Run Server
# ---------------------------------------------------

if __name__ == "__main__":
    print("🚀 Server running on http://127.0.0.1:5000")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )