# modules/database.py - SQLite Database Module
# Purpose: Initialize database and provide functions for user management
# Concepts: SQLite3, secure password hashing with hashlib
# NOTE: Preserved from original CareerAI project - all functionality maintained

import sqlite3
import hashlib
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "careerai.db")
DB_PATH = os.path.abspath(DB_PATH)


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        email TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS assessment_results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        career_interest TEXT,
        scores TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users (id)
    )""")
    conn.commit()
    conn.close()


def hash_password(password):
    salt = "careerai_salt_2024"
    hashed = hashlib.sha256((password + salt).encode()).hexdigest()
    return hashed


def register_user(username, password, email=None):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    if cursor.fetchone():
        conn.close()
        return None
    password_hash = hash_password(password)
    try:
        cursor.execute("INSERT INTO users (username, password_hash, email) VALUES (?, ?, ?)", (username, password_hash, email))
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        return user_id
    except sqlite3.IntegrityError:
        conn.close()
        return None


def authenticate_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, password_hash FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()
    if user is None:
        return None
    password_hash = hash_password(password)
    if user["password_hash"] == password_hash:
        return user["id"]
    return None


def save_result(user_id, career_interest, scores):
    conn = get_connection()
    cursor = conn.cursor()
    scores_str = str(scores) if scores else "{}"
    cursor.execute("INSERT INTO assessment_results (user_id, career_interest, scores) VALUES (?, ?, ?)", (user_id, career_interest, scores_str))
    conn.commit()
    result_id = cursor.lastrowid
    conn.close()
    return result_id


def get_user_results(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM assessment_results WHERE user_id = ? ORDER BY created_at DESC", (user_id,))
    results = cursor.fetchall()
    conn.close()
    return results
# modules/database.py - SQLite Database Module
# Purpose: Initialize database and provide functions for user management
# Concepts: SQLite3, secure password hashing with hashlib
# NOTE: Preserved from original CareerAI project - all functionality maintained

import sqlite3
import hashlib
import os

# Database file path - relative to project root
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "careerai.db")
DB_PATH = os.path.abspath(DB_PATH)


def get_connection():
    """Get a database connection."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Initialize the database with required tables."""
    conn = get_connection()
    cursor = conn.cursor()

    # Create users table with secure password storage
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            email TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create assessment_results table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assessment_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            career_interest TEXT,
            scores TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)

    conn.commit()
    conn.close()


def hash_password(password):
    """Hash a password using SHA-256 with a salt."""
    # Create a simple salt from the username for demonstration
    # In a production app, use a random salt stored separately
    salt = "careerai_salt_2024"
    hashed = hashlib.sha256((password + salt).encode()).hexdigest()
    return hashed


def register_user(username, password, email=None):
    """Register a new user. Returns user ID on success, None on failure."""
    conn = get_connection()
    cursor = conn.cursor()

    # Check if user already exists
    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    if cursor.fetchone():
        conn.close()
        return None

    # Hash the password
    password_hash = hash_password(password)

    try:
        cursor.execute(
            "INSERT INTO users (username, password_hash, email) VALUES (?, ?, ?)",
            (username, password_hash, email)
        )
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        return user_id
    except sqlite3.IntegrityError:
        conn.close()
        return None


def authenticate_user(username, password):
    """Authenticate a user. Returns user ID if successful, None otherwise."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, password_hash FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()

    if user is None:
        return None

    # Verify password
    password_hash = hash_password(password)
    if user["password_hash"] == password_hash:
        return user["id"]

    return None


def save_result(user_id, career_interest, scores):
    """Save assessment results for a user."""
    conn = get_connection()
    cursor = conn.cursor()

    scores_str = str(scores) if scores else "{}"

    cursor.execute(
        "INSERT INTO assessment_results (user_id, career_interest, scores) VALUES (?, ?, ?)",
        (user_id, career_interest, scores_str)
    )
    conn.commit()
    result_id = cursor.lastrowid
    conn.close()
    return result_id


def get_user_results(user_id):
    """Retrieve previous assessment results for a user."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM assessment_results WHERE user_id = ? ORDER BY created_at DESC",
        (user_id,)
    )
    results = cursor.fetchall()
    conn.close()
    return results