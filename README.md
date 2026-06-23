# SAVALIYA – Intercultural Communication & Global Collaboration AI Coach

An academic and professional AI-powered coaching web application designed to guide students and international teams in navigating cross-cultural communication, conflict resolution, cultural intelligence, and workplace etiquette.

Developed in Python using **Streamlit** (Frontend), **MySQL** (Database), and **Gemini API** / **OpenAI API** (AI Models).

---

## 🚀 Key Features

1. **Student Prominence**: Academic branding with the student last name "SAVALIYA" prominently featured.
2. **OTP Verification**: Secure sign-up with email OTP validation (via Google SMTP or local terminal logging fallback).
3. **Password Security**: Bcrypt-hashed password storage protecting database user credentials.
4. **Localization & Dynamic Translation**: Dropdowns for selecting country context and preferred language (supporting English, Hindi, German, Spanish). UI elements and AI responses translate instantly upon selection.
5. **AI Coaching Engine**: Provides structured coaching advice split into:
   - Situation Summary
   - Cultural Analysis
   - Communication Challenges / Recommendation
   - Practical Example
   - Action Plan
   - Key Takeaways
6. **PDF Reports**: One-click downloadable PDF session reports containing user data, question context, response details, and session timestamps.
7. **Searchable Session History**: Audit trail of conversations allowing users to search queries, export entire logs to CSV, download individual PDFs, or clear history.
8. **Admin Panel**: Separate standalone dashboard with username `hardiksavaliya08` and password `#Hardik@08`. Enables auditing users, login sessions, AI stats, administrative logs, and Google Sheet data.

---

## 📂 Project Structure

```text
project/
│
├── app.py                  # Client Application entrypoint and Page Router
├── config.py               # Environment configuration loader
├── database.py             # Database connections, schema generation & admin seeding
├── auth.py                 # Hashing, password strength, and registration operations
├── otp_service.py          # OTP generation, storage, validation, and email delivery
├── translation.py          # Pre-built dictionary & on-the-fly Google translation engine
├── ai_coach.py             # Gemini & OpenAI client wrappers with Mock fallbacks
├── pdf_generator.py        # reportlab PDF layout generator
├── admin.py                # Standalone Admin Portal and Dashboard Analytics
├── requirements.txt        # Package dependencies list
├── .env                    # Credentials configuration file
│
├── pages/                  # Streamlit child pages
│   ├── register.py         # Registration & OTP form
│   ├── login.py            # User authentication form
│   ├── country.py          # Regional target dropdown
│   ├── language.py         # Translation preference selector
│   ├── dashboard.py        # AI Coach Workspace
│   └── history.py          # Conversation log directory
│
├── sql/
│   └── database.sql        # Raw MySQL DDL schema
│
└── README.md               # User manual and deployment guides
```

---

## 🛠️ Installation Guide

### Prerequisites
- **Python 3.12+**
- **MySQL Server 8.0+**

### Step 1: Clone or Copy the Code
Ensure all files are placed in a workspace folder.

### Step 2: Configure Environment Variables
Create or modify the `.env` file at the project root with your credentials:

```ini
# Database Configuration
DB_HOST=127.0.0.1
DB_PORT=33066
DB_USER=root
DB_PASSWORD=root
DB_NAME=intercultural_ai_coach

# SMTP configurations (Gmail example - Optional)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_EMAIL=your_email@gmail.com
SMTP_PASSWORD=your_app_password

# AI API keys (Optional - fallback to local simulation if empty)
GEMINI_API_KEY=your_gemini_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

### Step 3: Install Dependencies
Run the command below to install all package requirements:
```bash
pip install -r requirements.txt
```

---

## 🖥️ Running the Application

### 1. Database Initialization
The application is designed to auto-initialize. When you start the client app for the first time, it will automatically connect to MySQL, create the `intercultural_ai_coach` database, create all required tables, and seed the default admin account.

To verify database connectivity manually, you can run:
```bash
python database.py
```

### 2. Run the Client App
Launch the main user portal using Streamlit:
```bash
streamlit run app.py
```
This will open the client landing page in your default browser (usually at `http://localhost:8501`).

### 3. Run the Admin Portal
In a new terminal window, launch the separate administrative dashboard:
```bash
streamlit run admin.py
```
This opens the Admin Login screen (usually at `http://localhost:8502`).
- **Username**: `hardiksavaliya08`
- **Password**: `#Hardik@08`

---

## 🔒 Security & Data Rules
- **Admin Lock**: The admin credentials cannot be modified or deleted. Deletion and modification buttons are disabled/blocked for the admin username `hardiksavaliya08`.
- **OTP Expiration**: OTP codes are valid for exactly 5 minutes from creation.
- **SQL Protection**: All queries are executed using parameterized SQL commands.
