# 🩺 AI Doctor Helper

A beginner-friendly Flask + JavaScript health-information project that accepts symptom descriptions and returns general guidance.

## Important safety note

This is an educational software project. It is **not a doctor, diagnostic system, or emergency service**. It must not be used to make medical decisions, and it does not prescribe medicines or dosages.

## Features

- Symptom input
- Age and symptom-duration fields
- Emergency warning-term screening
- Basic local health guidance
- Optional AI response through OpenRouter
- Responsive web interface
- Safety disclaimer
- JSON API endpoint

## Project structure

```text
ai-doctor-helper/
├── app.py
├── doctor_engine.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── app.js
    └── style.css
```

## How it works

1. The user enters symptoms.
2. JavaScript sends the information to Flask using `/api/analyze`.
3. Flask calls the safety and guidance engine.
4. The engine checks for emergency warning terms.
5. If an OpenRouter API key is configured, an AI model can provide general health information.
6. The backend returns JSON.
7. JavaScript displays the result.

## Run locally

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env`.

Run:

```bash
python app.py
```

Then open:

```text
http://localhost:5000
```

## Optional AI configuration

Put your OpenRouter key in `.env`:

```text
OPENROUTER_API_KEY=your_key_here
OPENROUTER_MODEL=openai/gpt-4o-mini
APP_URL=http://localhost:5000
PORT=5000
```

Never commit `.env` to GitHub. The `.gitignore` file already excludes it.

## Viva / teacher explanation

**Problem:** People often want basic information about symptoms and do not know what information to consider before contacting a healthcare professional.

**Solution:** This project provides a simple web interface where users enter symptoms. A Flask backend processes the request, performs a basic safety check, and optionally sends the request to an AI model for general health information.

**Frontend:** HTML, CSS and JavaScript.

**Backend:** Python Flask.

**AI layer:** OpenRouter can connect the application to a language model.

**Safety layer:** Emergency warning terms are checked before returning normal guidance. The application also avoids diagnosis, prescriptions and medication dosages.

**API:** `/api/analyze` accepts JSON containing symptoms, age and duration and returns JSON.

**Why Flask?** Flask is lightweight, easy to understand, and suitable for a small Python web API.

## Possible future improvements

- Add a database for anonymized sessions
- Add structured symptom categories
- Add multilingual support
- Add authentication
- Add automated tests
- Add a stronger clinical safety review
- Add deployment using Docker or a cloud platform
