import sqlite3

conn = sqlite3.connect('database/app.db')
c = conn.cursor()

# Questions table with difficulty and correct_option
c.execute("""
CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    module_id INTEGER NOT NULL,
    question_text TEXT NOT NULL,
    difficulty TEXT,           -- easy, medium, hard
    correct_option TEXT,       -- e.g., 'A', 'B', 'C', 'D'
    FOREIGN KEY (module_id) REFERENCES modules (id)
)
""")

# Options table
c.execute("""
CREATE TABLE IF NOT EXISTS options (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question_id INTEGER,
    option_label TEXT,      -- A, B, C, D
    option_text TEXT,
    is_correct INTEGER
)
""")

# User quiz scores
c.execute("""
CREATE TABLE IF NOT EXISTS user_scores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    module_id INTEGER NOT NULL,
    score INTEGER NOT NULL,
    total_questions INTEGER NOT NULL,
    attempted_on TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id),
    FOREIGN KEY (module_id) REFERENCES modules (id)
)
""")

conn.commit()
conn.close()
print("Quiz tables created successfully!")