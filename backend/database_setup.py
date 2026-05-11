import sqlite3

def create_database():
    conn = sqlite3.connect('career_system.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        education_level TEXT,
        skills TEXT
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS careers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT NOT NULL,
        required_skills TEXT NOT NULL
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS resources (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        career_id INTEGER,
        url TEXT NOT NULL,
        description TEXT,
        FOREIGN KEY (career_id) REFERENCES careers (id)
    )
    ''')

    cursor.execute("SELECT count(*) FROM careers")
    if cursor.fetchone()[0] == 0:
        sample_careers = [
            ('Software Developer', 'Builds and maintains software applications.', 'Python, JavaScript, React, SQL, Git'),
            ('Data Analyst', 'Interprets complex data to help with decision making.', 'Excel, SQL, Python, Statistics, Tableau'),
            ('Graphic Designer', 'Creates visual concepts to communicate ideas.', 'Photoshop, Illustrator, Creativity, Typography'),
            ('Network Administrator', 'Manages and maintains computer networks.', 'Networking, Linux, Cisco, Security, TCP/IP')
        ]
        cursor.executemany('INSERT INTO careers (title, description, required_skills) VALUES (?, ?, ?)', sample_careers)
        print("Sample data added.")

    conn.commit()
    conn.close()
    print("Database created successfully as 'career_system.db'")

def update_database():
    conn = sqlite3.connect('career_system.db')
    cursor = conn.cursor()
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS recommendation_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        search_query TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users (id)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS saved_careers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        career_title TEXT NOT NULL,
        career_description TEXT,
        career_url TEXT,
        match_score REAL,
        saved_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        notes TEXT,
        FOREIGN KEY (user_id) REFERENCES users (id),
        UNIQUE(user_id, career_title)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS history_careers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        history_id INTEGER NOT NULL,
        career_title TEXT NOT NULL,
        match_score REAL,
        FOREIGN KEY (history_id) REFERENCES recommendation_history (id)
    )
    ''')
    
    conn.commit()
    conn.close()
    print("Database updated with user history tables!")

if __name__ == "__main__":
    create_database()
    update_database()