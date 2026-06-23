import sqlite3
import bcrypt
import os

DB_FILE = "users.db"

def get_connection():
    """Retrieve a connection to the local SQLite database."""
    conn = sqlite3.connect(DB_FILE)
    # Return rows as dictionaries
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the SQLite database schema and tables."""
    conn = get_connection()
    cursor = conn.cursor()
    
    # 1. Create users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        phone TEXT NOT NULL,
        username TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    # 2. Create otp_verification table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS otp_verification (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT NOT NULL,
        otp TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        expiry_time TIMESTAMP NOT NULL
    )
    """)
    
    conn.commit()
    
    # Seed default admin user if not exists
    cursor.execute("SELECT id FROM users WHERE username = 'hardiksavaliya08'")
    admin = cursor.fetchone()
    if not admin:
        salt = bcrypt.gensalt()
        pw_hash = bcrypt.hashpw(b"#Hardik@08", salt).decode('utf-8')
        cursor.execute("""
        INSERT INTO users (fullname, email, phone, username, password_hash)
        VALUES ('Hardik Savaliya (Admin)', 'hardiksavaliya08@gmail.com', '+1234567890', 'hardiksavaliya08', ?)
        """, (pw_hash,))
        conn.commit()
        print("Admin user seeded.")
        
    cursor.close()
    conn.close()

# Auto-initialize database on import
try:
    init_db()
except Exception as e:
    print(f"Failed to auto-initialize SQLite database: {e}")
