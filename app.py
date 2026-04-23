import sqlite3
import time
from datetime import date
from werkzeug.security import generate_password_hash, check_password_hash
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'super_secret_key_change_later'

DATABASE = 'database/app.db'


# =========================
# Home Page
# =========================
@app.route('/')
def home():
    return render_template('home.html')


# =========================
# About Page
# =========================
@app.route('/about')
def about():
    return render_template('about.html')


# =========================
# Register
# =========================
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        hashed_password = generate_password_hash(password)

        conn = sqlite3.connect(DATABASE)
        c = conn.cursor()
        try:
            c.execute(
                "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                (name, email, hashed_password)
            )
            conn.commit()
            conn.close()
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            conn.close()
            return "Email already exists!"

    return render_template('register.html')


# =========================
# Login
# =========================
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect(DATABASE)
        c = conn.cursor()
        c.execute(
            "SELECT id, name, password FROM users WHERE email = ?",
            (email,)
        )
        user = c.fetchone()
        conn.close()

        if user and check_password_hash(user[2], password):
            session['user_id'] = user[0]
            session['user'] = user[1]
            return redirect(url_for('dashboard'))
        else:
            return "Invalid email or password!"

    return render_template('login.html')


# =========================
# Dashboard
# =========================
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()

    c.execute("""
        SELECT m.id, m.title, r.percentage, r.final_awareness_code
        FROM module_results r
        JOIN modules m ON r.module_id = m.id
        WHERE r.user_id = ?
        ORDER BY m.id
    """, (session['user_id'],))

    results = c.fetchall()
    modules = []

    for mod_id, title, percent, code in results:
        if code == 2:
            awareness = "High Awareness"
            recommendation = "Excellent cybersecurity awareness!"
            color = "green"
        elif code == 1:
            awareness = "Medium Awareness"
            recommendation = "Good progress! Keep improving."
            color = "orange"
        else:
            awareness = "Low Awareness"
            recommendation = "Start with basic cybersecurity modules."
            color = "red"

                # Fetch time_taken and attempts from module_results
        c.execute("""
            SELECT avg_time, attempts 
            FROM module_results 
            WHERE user_id = ? AND module_id = ?
        """, (session['user_id'], mod_id))
        extra_data = c.fetchone()
        time_taken = extra_data[0] if extra_data else 0
        attempts = extra_data[1] if extra_data else 1

        # Custom recommendation based on time & attempts (optional improvement)
        if code == 2:
            awareness = "High Awareness"
            recommendation = "Excellent! Strong knowledge and quick thinking."
            color = "green"
        elif code == 1:
            awareness = "Medium Awareness"
            recommendation = "Good progress! Keep practicing."
            color = "orange"
        else:
            awareness = "Low Awareness"
            recommendation = f"Took {time_taken}s and {attempts} attempts. Review the module carefully."
            color = "red"

        modules.append({
            "id": mod_id,
            "title": title,
            "percentage": round(percent, 1),  # Nice formatting
            "awareness": awareness,
            "recommendation": recommendation,
            "color": color,
            "time_taken": time_taken,
            "attempts": attempts
        })

    if len(modules) == 0:
        overall_awareness = "Attempt quizzes to see overall awareness"
    else:
        avg_percentage = sum(m["percentage"] for m in modules) / len(modules)
        if avg_percentage >= 80:
            overall_awareness = "High Awareness"
        elif avg_percentage >= 50:
            overall_awareness = "Medium Awareness"
        else:
            overall_awareness = "Low Awareness"

    conn.close()

    return render_template(
        "dashboard.html",
        user=session["user"],
        modules=modules,
        overall_awareness=overall_awareness
    )


# =========================
# Module Page
# =========================
@app.route('/module/<int:module_id>')
def module(module_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("SELECT title, content FROM modules WHERE id = ?", (module_id,))
    module_data = c.fetchone()
    conn.close()

    if module_data:
        return render_template(
            'module.html',
            title=module_data[0],
            content=module_data[1],
            module_id=module_id
        )

    return "Module coming soon!"


# =========================
# Quiz Page
# =========================
@app.route('/quiz/<int:module_id>')
def quiz(module_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    # === RECORD QUIZ START TIME & INCREMENT ATTEMPTS ===
    session['quiz_start_time'] = time.time()
    session['current_module_id'] = module_id

    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()

    c.execute("""
        UPDATE user_scores 
        SET attempts = attempts + 1 
        WHERE user_id = ? AND module_id = ?
    """, (session['user_id'], module_id))

    if c.rowcount == 0:
        c.execute("""
            INSERT INTO user_scores 
            (user_id, module_id, attempts, score, total_questions, time_taken)
            VALUES (?, ?, 1, 0, 0, 0)
        """, (session['user_id'], module_id))

    conn.commit()
    conn.close()
    # === END OF NEW CODE ===
    

    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()

    c.execute("SELECT title FROM modules WHERE id = ?", (module_id,))
    module = c.fetchone()

    c.execute("""
        SELECT id, question_text
        FROM questions
        WHERE module_id = ?
        ORDER BY RANDOM()
        LIMIT 10
    """, (module_id,))
    questions_raw = c.fetchall()

    questions = []
    question_ids = []

    for q_id, q_text in questions_raw:
        question_ids.append(q_id)
        c.execute("""
            SELECT option_label, option_text
            FROM options
            WHERE question_id = ?
        """, (q_id,))
        options = [{"label": o[0], "text": o[1]} for o in c.fetchall()]
        questions.append({
            "id": q_id,
            "question_text": q_text,
            "options": options
        })

    session['quiz_question_ids'] = question_ids
    conn.close()

    return render_template(
        'quiz.html',
        questions=questions,
        module_title=module[0],
        module_id=module_id
    )


# =========================
# Submit Quiz
# =========================
@app.route('/submit_quiz/<int:module_id>', methods=['POST'])
def submit_quiz(module_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
        # === CALCULATE TIME TAKEN & GET ATTEMPTS ===
    start_time = session.get('quiz_start_time')
    time_taken = 0
    if start_time:
        time_taken = int(time.time() - start_time)
        session.pop('quiz_start_time', None)  # Clean up

    # Get current number of attempts
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("SELECT attempts FROM user_scores WHERE user_id = ? AND module_id = ?", 
              (session['user_id'], module_id))
    row = c.fetchone()
    attempts = row[0] if row else 1
    # === END ===

    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()

    question_ids = session.get('quiz_question_ids', [])
    score = 0

    for qid in question_ids:
        user_answer = request.form.get(f"q_{qid}")
        c.execute("SELECT correct_option FROM questions WHERE id = ?", (qid,))
        correct = c.fetchone()[0]
        if user_answer == correct:
            score += 1

    total = len(question_ids)
    percentage = (score / total) * 100 if total > 0 else 0

        # === SMARTER AI EVALUATION USING TIME & ATTEMPTS ===
    if percentage >= 80 and time_taken <= 600 and attempts <= 2:
        final_awareness_code = 2  # High: fast, accurate, few tries
        recommendation = "Excellent! Strong knowledge and quick thinking."
    elif percentage >= 60 or (percentage >= 50 and attempts <= 3):
        final_awareness_code = 1  # Medium
        recommendation = "Good progress! Keep practicing."
    else:
        final_awareness_code = 0  # Low
        recommendation = f"Took {time_taken} seconds and {attempts} attempts. Review the module carefully."
    
    awareness_level = ["Low Awareness", "Medium Awareness", "High Awareness"][final_awareness_code]
    # === END ===

    awareness_level = ["Low Awareness", "Medium Awareness", "High Awareness"][final_awareness_code]

    c.execute("""
        INSERT OR REPLACE INTO module_results
        (user_id, module_id, score, percentage, attempts, avg_time, final_awareness_code, awareness_level)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        session['user_id'],
        module_id,
        score,
        percentage,
        attempts,        # ← Now uses real attempts
        time_taken,      # ← Now uses real time taken
        final_awareness_code,
        awareness_level
    ))

    conn.commit()
    conn.close()

    session['last_percentage'] = percentage

    return render_template(
        'quiz_result.html',
        score=score,
        total=total,
        percentage=percentage,
        awareness_level=awareness_level,
        recommendation=recommendation,
        time_taken=time_taken,
        attempts=attempts,
        module_id=module_id
    )


# =========================
# Certificate Page
# =========================
@app.route('/certificate')
def certificate():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    percentage = session.get('last_percentage', 0)
    today = date.today().strftime("%d %B %Y")

    return render_template(
        'certificate.html',
        username=session['user'],
        score=round(percentage, 2),
        date=today
    )


# =========================
# Logout
# =========================
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


# =========================
# Run App
# =========================
if __name__ == '__main__':
    app.run(debug=True)
