from flask import session
from werkzeug.security import check_password_hash, generate_password_hash

# Demo user storage. In a real project, this should come from a database.
USERS = {
    "admin": generate_password_hash("admin123")
}


def authenticate_user(username, password):
    stored_hash = USERS.get(username)
    if not stored_hash:
        return False
    return check_password_hash(stored_hash, password)


def login_user(username):
    session["user"] = username


def logout_user():
    session.pop("user", None)


def get_current_user():
    return session.get("user")
