import bcrypt
import re
from email_validator import validate_email, EmailNotValidError
import database

def hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def verify_password(password: str, hashed: str) -> bool:
    """Verify a hashed password."""
    try:
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    except Exception:
        return False

def validate_password_strength(password: str) -> bool:
    """
    Check password strength.
    Requires:
    - At least 6 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character
    """
    if len(password) < 6:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'\d', password):
        return False
    if not re.search(r'[^a-zA-Z0-9\s]', password):
        return False
    return True

def validate_email_syntax(email: str) -> bool:
    """Validate email syntax using email-validator."""
    email_clean = email.strip().lower()
    try:
        validate_email(email_clean, check_deliverability=False)
        return True
    except EmailNotValidError:
        return False

def check_username_exists(username: str) -> bool:
    """Check if username is already taken."""
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    res = cursor.fetchone()
    cursor.close()
    conn.close()
    return res is not None

def check_email_exists(email: str) -> bool:
    """Check if email is already registered."""
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
    res = cursor.fetchone()
    cursor.close()
    conn.close()
    return res is not None

def register_user(fullname, email, phone, username, password):
    """Register a new user after validation and OTP verification."""
    conn = database.get_connection()
    password_hash = hash_password(password)
    cursor = conn.cursor()
    try:
        cursor.execute("""
        INSERT INTO users (fullname, email, phone, username, password_hash)
        VALUES (?, ?, ?, ?, ?)
        """, (fullname, email, phone, username, password_hash))
        conn.commit()
        return True, "Registration successful."
    except Exception as e:
        return False, f"Error: {str(e)}"
    finally:
        cursor.close()
        conn.close()

def log_login(user_id, ip_address="127.0.0.1"):
    """Stub for log_login to prevent attribute errors."""
    return 1

def log_logout(history_id):
    """Stub for log_logout to prevent attribute errors."""
    pass
