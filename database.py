import sqlite3
import hashlib
import os
import pandas as pd

DB_NAME = "transient_mentality.db"

def connect():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def hash_password(password, salt=None):
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 120000)
    return salt.hex() + ":" + digest.hex()

def verify_password(password, stored):
    try:
        salt_hex, digest_hex = stored.split(":")
        return hash_password(password, bytes.fromhex(salt_hex)).split(":")[1] == digest_hex
    except Exception:
        return False

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )""")
        con.execute("""CREATE TABLE IF NOT EXISTS habits(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            log_date TEXT NOT NULL,
            cigarettes INTEGER NOT NULL,
            drinks INTEGER NOT NULL,
            trigger TEXT,
            note TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )""")
        con.execute("""CREATE TABLE IF NOT EXISTS moods(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            log_date TEXT NOT NULL,
            mood TEXT NOT NULL,
            stress INTEGER NOT NULL,
            coping TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )""")

def register_user(name, email, password):
    name, email = name.strip(), email.strip().lower()
    if not name or not email or not password:
        return "Please fill in all registration fields."
    if len(password) < 6:
        return "Password must contain at least 6 characters."
    try:
        with connect() as con:
            con.execute("INSERT INTO users(name,email,password_hash) VALUES(?,?,?)",
                        (name, email, hash_password(password)))
        return "success"
    except sqlite3.IntegrityError:
        return "This email is already registered."

def login_user(email, password):
    with connect() as con:
        row = con.execute("SELECT id,name,email,password_hash FROM users WHERE email=?",
                          (email.strip().lower(),)).fetchone()
    if row and verify_password(password, row[3]):
        return {"id": row[0], "name": row[1], "email": row[2]}
    return None

def add_habit_log(user_id, log_date, cigarettes, drinks, trigger, note):
    with connect() as con:
        con.execute("""INSERT INTO habits(user_id,log_date,cigarettes,drinks,trigger,note)
                       VALUES(?,?,?,?,?,?)""",
                    (user_id, log_date, cigarettes, drinks, trigger, note))

def get_habit_logs(user_id):
    with connect() as con:
        return pd.read_sql_query("SELECT log_date,cigarettes,drinks,trigger,note FROM habits WHERE user_id=? ORDER BY log_date",
                                 con, params=(user_id,))

def add_mood_log(user_id, log_date, mood, stress, coping):
    with connect() as con:
        con.execute("INSERT INTO moods(user_id,log_date,mood,stress,coping) VALUES(?,?,?,?,?)",
                    (user_id, log_date, mood, stress, coping))

def get_mood_logs(user_id):
    with connect() as con:
        return pd.read_sql_query("SELECT log_date,mood,stress,coping FROM moods WHERE user_id=? ORDER BY log_date",
                                 con, params=(user_id,))

def get_user_stats(user_id):
    with connect() as con:
        habits = con.execute("SELECT COUNT(*), COUNT(DISTINCT log_date) FROM habits WHERE user_id=?", (user_id,)).fetchone()
        moods = con.execute("SELECT COUNT(*) FROM moods WHERE user_id=?", (user_id,)).fetchone()
    return {"habit_entries": habits[0], "active_days": habits[1], "mood_entries": moods[0]}
