from flask import Flask, render_template, request, jsonify
from googletrans import Translator
from langdetect import detect
import spacy
from datetime import datetime
import os

app = Flask(__name__)

# Load NLP model
nlp = spacy.load("en_core_web_sm")

# Translator
translator = Translator()

# Contact details
CONTACT = {
    "department": "Central City Police Department",
    "phone": "+91 98765 43210",
    "email": "contact@centralpolice.gov.in",
    "address": "12 Police Headquarters Rd, Central City, State, India",
    "non_emergency": "112"
}


@app.route('/')
def home():
    return render_template('index.html', contact=CONTACT)


@app.route('/generate', methods=['POST'])
def generate():

    complaint = request.form.get('complaint', '').strip()

    if not complaint:
        return render_template(
            'result.html',
            letter="No complaint entered.",
            category="Invalid",
            urgent=False,
            contact=CONTACT
        )

    # Language Detection
    try:
        lang = detect(complaint)
    except:
        lang = "en"

    # Translation
    try:
        translated = translator.translate(complaint, dest='en')
        english_text = translated.text
    except:
        english_text = complaint

    # NLP Processing
    doc = nlp(english_text)

    # Extract Location
    locations = []

    for ent in doc.ents:
        if ent.label_ == "GPE":
            locations.append(ent.text)

    location = locations[0] if locations else "Not Specified"

    # Current Date
    formatted_date = datetime.now().strftime("%d-%m-%Y")

    # Complaint Category Detection
    category = "General Complaint"
    urgent = False

    text = english_text.lower()

    if any(word in text for word in ["theft", "stolen", "phone", "wallet", "bike"]):
        category = "Theft"

    elif any(word in text for word in ["harass", "threat", "abuse"]):
        category = "Harassment"
        urgent = True

    elif any(word in text for word in ["cyber", "hack", "fraud", "otp", "online scam"]):
        category = "Cybercrime"

    elif any(word in text for word in ["missing", "kidnap", "lost child"]):
        category = "Missing Person"
        urgent = True

    elif any(word in text for word in ["attack", "violence", "assault", "fight"]):
        category = "Physical Assault"
        urgent = True

    elif any(word in text for word in ["accident", "road", "vehicle"]):
        category = "Accident Report"

    # Formal Complaint Letter
    complaint_letter = f"""
To,
The Station House Officer,
Police Station {location}

Date: {formatted_date}

Subject: Complaint regarding {category}

Respected Sir/Madam,

I respectfully submit that {english_text}.

I request you to kindly register my complaint and take necessary legal action regarding this matter as per law.

I would be grateful if the matter is investigated at the earliest and suitable action is initiated against the concerned persons.

This complaint is being submitted for your kind consideration and immediate action.

Thanking you.

Yours faithfully,
XXXXXXXXXX
"""

    return render_template(
        'result.html',
        letter=complaint_letter,
        category=category,
        urgent=urgent,
        contact=CONTACT
    )


@app.route('/contact')
def contact_api():
    return jsonify(CONTACT)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)