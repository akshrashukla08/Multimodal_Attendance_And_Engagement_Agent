"""
Application Configuration Module
Handles environment variables, default security settings, privacy policies,
and modular service toggles for the Multimodal Attendance & Engagement Agent.
"""

import os
from pathlib import Path

# Load .env file if available
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

BASE_DIR = Path(__file__).resolve().parent

class Config:
    """Base application configuration."""
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-multimodal-agent-secret-key-982138")
    
    # Database
    DATABASE_PATH = os.environ.get("DATABASE_PATH", str(BASE_DIR / "multimodal_agent.db"))
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{DATABASE_PATH}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Media & Uploads
    UPLOAD_FOLDER = os.environ.get("MEDIA_UPLOAD_FOLDER", str(BASE_DIR / "uploads"))
    MAX_CONTENT_LENGTH = int(os.environ.get("MAX_CONTENT_LENGTH_MB", 100)) * 1024 * 1024  # default 100MB
    ALLOWED_VIDEO_EXTENSIONS = {"mp4", "avi", "mov", "mkv", "webm"}
    ALLOWED_AUDIO_EXTENSIONS = {"wav", "mp3", "ogg", "flac", "m4a"}
    ALLOWED_CSV_EXTENSIONS = {"csv"}
    
    # Privacy & Data Governance Policies
    STORE_RAW_MEDIA = os.environ.get("STORE_RAW_MEDIA", "False").lower() in ("true", "1", "yes")
    CONSENT_REQUIRED_BEFORE_STREAM = True
    DATA_RETENTION_DAYS = int(os.environ.get("DATA_RETENTION_DAYS", 90))
    ANONYMIZE_UNREGISTERED_PARTICIPANTS = True
    
    # Computer Vision & Tracking Parameters
    MIN_PRESENCE_SECONDS = int(os.environ.get("MIN_PRESENCE_SECONDS", 15))
    FACE_MATCH_IOU_THRESHOLD = 0.35
    TRACKER_MAX_DISAPPEARED_FRAMES = 40
    DETECTION_CONFIDENCE_THRESHOLD = 0.50
    
    # Gemini AI Integration
    GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
    
    # Demo Credentials
    DEMO_ADMIN_EMAIL = os.environ.get("DEMO_ADMIN_EMAIL", "admin@academy.edu")
    DEMO_ADMIN_PASSWORD = os.environ.get("DEMO_ADMIN_PASSWORD", "AdminPass123!")
    DEMO_TEACHER_EMAIL = os.environ.get("DEMO_TEACHER_EMAIL", "teacher@academy.edu")
    DEMO_TEACHER_PASSWORD = os.environ.get("DEMO_TEACHER_PASSWORD", "TeacherPass123!")

class TestingConfig(Config):
    """Testing configuration with in-memory or temporary database."""
    TESTING = True
    DATABASE_PATH = ":memory:"
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    STORE_RAW_MEDIA = False
