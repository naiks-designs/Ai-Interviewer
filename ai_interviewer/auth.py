"""Accounts, login, sign up and demo access for AI Interviewer."""
import hashlib
import hmac
import os
import re
import sqlite3
from contextlib import closing
from pathlib import Path

import pymupdf
import streamlit as st

from ai_interviewer.services.resume_parser import extract_resume_text

DB_PATH = Path(__file__).resolve().parent / "users.db"
ITERATIONS = 600_000

DEMO_RESUME = [
    "Demo Candidate - Python Developer (fresher)",
    "Skills: Python, SQL, Streamlit, REST APIs, Git",
    "Project: Expense tracker built with Python and SQLite",
    "Project: Weather dashboard using a public REST API",
    "Education: Bachelor's degree in Computer Science",
]

CSS = """
<style>
.stApp{background:#F1F6FF;color:#111827}
[data-testid="stSidebar"],[data-testid="stSidebarCollapsedControl"],[data-testid="stHeader"]{display:none}
.block-container{max-width:460px;padding-top:3rem}
.stApp h2,.stApp p,.stApp label{color:#111827}
[data-testid="stForm"]{background:#FFF;border:1px solid #DBEAFE;border-radius:14px;padding:24px}
.stApp input{background:#FFF;color:#111827}
.stApp [data-baseweb="input"],.stApp [data-baseweb="base-input"]{background:#FFF;border-color:#CBD5E1}
.stApp button[kind^="primary"]{background:#2563EB;border-color:#2563EB}
.stApp button[kind^="primary"] p{color:#FFF}
.stApp button[kind="secondary"]{background:#FFF;border-color:#2563EB}
.stApp button[kind="secondary"] p{color:#2563EB}
</style>
"""


def _connect():
    db = sqlite3.connect(DB_PATH)
    db.execute(
        "CREATE TABLE IF NOT EXISTS users "
        "(email TEXT PRIMARY KEY, name TEXT NOT NULL, salt BLOB NOT NULL, hash BLOB NOT NULL)"
    )
    return db


def _hash(password: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)


def create_account(name: str, email: str, password: str) -> bool:
    """Return False if the email is already registered."""
    salt = os.urandom(16)
    try:
        with closing(_connect()) as db, db:
            db.execute("INSERT INTO users VALUES (?, ?, ?, ?)", (email, name, salt, _hash(password, salt)))
        return True
    except sqlite3.IntegrityError:
        return False


def check_login(email: str, password: str):
    """Return the user's name, or None if the email or password is wrong."""
    with closing(_connect()) as db:
        row = db.execute("SELECT name, salt, hash FROM users WHERE email = ?", (email,)).fetchone()
    if row and hmac.compare_digest(_hash(password, row[1]), row[2]):
        return row[0]
    return None


def start_demo():
    """Sign in as a guest with a sample profile and go straight to mode selection."""
    document = pymupdf.open()
    document.new_page().insert_text((72, 72), "\n".join(DEMO_RESUME))
    st.session_state.resume_context = extract_resume_text(document.tobytes())
    st.session_state.candidate_name = "Demo Candidate"
    st.session_state.target_role = "Python Developer"
    st.session_state.user = "Demo user"
    st.session_state.stage = "mode"


def logout():
    st.session_state.clear()


def render_auth():
    st.html(CSS)
    signup = st.session_state.get("auth_view") == "signup"
    st.markdown("## Create your account" if signup else "## Log in to AI Interviewer")

    with st.form("signup_form" if signup else "login_form"):
        name = st.text_input("Full name") if signup else ""
        email = st.text_input("Email").strip().lower()
        password = st.text_input("Password", type="password")
        confirm = st.text_input("Confirm password", type="password") if signup else ""
        submitted = st.form_submit_button(
            "Create account" if signup else "Log in", type="primary", use_container_width=True
        )

    if submitted:
        user = None
        if not signup:
            user = check_login(email, password)
            if not user:
                st.error("Incorrect email or password.")
        elif not name.strip():
            st.error("Enter your name.")
        elif not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            st.error("Enter a valid email address.")
        elif len(password) < 8:
            st.error("Password must be at least 8 characters.")
        elif password != confirm:
            st.error("Passwords do not match.")
        elif not create_account(name.strip(), email, password):
            st.error("An account with this email already exists. Please log in.")
        else:
            user = name.strip()
        if user:
            st.session_state.user = user
            st.rerun()

    other = "I already have an account" if signup else "Create a new account"
    if st.button(other, use_container_width=True):
        st.session_state.auth_view = "login" if signup else "signup"
        st.rerun()
    st.button("Try Demo (no account needed)", on_click=start_demo, use_container_width=True)
    if st.button("Back to home", use_container_width=True):
        st.session_state.stage = "welcome"
        st.rerun()
