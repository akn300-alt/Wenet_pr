
import sqlite3
import hashlib
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "users.db")


def get_connection():
    con = sqlite3.connect(DB_PATH, timeout=10)
    con.execute("PRAGMA foreign_keys = ON")
    return con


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

    cur.execute("""
        CREATE TABLE IF NOT EXISTS Tokens (
            UserID INTEGER PRIMARY KEY,
            Token TEXT NOT NULL UNIQUE,
            CreatedAt TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (UserID) REFERENCES Users(ID) ON DELETE CASCADE
        )
    """)

    con.commit()
    con.close()


def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def add_user(username, password):
    con = get_connection()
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
    try:
        cur = con.cursor()
        cur.execute(
            "SELECT PasswordHash FROM Users WHERE Username = ?",
            (username,),
        )
        row = cur.fetchone()

        if row is None:
            return False

        return row[0] == hash_password(password)
    finally:
        con.close()


def user_exists(username):
    con = get_connection()
    try:
        cur = con.cursor()
        cur.execute("SELECT 1 FROM Users WHERE Username = ?", (username,))
        return cur.fetchone() is not None
    finally:
        con.close()


def get_user_id(username):
    con = get_connection()
    try:
        cur = con.cursor()
        cur.execute(
            "SELECT ID FROM Users WHERE Username = ?",
            (username,),
        )
        row = cur.fetchone()

        return row[0] if row else None
    finally:
        con.close()


def save_token(user_id, token):
    con = get_connection()
    try:
        cur = con.cursor()
        cur.execute(
            """
            INSERT INTO Tokens (UserID, Token)
            VALUES (?, ?)
            ON CONFLICT(UserID)
            DO UPDATE SET
                Token = excluded.Token,
                CreatedAt = CURRENT_TIMESTAMP
            """,
            (user_id, token),
        )
        con.commit()
    finally:
        con.close()


def get_user_by_token(token):
    con = get_connection()
    try:
        cur = con.cursor()
        cur.execute(
            """
            SELECT Users.ID, Users.Username
            FROM Users
            INNER JOIN Tokens ON Users.ID = Tokens.UserID
            WHERE Tokens.Token = ?
            """,
            (token,),
        )
        return cur.fetchone()
    finally:
        con.close()
