
import sqlite3
import hashlib
import secrets
import os

DATABASE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "findmyseat.db"
)

def get_connection():
    connection = sqlite3.connect(DATABASE, timeout=10)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def initialize_database():
    connection = get_connection()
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
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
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
            seat_number = f"{row}{col}"

            cursor.execute("""
                INSERT OR IGNORE INTO seats
                (seat_number, row_label, column_number)
                VALUES (?, ?, ?)
            """, (seat_number, row, col))

    connection.commit()
    connection.close()

def register_user(full_name, email, password):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        salt = secrets.token_hex(16)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt.encode(),
            200000
        ).hex()

        cursor.execute("""
            INSERT INTO users
            (full_name, email, password_hash, salt)
            VALUES (?, ?, ?, ?)
        """, (full_name, email, password_hash, salt))

        connection.commit()
        return True, "Account created successfully!"

    except sqlite3.IntegrityError:
        return False, "Email is already registered."

    finally:
        connection.close()

def verify_login(email, password):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT password_hash, salt
            FROM users
            WHERE email = ?
        """, (email,))

        user = cursor.fetchone()

        if user is None:
            return False

        stored_hash, salt = user

        entered_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt.encode(),
            200000
        ).hex()

        return secrets.compare_digest(
            stored_hash,
            entered_hash
        )

    finally:
        connection.close()

def get_user_name(email):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT full_name
            FROM users
            WHERE email = ?
        """, (email,))

        user = cursor.fetchone()

        if user:
            return user[0]

        return None

    finally:
        connection.close()

def get_user_id(email):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT user_id FROM users WHERE email = ?",
            (email,)
        )

        user = cursor.fetchone()
        return user[0] if user else None

    finally:
        connection.close()

def get_all_seats():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT seat_id, seat_number, row_label, column_number
            FROM seats
            ORDER BY row_label, column_number
        """)

        return cursor.fetchall()

    finally:
        connection.close()

def get_total_seats():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("SELECT COUNT(*) FROM seats")
        return cursor.fetchone()[0]

    finally:
        connection.close()

def get_available_seats(reservation_date):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT seat_id, seat_number, row_label, column_number
            FROM seats
            WHERE seat_id NOT IN (
                SELECT seat_id
                FROM reservations
                WHERE reservation_date = ?
                AND status = 'Reserved'
            )
            ORDER BY row_label, column_number
        """, (reservation_date,))

        return cursor.fetchall()

    finally:
        connection.close()

def reserve_seat(user_id, seat_id, reservation_date):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO reservations
            (user_id, seat_id, reservation_date, status)
            VALUES (?, ?, ?, 'Reserved')
        """, (user_id, seat_id, reservation_date))

        connection.commit()
        return True, "Seat reserved successfully!"

    except sqlite3.IntegrityError:
        return False, "This seat is already reserved or the details are invalid."

    finally:
        connection.close()

def get_user_reservations(user_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                reservations.reservation_id,
                seats.seat_number,
                reservations.reservation_date,
                reservations.status
            FROM reservations
            INNER JOIN seats
                ON reservations.seat_id = seats.seat_id
            WHERE reservations.user_id = ?
            ORDER BY reservations.reservation_date
        """, (user_id,))

        return cursor.fetchall()

    finally:
        connection.close()

def cancel_reservation(reservation_id, user_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE reservations
            SET status = 'Cancelled'
            WHERE reservation_id = ?
            AND user_id = ?
            AND status = 'Reserved'
        """, (reservation_id, user_id))

        connection.commit()

        if cursor.rowcount > 0:
            return True, "Reservation cancelled successfully!"

        return False, "Reservation not found."

    finally:
        connection.close()

if __name__ == "__main__":
    initialize_database()

    print("FindMySeat database is ready!")
    print("Total seats:", get_total_seats())
    print("Database location:", DATABASE)
