import sqlite3
import hashlib
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "users.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    con = get_connection()
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Users (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Username TEXT NOT NULL UNIQUE,
            PasswordHash TEXT NOT NULL
        )
    """)
    con.commit()
    con.close()


def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def add_user(username, password):
    con = sqlite3.connect(DB_PATH, timeout=10)
    try:
        cur = con.cursor()
        cur.execute(
            "INSERT INTO Users (Username, PasswordHash) VALUES (?, ?)",
            (username, hash_password(password)),
        )
        con.commit()
    finally:
        con.close()


def check_login(username, password):
    con = get_connection()
    cur = con.cursor()
    cur.execute(
        "SELECT PasswordHash FROM Users WHERE Username = ?",
        (username,),
    )
    row = cur.fetchone()
    con.close()
    if row is None:
        return False
    return row[0] == hash_password(password)


def user_exists(username):
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT 1 FROM Users WHERE Username = ?", (username,))
    row = cur.fetchone()
    con.close()
    return row is not None
