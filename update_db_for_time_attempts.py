import sqlite3

conn = sqlite3.connect('database/app.db')
c = conn.cursor()

# Add time_taken (seconds) and attempts columns if not exist
c.execute("PRAGMA table_info(user_scores)")
columns = [col[1] for col in c.fetchall()]

if 'time_taken' not in columns:
    c.execute("ALTER TABLE user_scores ADD COLUMN time_taken INTEGER DEFAULT 0")

if 'attempts' not in columns:
    c.execute("ALTER TABLE user_scores ADD COLUMN attempts INTEGER DEFAULT 1")

# Same for module_results (your AI table)
c.execute("PRAGMA table_info(module_results)")
columns = [col[1] for col in c.fetchall()]

if 'time_taken' not in columns:
    c.execute("ALTER TABLE module_results ADD COLUMN time_taken INTEGER DEFAULT 0")

if 'attempts' not in columns:
    c.execute("ALTER TABLE module_results ADD COLUMN attempts INTEGER DEFAULT 1")

conn.commit()
conn.close()
print("Database updated: time_taken and attempts added!")