from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3
import re
from werkzeug.security import generate_password_hash, check_password_hash
from recommendation_engine import get_recommendations

app = Flask(__name__)
CORS(app)

CAREER_KEYWORDS = {
    'doctor': ['Medical Doctor', 'Physician', 'Clinical Officer'],
    'physician': ['Medical Doctor'],
    'nurse': ['Nurse', 'Registered Nurse'],
    'nursing': ['Nurse'],
    'dentist': ['Dentist'],
    'pharmacist': ['Pharmacist'],
    'vet': ['Veterinary Doctor'],
    'veterinarian': ['Veterinary Doctor'],
    'teacher': ['Primary School Teacher', 'Secondary School Teacher', 'University Lecturer'],
    'professor': ['University Lecturer'],
    'lawyer': ['Lawyer'],
    'attorney': ['Lawyer'],
    'accountant': ['Accountant'],
    'cpa': ['Accountant'],
    'developer': ['Software Developer', 'Web Developer', 'Mobile App Developer'],
    'programmer': ['Software Developer'],
    'coder': ['Software Developer'],
    'engineer': ['Software Developer', 'Civil Engineer', 'Electrical Engineer', 'Mechanical Engineer'],
    'designer': ['Graphic Designer', 'UI/UX Designer', 'Motion Graphics Designer'],
    'analyst': ['Data Analyst', 'Business Analyst', 'Financial Analyst'],
    'manager': ['Project Manager', 'Product Manager', 'Marketing Manager'],
    'sales': ['Sales Representative', 'Business Development Manager'],
    'marketing': ['Digital Marketer', 'Marketing Manager', 'Social Media Manager'],
    'writer': ['Technical Writer', 'Copywriter', 'Journalist', 'Content Creator'],
    'artist': ['Graphic Designer', 'Animator', 'Photographer'],
    'chef': ['Chef', 'Cook'],
    'pilot': ['Airline Pilot'],
    'driver': ['Logistics Coordinator', 'Truck Driver'],
    'help sick': ['Nurse', 'Medical Doctor', 'Clinical Officer', 'Caregiver'],
    'help people': ['Social Worker', 'Nurse', 'Counselor', 'Teacher', 'Psychologist'],
    'build websites': ['Web Developer', 'Front-End Developer', 'Full-Stack Developer'],
    'make apps': ['Mobile App Developer', 'Software Developer'],
    'work with data': ['Data Analyst', 'Data Scientist', 'Business Intelligence Analyst'],
    'draw': ['Graphic Designer', 'Illustrator', 'Animator'],
    'teach': ['Teacher', 'Corporate Trainer', 'University Lecturer'],
    'fix computers': ['IT Support Specialist', 'Systems Administrator'],
    'protect nature': ['Conservationist', 'Environmental Scientist', 'Forestry Officer'],
    'work with animals': ['Veterinary Doctor', 'Animal Scientist', 'Wildlife Officer', 'Zoologist'],
    'work outside': ['Agricultural Officer', 'Forestry Officer', 'Wildlife Officer', 'Civil Engineer', 'Surveyor'],
}

GREETING_PATTERNS = ['hello', 'hi', 'hey', 'greetings', 'good morning', 'good afternoon', 'good evening']
HELP_PATTERNS = ['help', 'what can you do', 'how do you work', 'what do you do']

def get_db_connection():
    conn = sqlite3.connect('career_system.db')
    conn.row_factory = sqlite3.Row
    return conn

def find_career_by_keywords(message):
    message_lower = message.lower()
    
    for keyword, careers in CAREER_KEYWORDS.items():
        if keyword in message_lower:
            return careers[0]
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT title, description, required_skills FROM careers")
    all_careers = cursor.fetchall()
    conn.close()
    
    for career in all_careers:
        title_words = career['title'].lower().split()
        for word in title_words:
            if len(word) > 3 and word in message_lower:
                return career['title']
    
    return None

def get_career_info(career_title):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM careers WHERE LOWER(title) = LOWER(?)", (career_title,))
    career = cursor.fetchone()
    
    if not career:
        cursor.execute("SELECT * FROM careers WHERE LOWER(title) LIKE LOWER(?)", (f'%{career_title}%',))
        career = cursor.fetchone()
    
    conn.close()
    return career

@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
    education = data.get('education')

    if not all([name, email, password]):
        return jsonify({"error": "Missing fields"}), 400

    hashed_password = generate_password_hash(password)

    conn = get_db_connection()
    try:
        conn.execute('INSERT INTO users (name, email, password, education_level) VALUES (?, ?, ?, ?)',
                     (name, email, hashed_password, education))
        conn.commit()
    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 409
    finally:
        conn.close()

    return jsonify({"message": "User registered successfully!"}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
    conn.close()

    if user and check_password_hash(user['password'], password):
        return jsonify({
            "message": "Login successful",
            "user": {"id": user['id'], "name": user['name']}
        }), 200
    else:
        return jsonify({"error": "Invalid email or password"}), 401

@app.route('/api/recommend', methods=['POST'])
def recommend():
    data = request.get_json()
    user_skills = data.get('skills', '')
    user_id = data.get('user_id')
    
    if not user_skills:
        return jsonify({"error": "No skills provided"}), 400
    
    recommendations = get_recommendations(user_skills)
    
    if user_id and recommendations:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('INSERT INTO recommendation_history (user_id, search_query) VALUES (?, ?)',
                       (user_id, user_skills))
        
        history_id = cursor.lastrowid
        
        for rec in recommendations:
            cursor.execute('INSERT INTO history_careers (history_id, career_title, match_score) VALUES (?, ?, ?)',
                           (history_id, rec['title'], rec['score']))
        
        conn.commit()
        conn.close()
    
    return jsonify(recommendations)

@app.route('/api/stats', methods=['GET'])
def stats():
    conn = get_db_connection()
    count = conn.execute('SELECT count(*) FROM careers').fetchone()[0]
    conn.close()
    return jsonify({"total_careers": count})

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message', '').lower().strip()
    
    clean_message = re.sub(r'[^\w\s]', '', user_message)
    
    if any(greet in clean_message for greet in GREETING_PATTERNS):
        return jsonify({
            "response": "Hello! I am your GVCBS Career Assistant. I can tell you about careers, required skills, or help you find your perfect match. Try asking 'What does a doctor do?' or 'Tell me about software development'."
        })
    
    if any(help_phrase in clean_message for help_phrase in HELP_PATTERNS):
        return jsonify({
            "response": "I can help you with:\n• Career descriptions (e.g., 'What does a nurse do?')\n• Required skills (e.g., 'What skills do I need for engineering?')\n• Career recommendations (use the 'Get Recommendations' feature)\n• General career advice\n\nWhat would you like to know?"
        })
    
    description_patterns = [
        r'what do(?:es)?\s+(\w+(?:\s+\w+)?)\s+do',
        r'tell me about\s+(\w+(?:\s+\w+)?)',
        r'what is\s+(?:a|an)?\s*(\w+(?:\s+\w+)?)',
        r'who is\s+(?:a|an)?\s*(\w+(?:\s+\w+)?)',
    ]
    
    for pattern in description_patterns:
        match = re.search(pattern, clean_message)
        if match:
            search_term = match.group(1).strip()
            career_info = get_career_info(search_term)
            
            if career_info:
                return jsonify({
                    "response": f"{career_info['title']}\n\n{career_info['description']}\n\nKey Skills: {career_info['required_skills']}\n\nWant to know how to become one? Just ask!"
                })
    
    found_career = find_career_by_keywords(clean_message)
    if found_career:
        career_info = get_career_info(found_career)
        if career_info:
            return jsonify({
                "response": f"Based on your interest, you might like {career_info['title']}!\n\n{career_info['description']}\n\nSkills needed: {career_info['required_skills']}"
            })
    
    if any(word in clean_message for word in ['skill', 'need', 'require', 'learn']):
        return jsonify({
            "response": "I can help with skills! Try the 'Get Recommendations' feature above - just describe what you enjoy doing, and I'll match you with careers that fit your skills."
        })
    
    return jsonify({
        "response": "I'm not sure I understood that. Try asking:\n• 'What does a [career] do?'\n• 'Tell me about [career]'\n• Or use the recommendation feature to find your match!\n\nAvailable careers include: Medical Doctor, Nurse, Software Developer, Data Analyst, Graphic Designer, and 150+ more!"
    })

@app.route('/api/user/profile', methods=['GET'])
def get_user_profile():
    user_id = request.args.get('user_id')
    if not user_id:
        return jsonify({"error": "User ID required"}), 400
    
    conn = get_db_connection()
    user = conn.execute('SELECT id, name, email, education_level FROM users WHERE id = ?', 
                       (user_id,)).fetchone()
    
    if not user:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    
    history_count = conn.execute('SELECT COUNT(*) FROM recommendation_history WHERE user_id = ?', 
                                  (user_id,)).fetchone()[0]
    
    saved_count = conn.execute('SELECT COUNT(*) FROM saved_careers WHERE user_id = ?', 
                                (user_id,)).fetchone()[0]
    
    conn.close()
    
    return jsonify({
        "user": {
            "id": user['id'],
            "name": user['name'],
            "email": user['email'],
            "education_level": user['education_level']
        },
        "stats": {
            "total_searches": history_count,
            "saved_careers": saved_count
        }
    })

@app.route('/api/user/history', methods=['GET'])
def get_user_history():
    user_id = request.args.get('user_id')
    if not user_id:
        return jsonify({"error": "User ID required"}), 400
    
    conn = get_db_connection()
    
    history = conn.execute('''
        SELECT h.id, h.search_query, h.timestamp,
               GROUP_CONCAT(hc.career_title || ':' || ROUND(hc.match_score*100,0)) as careers
        FROM recommendation_history h
        LEFT JOIN history_careers hc ON h.id = hc.history_id
        WHERE h.user_id = ?
        GROUP BY h.id
        ORDER BY h.timestamp DESC
        LIMIT 20
    ''', (user_id,)).fetchall()
    
    conn.close()
    
    history_list = []
    for row in history:
        careers = []
        if row['careers']:
            for career_str in row['careers'].split(','):
                if ':' in career_str:
                    title, score = career_str.split(':')
                    careers.append({"title": title, "score": int(score)})
        
        history_list.append({
            "id": row['id'],
            "query": row['search_query'],
            "timestamp": row['timestamp'],
            "careers": careers
        })
    
    return jsonify({"history": history_list})

@app.route('/api/user/saved', methods=['GET', 'POST', 'DELETE'])
def manage_saved_careers():
    user_id = request.args.get('user_id') or request.json.get('user_id')
    
    if not user_id:
        return jsonify({"error": "User ID required"}), 400
    
    conn = get_db_connection()
    
    if request.method == 'GET':
        saved = conn.execute('''
            SELECT career_title, career_description, career_url, match_score, saved_at, notes
            FROM saved_careers
            WHERE user_id = ?
            ORDER BY saved_at DESC
        ''', (user_id,)).fetchall()
        
        conn.close()
        
        return jsonify({
            "saved_careers": [{
                "title": row['care_title'],
                "description": row['career_description'],
                "url": row['career_url'],
                "match_score": row['match_score'],
                "saved_at": row['saved_at'],
                "notes": row['notes']
            } for row in saved]
        })
    
    elif request.method == 'POST':
        data = request.get_json()
        
        try:
            conn.execute('''
                INSERT INTO saved_careers (user_id, career_title, career_description, career_url, match_score, notes)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (user_id, data['title'], data.get('description', ''), 
                  data.get('url', ''), data.get('match_score', 0), data.get('notes', '')))
            conn.commit()
            conn.close()
            return jsonify({"message": "Career saved successfully!"}), 201
            
        except sqlite3.IntegrityError:
            conn.close()
            return jsonify({"error": "Career already saved"}), 409
    
    elif request.method == 'DELETE':
        career_title = request.args.get('career_title')
        if not career_title:
            return jsonify({"error": "Career title required"}), 400
        
        conn.execute('DELETE FROM saved_careers WHERE user_id = ? AND career_title = ?',
                     (user_id, career_title))
        conn.commit()
        conn.close()
        return jsonify({"message": "Career removed from saved"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)