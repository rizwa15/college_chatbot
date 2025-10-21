import json
import re
import random

# Load FAQ data
def load_faq_data():
    with open("faq_data.json", "r", encoding="utf-8") as f:
        return json.load(f)

faq_data = load_faq_data()

# Small talk responses (general conversation)
SMALL_TALK = {
    "greeting": [
        "Hello! 👋 How can I help you today?",
        "Hi there! Ask me anything about the college — admissions, courses, placements, and more.",
        "Hey! I'm the college info assistant. What would you like to know?"
    ],
    "thanks": [
        "You're welcome! Happy to help 😊",
        "No problem — glad it helped!",
        "Anytime! If you have more questions, just ask."
    ],
    "how_are_you": [
        "I'm a chatbot — always ready to help! How are you?",
        "Doing great! How can I assist you today?"
    ],
    "bye": [
        "Goodbye! Wish you the best with your studies 🎓",
        "See you! If you need anything else, come back anytime.",
        "Bye! Have a great day."
    ],
    "joke": [
        "Why did the computer get cold? Because it left its Windows open 😄",
        "Why do programmers prefer dark mode? Because light attracts bugs!"
    ]
}

# Intent keyword groups (map common phrases to faq keys)
INTENT_KEYWORDS = {
    "courses": ["course", "courses", "program", "programs", "degree", "degrees", "what do you offer", "branches", "specialization"],
    "admission": ["admission", "apply", "application", "how to apply", "admit", "admissions", "eligibility"],
    "eligibility": ["eligibility", "eligible", "who can apply", "requirements"],
    "fees": ["fee", "fees", "tuition", "cost", "price", "how much"],
    "scholarship": ["scholarship", "scholarships", "financial aid", "bursary"],
    "placement": ["placement", "placements", "recruiters", "companies", "internship", "internships", "placement cell"],
    "library": ["library", "books", "journals", "e-resources", "reading"],
    "hostel": ["hostel", "accommodation", "rooms", "mess"],
    "transport": ["bus", "transport", "commute", "shuttle"],
    "contact": ["contact", "phone", "email", "reach", "how to contact", "office"],
    "events": ["event", "fest", "workshop", "seminar", "conference"],
    "exam": ["exam", "examination", "schedule", "semester", "syllabus"],
    "results": ["result", "marks", "grade", "score"],
    "campus_facilities": ["cafeteria", "sports", "lab", "auditorium", "gym", "health"],
    "how_to_apply": ["how to apply", "application form", "apply online", "register", "application"],
    "visit_campus": ["visit", "tour", "open day", "campus visit"],
    "financial_aid": ["aid", "financial aid", "loan", "support", "concession"],
    "projects": ["project", "final year project", "fyp", "project guide"],
    "research": ["research", "publications", "papers", "journal"]
}

# Generic fallback replies (when user asks non-college things)
GENERIC_CHAT = [
    "I can help with college-related info (courses, admissions, fees, placements). For general chit-chat, I can say hi, tell a joke, or listen!",
    "I specialize in college information. If you want a fun break, ask me to tell a joke or say hi!",
    "I focus on college details, but I'm happy to chat briefly. Try asking about courses, admissions, placements, or say 'tell me a joke'."
]

# Basic normalization
def normalize(text):
    return text.strip().lower()

# Check for small talk
def check_small_talk(text):
    t = text.lower()
    if any(g in t for g in ["hi", "hello", "hey", "good morning", "good evening"]):
        return random.choice(SMALL_TALK["greeting"])
    if any(g in t for g in ["thank", "thanks", "thx"]):
        return random.choice(SMALL_TALK["thanks"])
    if any(g in t for g in ["how are you", "how r you", "how are u"]):
        return random.choice(SMALL_TALK["how_are_you"])
    if any(g in t for g in ["bye", "goodbye", "see you", "ttyl"]):
        return random.choice(SMALL_TALK["bye"])
    if "joke" in t:
        return random.choice(SMALL_TALK["joke"])
    return None

# Primary function to determine response
def get_response(user_input):
    text = normalize(user_input)

    # If empty
    if not text:
        return "Please type a message so I can help you."

    # Small talk check
    small = check_small_talk(text)
    if small:
        return small

    # Direct keyword lookup (exact keys in faq_data)
    for key in faq_data.keys():
        if re.search(r"\b" + re.escape(key) + r"\b", text):
            return faq_data[key]

    # Intent keyword mapping
    for intent, keywords in INTENT_KEYWORDS.items():
        for kw in keywords:
            if kw in text:
                # if our intent exists in faq_data
                if intent in faq_data:
                    return faq_data[intent]
                # else some intents map to other keys
                # fallback to generic if not present
                return faq_data.get(intent, random.choice(GENERIC_CHAT))

    # If user asks something outside college scope (detect personal questions / weather / random)
    # Very simple heuristics:
    if any(w in text for w in ["weather", "time", "date", "who are you", "your name", "what is your name", "love", "esoteric"]):
        return random.choice(GENERIC_CHAT)

    # If still nothing matched, return helpful fallback + guidance
    fallback_phrases = [
        "I don't have that specific information. You can contact the college office at +91-9876543210 or email info@college.edu.in.",
        "Sorry — I don't know the answer to that. Try asking about courses, admissions, fees, placements, or library details.",
        "I can help with admissions, courses, placements, hostels, and campus facilities. What would you like to know?"
    ]
    return random.choice(fallback_phrases)
