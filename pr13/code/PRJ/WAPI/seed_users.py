from WAPI import db

db.init_db()

users = [
    ("admin", "1234"),
    ("ali", "abcd"),
    ("sara", "pass99"),
    ("reza", "2024"),
    ("maryam", "qwerty"),
]

for username, password in users:
    try:
        db.add_user(username, password)
        print(f"Added : {username}")
    except Exception as e:
        print(f"{username}: {e}")