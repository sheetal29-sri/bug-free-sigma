import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from doctor_engine import analyze_symptoms

load_dotenv()
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.post("/api/analyze")
def analyze():
    data = request.get_json(silent=True) or {}
    symptoms = (data.get("symptoms") or "").strip()
    age = (data.get("age") or "").strip()
    duration = (data.get("duration") or "").strip()

    if not symptoms:
        return jsonify({"error": "Please describe your symptoms."}), 400

    return jsonify(analyze_symptoms(symptoms, age, duration))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=True)
