"""
Multimodal Attendance & Engagement Agent
Main Flask Application Entry Point & Web Server.
"""

import os
from flask import Flask, render_template, redirect, url_for, session, send_from_directory, jsonify
from flask_cors import CORS
from config import Config
from backend.models import db, init_db, User, Student, ClassSession, AttendanceRecord, EngagementMetric, RecommendationRecord
from backend.routes import (
    auth_bp,
    student_bp,
    session_bp,
    attendance_bp,
    engagement_bp,
    recommendation_bp,
    report_bp
)

def create_app(config_class=Config):
    """Application factory for the Multimodal Attendance & Engagement Agent."""
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config.from_object(config_class)

    # Enable Cross-Origin Resource Sharing for API client testing
    CORS(app, supports_credentials=True)

    # Initialize Database
    init_db(app)

    # Register API Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(student_bp)
    app.register_blueprint(session_bp)
    app.register_blueprint(attendance_bp)
    app.register_blueprint(engagement_bp)
    app.register_blueprint(recommendation_bp)
    app.register_blueprint(report_bp)

    # Auto-seed database if empty
    with app.app_context():
        _ensure_default_seed(app)

    # ================= UI Page Routes =================

    @app.route("/")
    def index():
        if "user_id" not in session:
            return redirect(url_for("login_page"))
        return redirect(url_for("dashboard_page"))

    @app.route("/login")
    def login_page():
        if "user_id" in session:
            return redirect(url_for("dashboard_page"))
        return render_template("login.html")

    @app.route("/dashboard")
    def dashboard_page():
        if "user_id" not in session:
            return redirect(url_for("login_page"))
        user = db.session.get(User, session["user_id"])
        return render_template("index.html", user=user, active_page="dashboard")

    @app.route("/students")
    def students_page():
        if "user_id" not in session:
            return redirect(url_for("login_page"))
        user = db.session.get(User, session["user_id"])
        return render_template("students.html", user=user, active_page="students")

    @app.route("/sessions")
    def sessions_page():
        if "user_id" not in session:
            return redirect(url_for("login_page"))
        user = db.session.get(User, session["user_id"])
        return render_template("sessions.html", user=user, active_page="sessions")

    @app.route("/live-monitor")
    @app.route("/live-monitor/<int:session_id>")
    def live_monitor_page(session_id=None):
        if "user_id" not in session:
            return redirect(url_for("login_page"))
        user = db.session.get(User, session["user_id"])
        return render_template("live_monitor.html", user=user, active_page="live_monitor", target_session_id=session_id)

    @app.route("/attendance")
    def attendance_page():
        if "user_id" not in session:
            return redirect(url_for("login_page"))
        user = db.session.get(User, session["user_id"])
        return render_template("attendance.html", user=user, active_page="attendance")

    @app.route("/engagement")
    def engagement_page():
        if "user_id" not in session:
            return redirect(url_for("login_page"))
        user = db.session.get(User, session["user_id"])
        return render_template("engagement.html", user=user, active_page="engagement")

    @app.route("/recommendations")
    def recommendations_page():
        if "user_id" not in session:
            return redirect(url_for("login_page"))
        user = db.session.get(User, session["user_id"])
        return render_template("recommendations.html", user=user, active_page="recommendations")

    @app.route("/reports")
    def reports_page():
        if "user_id" not in session:
            return redirect(url_for("login_page"))
        user = db.session.get(User, session["user_id"])
        return render_template("reports.html", user=user, active_page="reports")

    @app.route("/settings")
    def settings_page():
        if "user_id" not in session:
            return redirect(url_for("login_page"))
        user = db.session.get(User, session["user_id"])
        return render_template("settings.html", user=user, active_page="settings")

    @app.errorhandler(404)
    def page_not_found(e):
        return render_template("base.html", error_message="Page Not Found"), 404

    return app

def _ensure_default_seed(app):
    """Seed initial teacher and demo students if database is freshly created."""
    try:
        if User.query.count() == 0:
            from seed_data import seed_database
            seed_database(verbose=False)
    except Exception as e:
        app.logger.warning(f"Auto-seed skipped or completed: {e}")

if __name__ == "__main__":
    app = create_app()
    port = int(os.environ.get("PORT", 5000))
    host = os.environ.get("HOST", "127.0.0.1")
    print(f"\n=======================================================")
    print(f" Multimodal Attendance & Engagement Agent is running!")
    print(f" URL: http://{host}:{port}")
    print(f" Demo Teacher: teacher@academy.edu | Password: TeacherPass123!")
    print(f" Demo Admin:   admin@academy.edu   | Password: AdminPass123!")
    print(f"=======================================================\n")
    app.run(host=host, port=port, debug=True)
