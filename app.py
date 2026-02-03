from flask import Flask, request, jsonify
from llm_explainer import explain_scam
from flask_cors import CORS
import joblib
import re
import os

app = Flask(__name__)
CORS(app)

# Absolute paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = joblib.load(os.path.join(BASE_DIR, "model", "scam_model.pkl"))
vectorizer = joblib.load(os.path.join(BASE_DIR, "model", "vectorizer.pkl"))


def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"[^a-z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


@app.route("/analyze", methods=["POST"])
def analyze_message():
    data = request.get_json(silent=True)

    if not data or "message" not in data:
        return jsonify({"error": "Invalid JSON input"}), 400

    message = data["message"]

    if not message.strip():
        return jsonify({"error": "Empty message"}), 400

    cleaned = clean_text(message)
    vector = vectorizer.transform([cleaned])

    prediction = model.predict(vector)[0]
    probability = model.predict_proba(vector)[0][prediction]

    if prediction == 1:
        explanation, advice = explain_scam(message)
    else:
        explanation = "This message does not match common scam patterns."
        advice = ["No action required"]

    result = {
        "label": "Scam" if prediction == 1 else "Legit",
        "confidence": round(probability * 100, 2),
        "explanation": explanation,
        "advice": advice
    }

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
