import os
import requests

EMERGENCY_TERMS = {
    "severe chest pain",
    "difficulty breathing",
    "can't breathe",
    "cannot breathe",
    "blue lips",
    "fainting",
    "unconscious",
    "seizure",
    "heavy bleeding",
    "vomiting blood",
    "coughing blood",
    "stroke",
    "face drooping",
    "slurred speech",
    "anaphylaxis",
    "suicidal",
    "suicide",
}

def emergency_check(text):
    lower = text.lower()
    return [term for term in EMERGENCY_TERMS if term in lower]

def local_guidance(symptoms):
    text = symptoms.lower()
    tips = []

    if any(x in text for x in ["fever", "temperature"]):
        tips.append("Rest, drink fluids, and monitor your temperature.")
    if any(x in text for x in ["cough", "sore throat", "cold"]):
        tips.append("Stay hydrated and avoid smoke and other irritants.")
    if any(x in text for x in ["headache", "migraine"]):
        tips.append("Rest in a quiet environment, hydrate, and monitor whether the headache worsens.")
    if any(x in text for x in ["vomit", "diarrhea", "loose motion"]):
        tips.append("Take small, frequent sips of fluid to reduce dehydration risk.")

    return tips or ["Rest, stay hydrated, and monitor how your symptoms change."]

def ask_ai(symptoms, age, duration):
    key = os.getenv("OPENROUTER_API_KEY")
    if not key:
        return None

    model = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
    prompt = f"""You are a health-information assistant, not a doctor.
Age: {age or 'not provided'}
Duration: {duration or 'not provided'}
Symptoms: {symptoms}

Give concise general health information. Include a short summary, possible causes
as possibilities only, useful follow-up questions, general guidance, and when to
seek professional care. Do not diagnose, prescribe medicines, or provide dosage.
If the symptoms may be urgent, recommend prompt professional evaluation."""

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json",
                "HTTP-Referer": os.getenv("APP_URL", "http://localhost:5000"),
                "X-Title": "AI Doctor Helper",
            },
            json={
                "model": model,
                "messages": [
                    {
                        "role": "system",
                        "content": "Provide safe, general health information.",
                    },
                    {"role": "user", "content": prompt},
                ],
                "temperature": 0.2,
            },
            timeout=30,
        )
        response.raise_for_status()
        return {"ai_response": response.json()["choices"][0]["message"]["content"]}
    except Exception:
        return {"ai_error": "AI service is unavailable; showing local safety guidance."}

def analyze_symptoms(symptoms, age="", duration=""):
    matches = emergency_check(symptoms)

    result = {
        "summary": "This tool provides general health information and is not a medical diagnosis.",
        "possible_causes": [],
        "guidance": local_guidance(symptoms),
        "questions_to_consider": [
            "When did the symptoms start?",
            "Are they improving, worsening, or staying the same?",
            "Do you have existing medical conditions or take regular medicines?",
        ],
        "when_to_seek_care": "Seek medical advice if symptoms persist, worsen, or concern you.",
        "emergency": bool(matches),
        "emergency_matches": matches,
    }

    if matches:
        result["when_to_seek_care"] = (
            "Some entered symptoms may be emergency warning signs. Seek urgent medical "
            "attention or contact your local emergency service, especially if symptoms are severe."
        )

    ai = ask_ai(symptoms, age, duration)
    if ai:
        result.update(ai)

    return result
