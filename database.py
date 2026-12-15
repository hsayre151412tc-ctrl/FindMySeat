
import sqlite3
import hashlib
import secrets
import os

DATABASE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "findmyseat.db"
)


def initialize_database():
    connection = sqlite3.connect(DATABASE, timeout=10)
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

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS seats (
            seat_id INTEGER PRIMARY KEY AUTOINCREMENT,
            seat_number TEXT NOT NULL UNIQUE,
            row_label TEXT NOT NULL,
            column_number INTEGER NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reservations (
            reservation_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            seat_id INTEGER NOT NULL,
            reservation_date TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Reserved',
            FOREIGN KEY (user_id) REFERENCES users(user_id),
            FOREIGN KEY (seat_id) REFERENCES seats(seat_id)
        )
    """)

    cursor.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS
        unique_active_seat_reservation
        ON reservations (seat_id, reservation_date)
        WHERE status = 'Reserved'
    """)

    for row in ["A", "B", "C", "D", "E"]:
        for col in range(1, 11):
            seat_number = f"{row}{column}"

            cursor.execute("""
            INSERT OR IGNORE INTO seats
            (seat_number, row_label, column_number)
            VALUES (?,?,?)
            """, (seat_number, row, column))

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

