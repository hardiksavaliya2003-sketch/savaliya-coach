import streamlit as st
import database

# Initialize database on startup
try:
    database.init_db()
except Exception as e:
    st.error(f"Database initialization failed: {e}")

st.set_page_config(
    page_title="SAVALIYA Portal",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Inject Premium, Professional CSS Styling matching the requested theme
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;500;600;700;800&display=swap');
        
        /* Apply font and background globally */
        html, body, .stApp {
            font-family: 'Inter', sans-serif !important;
            background-color: #f8fafc !important;
            background-image: 
                radial-gradient(circle at 80% 20%, #e2f0fd 0%, transparent 40%),
                radial-gradient(circle at 15% 85%, #e2f0fd 0%, transparent 45%) !important;
            background-attachment: fixed !important;
            overflow-y: auto !important;
        }
        
        h1, h2, h3, h4, h5, h6 {
            font-family: 'Outfit', sans-serif !important;
            font-weight: 700 !important;
            color: #1e293b !important;
        }
        
        /* Custom Button Styling - Pill shape, royal blue */
        div.stButton > button {
            background: linear-gradient(135deg, #0080ff 0%, #0060df 100%) !important;
            color: white !important;
            border: none !important;
            padding: 12px 28px !important;
            border-radius: 12px !important;
            font-weight: 600 !important;
            font-size: 0.95rem !important;
            letter-spacing: 0.5px !important;
            box-shadow: 0 4px 14px rgba(0, 128, 255, 0.2) !important;
            transition: all 0.25s ease !important;
            width: 100%;
        }
        
        div.stButton > button:hover {
            transform: translateY(-1px) !important;
            box-shadow: 0 6px 20px rgba(0, 128, 255, 0.3) !important;
            color: white !important;
        }
        
        /* Form container styling - Centered white card with smooth shadow */
        form[data-testid="stForm"] {
            border: none !important;
            padding: 30px !important;
            border-radius: 24px !important;
            box-shadow: none !important;
            background-color: transparent !important;
            margin: 0 auto;
        }
        
        /* Input borders */
        div[data-baseweb="input"] {
            background-color: #ffffff !important;
            border: 1.5px solid #e2e8f0 !important;
            border-radius: 12px !important;
            padding: 4px 12px !important;
            transition: all 0.2s ease;
        }
        
        div[data-baseweb="input"]:focus-within {
            border-color: #0080ff !important;
            box-shadow: 0 0 0 3px rgba(0, 128, 255, 0.1) !important;
        }
        
        /* Completely Hide Streamlit Sidebar & Navigation Menu */
        [data-testid="stSidebar"] {
            display: none !important;
        }
        [data-testid="collapsedControl"] {
            display: none !important;
        }
        
        /* Hide Streamlit default components */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        div[data-testid="stDecoration"] {display: none;}
        .stDeployButton {display: none !important;}

        /* Allow card pages to grow beyond viewport — enables scrolling */
        .stMain, .main, section.main, [data-testid="stAppViewBlockContainer"] {
            overflow-y: auto !important;
            align-items: flex-start !important;
            height: auto !important;
            min-height: 100vh !important;
        }
    </style>
""", unsafe_allow_html=True)

# ----------------- SESSION STATE INITIALIZATION -----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user" not in st.session_state:
    st.session_state.user = None

def show_landing():
    st.markdown("""
        <div style="text-align: center; margin-top: 50px; margin-bottom: 40px;">
            <h1 style="font-family: 'Outfit', sans-serif; font-size: 4.8rem; font-weight: 800; color: #0066cc !important; margin-bottom: 5px; letter-spacing: -1px; line-height: 1;">
                SAVALIYA
            </h1>
            <h2 style="font-family: 'Outfit', sans-serif; font-size: 1.8rem; font-weight: 400; color: #475569 !important; margin-bottom: 25px;">
                Assessment & Intercultural Training Portal
            </h2>
            <div style="display: inline-block; padding: 8px 18px; background-color: #e2f0fd; border-radius: 20px; font-size: 0.9rem; color: #0066cc; font-weight: 600; border: 1px solid rgba(0, 128, 255, 0.15);">
                Student Last Name: SAVALIYA | Academic Assessment Portal
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([4, 4, 4])
    with col2:
        st.markdown("<div style='margin-top: 10px;'></div>", unsafe_allow_html=True)
        if st.button("🔑 Login to Account", use_container_width=True):
            st.switch_page("pages/login.py")
        st.markdown("<div style='margin-top: 12px;'></div>", unsafe_allow_html=True)
        if st.button("📝 Register New Account", use_container_width=True):
            st.switch_page("pages/register.py")

# Setup navigation based on login state
if st.session_state.logged_in:
    pages = [
        st.Page("pages/dashboard.py", title="Assessment Form", icon="📋"),
    ]
else:
    pages = [
        st.Page(show_landing, title="Home", icon="🏠"),
        st.Page("pages/login.py", title="Login", icon="🔑"),
        st.Page("pages/register.py", title="Register", icon="📝"),
    ]

# Run Navigation
pg = st.navigation(pages)
pg.run()
