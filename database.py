
import sqlite3
import hashlib
import secrets
import os

DATABASE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "findmyseat.db"
)


def initialize_database():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

def register_user(full_name, email, password):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT email FROM users WHERE email = ?",
        (email,)
    )

    if cursor.fetchone():
        connection.close()
        return False, "Email is already registered."

    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        200000
    ).hex()

    cursor.execute("""
        INSERT INTO users (full_name, email, password_hash, salt)
        VALUES (?, ?, ?, ?)
    """, (full_name, email, password_hash, salt))

    connection.commit()
    connection.close()

    return True, "Account created successfully!"


def verify_login(email, password):
    connection = sqlite3.connect(DATABASE, timeout=10)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT password_hash, salt FROM users WHERE email = ?",
        (email,)
    )

    user = cursor.fetchone()
    connection.close()

    if user is None:
        return False

    stored_hash, salt = user

    entered_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        200000
    ).hex()

    return secrets.compare_digest(stored_hash, entered_hash)

def get_user_name(email):
    connection = sqlite3.connect(DATABASE, timeout=10)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT full_name FROM users WHERE email = ?",
        (email,)
    )

    user = cursor.fetchone()
    connection.close()

    if user:
        return user[0]

    return None

