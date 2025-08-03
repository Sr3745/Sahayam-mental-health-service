
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import json
import os
import random

app = Flask(__name__)
app.secret_key = "sahayam_mental_health_support"

# Create data directory if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# Load or create counselors data
def load_counselors():
    if os.path.exists('data/counselors.json'):
        with open('data/counselors.json', 'r') as f:
            return json.load(f)
    else:
        # Sample data
        counselors = [
            {
                "id": 1,
                "name": "Dr. Anita Menon",
                "specialization": "Depression and Anxiety",
                "location": "Thiruvananthapuram",
                "contact": "+91-9876543210",
                "is_free": True,
                "organization": "Kerala Mental Health Society"
            },
            {
                "id": 2,
                "name": "Dr. Rajesh Kumar",
                "specialization": "Adolescent Psychology",
                "location": "Kochi",
                "contact": "+91-9876543211",
                "is_free": True,
                "organization": "Government Medical College"
            },
            {
                "id": 3,
                "name": "Ms. Lakshmi Nair",
                "specialization": "Stress Management",
                "location": "Kozhikode",
                "contact": "+91-9876543212",
                "is_free": True,
                "organization": "Student Support Initiative"
            }
        ]
        with open('data/counselors.json', 'w') as f:
            json.dump(counselors, f)
        return counselors

# Load or create resources data
def load_resources():
    if os.path.exists('data/resources.json'):
        with open('data/resources.json', 'r') as f:
            return json.load(f)
    else:
        # Sample data
        resources = [
            {
                "id": 1,
                "title": "Coping with Exam Stress",
                "category": "Stress",
                "type": "Article",
                "content": "Exam stress is normal but can be managed with proper techniques...",
                "source": "Kerala Education Department"
            },
            {
                "id": 2,
                "title": "Understanding Depression in Students",
                "category": "Depression",
                "type": "Video",
                "content": "https://example.com/video1",
                "source": "Mental Health Foundation"
            },
            {
                "id": 3,
                "title": "Breathing Exercises for Anxiety",
                "category": "Anxiety",
                "type": "Guide",
                "content": "1. Sit comfortably with your back straight...",
                "source": "Wellness Initiative Kerala"
            }
        ]
        with open('data/resources.json', 'w') as f:
            json.dump(resources, f)
        return resources

# Load or create helplines data
def load_helplines():
    if os.path.exists('data/helplines.json'):
        with open('data/helplines.json', 'r') as f:
            return json.load(f)
    else:
        # Sample data
        helplines = [
            {
                "id": 1,
                "name": "DISHA Helpline",
                "number": "1056",
                "description": "24/7 mental health support by Kerala Government"
            },
            {
                "id": 2,
                "name": "Snehi",
                "number": "9582208181",
                "description": "Support for students facing anxiety and stress"
            },
            {
                "id": 3,
                "name": "iCall",
                "number": "9152987821",
                "description": "Psychosocial helpline by TISS"
            }
        ]
        with open('data/helplines.json', 'w') as f:
            json.dump(helplines, f)
        return helplines

# Routes
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/counselors')
def counselors_page():
    counselors = load_counselors()
    location = request.args.get('location')
    
    if location:
        counselors = [c for c in counselors if c['location'].lower() == location.lower()]
    
    return render_template('counselors.html', counselors=counselors)

@app.route('/resources')
def resources_page():
    resources = load_resources()
    category = request.args.get('category')
    
    if category:
        resources = [r for r in resources if r['category'].lower() == category.lower()]
    
    return render_template('resources.html', resources=resources)

@app.route('/emergency')
def emergency_page():
    helplines = load_helplines()
    return render_template('emergency.html', helplines=helplines)

@app.route('/chatbot')
def chatbot_page():
    return render_template('chatbot.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '').lower()
    
    # Simple response system - this would be replaced with a more sophisticated AI in production
    responses = {
        "anxious": "It's normal to feel anxious sometimes. Try deep breathing: breathe in for 4 seconds, hold for 4, and exhale for 6.",
        "sad": "I'm sorry you're feeling sad. Remember that emotions are temporary and it's okay to reach out for help.",
        "stressed": "Stress can be overwhelming. Consider taking short breaks, practicing mindfulness, or talking to someone you trust.",
        "exam": "Exam pressure is common. Break your study into small chunks and reward yourself after completing tasks.",
        "help": "If you need immediate help, please use our Emergency button to contact a helpline.",
        "suicide": "If you're having thoughts of harming yourself, please call DISHA helpline at 1056 immediately. You matter."
    }
    
    for keyword, response in responses.items():
        if keyword in user_message:
            return jsonify({"response": response})
    
    return jsonify({"response": "I'm here to listen. Can you tell me more about how you're feeling?"})

@app.route('/workshops')
def workshops_page():
    # In a real app, these would be loaded from a database
    workshops = [
        {
            "title": "Managing Academic Pressure",
            "date": "2023-07-15",
            "location": "Online Webinar",
            "description": "Learn effective strategies to handle academic stress."
        },
        {
            "title": "Mental Health Awareness for Parents",
            "date": "2023-07-22",
            "location": "Govt. Higher Secondary School, Trivandrum",
            "description": "Helping parents understand teen mental health issues."
        }
    ]
    return render_template('workshops.html', workshops=workshops)

@app.route('/parents')
def parents_page():
    return render_template('parents.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
