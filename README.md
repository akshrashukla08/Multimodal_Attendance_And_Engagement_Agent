# Multimodal Attendance & Engagement Agent
### AI-Powered Classroom Attendance and Engagement Intelligence Platform

A complete full-stack educational technology system designed for universities, colleges, and professional training environments. It combines **OpenCV computer vision**, **acoustic signal processing**, **deduplicated participant tracking**, **Chart.js analytics**, and **Google Gemini AI pedagogical recommendations** (with a deterministic rule-based fallback).

---

## 📋 Table of Contents
1. [Key Features](#-key-features)
2. [Technology Stack](#-technology-stack)
3. [Architecture Overview](#-architecture-overview)
4. [Prerequisites & Quickstart](#-prerequisites--quickstart)
5. [Demo Credentials](#-demo-credentials)
6. [Mentor Demonstration Walkthrough](#-mentor-demonstration-walkthrough)
7. [REST API Endpoints](#-rest-api-endpoints)
8. [Running Unit & Integration Tests](#-running-unit--integration-tests)
9. [Ethical AI, Privacy & Governance](#-ethical-ai-privacy--governance)
10. [Known Limitations & Future Roadmap](#-known-limitations--future-roadmap)

---

## 🌟 Key Features

- **Automated Computer Vision Attendance**: Detects participants using OpenCV and tracks them across frames via a **Centroid Tracker**. Implements **configurable minimum presence thresholds** (e.g. 15s) and **deduplication** so that a person moving around is never multi-counted.
- **Anonymous ID Protection**: If identity recognition is not configured or consent is anonymous, students are labeled as `Participant #101` rather than faking identification. Instructors can map tracks to registered students during review.
- **Multimodal Engagement Telemetry**: Evaluates observable physical signals:
  - *Visual*: Centroid displacement rate & bounding-box drift (normalized 0–100 movement proxy).
  - *Acoustic*: RMS sound levels (dBFS), energy thresholding, and Voice Activity Detection (VAD) speech ratios.
- **AI Teaching Recommendations**: Aggregates session indicators to suggest real-time interventions (e.g., insert interactive comprehension poll, offer a 2-minute micro-break during prolonged lectures, address elevated cross-talk).
  - Powered by **Google Gemini API** (`gemini-2.5-flash`) via secure server-side calls.
  - Automatically falls back to a deterministic **Pedagogical Rule Engine** if no API key is supplied.
- **Student Roster Management**: Full CRUD interface with bulk CSV import and export.
- **Certified Reporting & CSV Export**: Print-friendly official reports styled via dedicated `@media print` CSS, plus instantaneous CSV downloads.
- **Privacy by Design**: Mandatory modal consent before camera/mic access, real-time in-memory processing, zero retention of raw video files, and no punitive automated disciplinary actions.

---

## 🛠 Technology Stack

| Layer | Technologies |
|---|---|
| **Frontend** | HTML5, CSS3 (Modern Blue/White theme, CSS Grid/Flexbox), Vanilla JavaScript (Modular ES6), Chart.js |
| **Backend** | Python 3.9+, Flask, Flask-CORS, Werkzeug (Password Hashing & Sessions) |
| **Database** | SQLite with SQLAlchemy 2.x ORM |
| **Computer Vision** | OpenCV (`cv2`) Face Detection & Centroid Proximity Tracker |
| **Audio Processing** | Python standard `wave`, `struct`, `math` RMS decibel & Voice Activity Detection |
| **AI Recommendations**| Google Gemini API (`google-genai` / REST) + Pedagogical Rule Engine Fallback |
| **Testing** | Python `unittest` suite (`run_tests.py`) |

---

## 📐 Architecture Overview

```
Multimodal Attendance & Engagement Agent/
├── .env.example               # Environment template
├── requirements.txt           # Project dependencies
├── app.py                     # Main Flask Application & WSGI runner
├── config.py                  # Environment & security configuration
├── seed_data.py               # Comprehensive database seeder
├── run_tests.py               # Unified test runner
├── tests/                     # Unit & integration tests
│   ├── test_auth.py           # Authentication & password hashing tests
│   ├── test_cv_tracker.py     # Centroid tracking & deduplication tests
│   ├── test_audio_analysis.py # Audio RMS & VAD signal tests
│   ├── test_recommendations.py# Rule engine & AI fallback tests
│   └── test_api_endpoints.py  # REST API endpoint tests
├── backend/
│   ├── models/                # SQLAlchemy database models
│   ├── routes/                # Flask REST blueprints
│   ├── vision/                # OpenCV detector, tracker, video processor
│   ├── audio/                 # Acoustic analyzer & synthetic wave generator
│   ├── recommendations/       # Gemini AI client & Pedagogical Rule Engine
│   └── utils/                 # Privacy guard, validators, export helpers
├── static/
│   ├── css/                   # Responsive style.css & print-friendly print.css
│   ├── js/                    # Client-side controllers for all dashboard pages
│   └── samples/               # Ready-to-import sample_students.csv
└── templates/                 # Semantic HTML5 dashboard templates
```

---

## 🚀 Prerequisites & Quickstart

### 1. Prerequisites
- Python 3.9, 3.10, 3.11, or 3.12 installed.
- Optional: Google Gemini API Key (only if testing live Gemini recommendations; rule-based recommendations work out of the box).

### 2. Installation Commands

Open your terminal (PowerShell or Bash) in the project directory:

```bash
# 1. (Optional but recommended) Create a virtual environment
python -m venv venv

# Windows PowerShell:
.\venv\Scripts\Activate.ps1

# Linux / macOS:
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create your .env file
cp .env.example .env

# Optional: To enable live Google Gemini AI recommendations, edit .env:
# GEMINI_API_KEY=your_actual_gemini_api_key_here
```

### 3. Initialize & Seed Demo Database
Populate the database with realistic courses, registered students, completed lectures, attendance records, and engagement timelines:

```bash
python seed_data.py
```

### 4. Run the Application

```bash
python app.py
```

Open your browser and navigate to:
👉 **`http://127.0.0.1:5000`**

---

## 🔑 Demo Credentials

| Role | Email | Password | Permissions |
|---|---|---|---|
| **Course Instructor** | `teacher@academy.edu` | `TeacherPass123!` | Create sessions, upload recordings, live monitor, verify attendance, view AI recommendations |
| **Institutional Admin** | `admin@academy.edu` | `AdminPass123!` | Full directory management, data retention policies, institutional analytics |

> 💡 **Tip:** On the `/login` screen, click the **"Teacher: Dr. Sarah Mitchell"** or **"Admin: Dean Robert Vance"** pills to automatically fill in the credentials with one click!

---

## 🎓 Mentor Demonstration Walkthrough

When presenting this project to your college mentor, follow this recommended walkthrough order:

### Step 1: Login & Role Authentication (`/login`)
- Point out the clean academic interface.
- Click the **"Teacher Demo"** pill to auto-populate credentials.
- Click **"Sign In to Portal"**. The system validates credentials via server-side secure password hashing and sets an authenticated session.

### Step 2: Executive Dashboard (`/dashboard`)
- Showcase the high-level **KPI cards**: Total Students (20), Attendance Rate (~90%), Average Engagement Score (81.4/100), and Active Sessions.
- Point out the **Ethical AI Governance Notice**: The system explicitly clarifies that observable signals are instructional aids, not brain/emotion readers.
- Review the interactive **Chart.js Attendance Trends** and **Engagement Timeline** graphs.
- Inspect the **Recent Activity Stream** showing recent lectures.

### Step 3: Student Management & CSV Roster (`/students`)
- Show the registered student roster (e.g., `CS-2026-001 Alice Johnson`).
- Search by name or filter by course section (`CS402 - Section A`).
- Click **"Import CSV"** &rarr; select the provided `static/samples/sample_students.csv` file to demonstrate bulk enrollment.
- Click **"Export CSV"** to download the clean student roster.

### Step 4: Session Intake & Automated Video Processing (`/sessions`)
- Show the session list featuring completed lectures and scheduled labs.
- Click **"Schedule / Create Session"** to create a new session with configurable **Minimum Continuous Presence Duration (e.g. 15s)**.
- Demonstrate **Video Processing**:
  - Click **"Upload Video"** on any session.
  - Select any video file (e.g., an MP4).
  - Watch the pipeline progress bar: The OpenCV vision module extracts face tracks with centroid deduplication, the acoustic analyzer computes RMS decibel and speech ratios, and the recommendation engine produces actionable feedback.
  - Notice that raw video files are immediately cleaned up after processing to respect user privacy!

### Step 5: Live Classroom Room (`/live-monitor`)
- Select a target class session from the dropdown.
- Click **"Activate Live Camera & Mic"**:
  - A privacy consent modal appears: explicit consent is required.
  - The browser requests webcam/microphone access and processes frames locally.
- **Demo Simulator Mode**: If demonstrating on a laptop without a second camera or in a quiet room, click **"Toggle Demo Simulator"**:
  - The simulator runs an animated classroom canvas showing 4 tracked participants with bounding boxes (`Part #101`, `Part #102`...).
  - Real-time telemetry gauges dynamically update: **Participants in Frame**, **Visual Movement Proxy**, **Acoustic Decibel Meter**, and **Composite Engagement Score**.
  - Telemetry is ingested into the backend via REST.

### Step 6: Attendance Verification & Override Review (`/attendance`)
- Select **"CS402: Deep Learning - Lecture 14"** or **"Lecture 15"**.
- Point out how detected participants have exact **Presence Duration** (e.g., `3268s`), **Detector Confidence** (e.g., `93%`), and **Status** (`Present`, `Late`, `Absent`).
- Highlight **Anonymous ID Protection**: Notice `Participant #109 (Anonymous)`.
  - Click **"Review & Map"** &rarr; easily link the anonymous track to a registered student or override their status.
- Click **"Finalize Session Attendance"** to officially certify attendance.
- Click **"Export CSV"** to download the timestamped attendance sheet.

### Step 7: Engagement Signal Analytics (`/engagement`)
- Select a session to inspect the **Multimodal Interval Timeline**.
- Explain the multi-signal graph:
  - **Solid Blue Line**: Composite Engagement Index.
  - **Dashed Indigo Line**: Observable Visual Movement Proxy.
  - **Green Line**: Speech Activity Ratio (VAD).
- Scroll down to the **Temporal Interval Breakdown** table showing 15-second granular windows, pedagogical context ("Interactive Lecture", "Q&A Discussion", "Continuous Theory Monologue"), and model confidence.

### Step 8: AI & Pedagogical Recommendations (`/recommendations`)
- View coaching insights derived from the session's signals.
- Notice the **Transparent Observable Rationale** box on each card:
  - *Example:* *"Continuous teacher monologue (speech ratio > 70%) combined with a 38% decrease in student visual movement between minutes 15 and 30 indicated passive fatigue."*
- Demonstrate instructor actions: Click **"Acknowledge"**, **"Apply In Next Class"**, or **"Dismiss"** (providing a reason).
- Click **"Generate / Refresh Insights"** to demonstrate on-demand execution.

### Step 9: Official Printable Reports (`/reports`)
- Select a session.
- Showcase the comprehensive executive report layout with attendance breakdown and recommendations.
- Click **"Print Report / Save PDF"**: The print-friendly stylesheet (`print.css`) cleans up UI chrome, sidebars, and buttons, generating a certified institutional document.

### Step 10: Governance & Settings (`/settings`)
- View system health diagnostics (OpenCV Tracker, Acoustic Core, Gemini AI status, Ephemeral Media policy).
- Review data retention configuration and the **Ethical AI Declaration**.

---

## 📡 REST API Endpoints

### Authentication
- `POST /api/auth/login` - Authenticate user & start session
- `POST /api/auth/logout` - Clear user session
- `GET /api/auth/me` - Get authenticated user profile

### Students
- `GET /api/students` - List students (supports `?class_name=` and `?search=`)
- `POST /api/students` - Create new student
- `GET /api/students/<id>` - Get student details
- `PUT /api/students/<id>` - Update student record
- `DELETE /api/students/<id>` - Soft archive student
- `POST /api/students/import-csv` - Bulk CSV import
- `GET /api/students/export-csv` - Download student roster as CSV

### Sessions
- `GET /api/sessions` - List class sessions
- `POST /api/sessions` - Create class session
- `GET /api/sessions/<id>` - Get session details with attendees & metrics
- `POST /api/sessions/<id>/start` - Start live session
- `POST /api/sessions/<id>/pause` - Pause session
- `POST /api/sessions/<id>/end` - Finalize session
- `POST /api/sessions/<id>/upload-video` - Process recorded video file

### Attendance
- `GET /api/attendance` - Query attendance records (`?session_id=`, `?status=`)
- `PUT /api/attendance/<id>` - Review/override status, link student ID
- `POST /api/attendance/<id>/verify` - Verify individual record
- `POST /api/attendance/session/<session_id>/finalize` - Finalize all records
- `GET /api/attendance/session/<session_id>/export-csv` - Export attendance CSV

### Engagement & Recommendations
- `GET /api/engagement/<session_id>` - Get timeline intervals & summary
- `POST /api/engagement/<session_id>/ingest-frame` - Ingest real-time telemetry
- `GET /api/recommendations/<session_id>` - List recommendations
- `POST /api/recommendations/<session_id>/generate` - Generate AI/rule recommendations
- `PUT /api/recommendations/<id>/status` - Update status (acknowledged, applied, dismissed)

### Reports & Privacy
- `GET /api/reports/dashboard` - Executive KPI metrics & trends
- `GET /api/reports/class-summary` - Course section breakdown
- `GET /api/reports/printable/<session_id>` - Printable report data
- `GET /api/reports/privacy-policy` - Institutional privacy statement

---

## 🧪 Running Unit & Integration Tests

The test suite covers authentication, password hashing, OpenCV participant tracking deduplication, minimum presence duration thresholds, audio analysis (RMS and VAD), pedagogical rule recommendations, and REST APIs:

```bash
# Run the automated test runner
python run_tests.py
```

Expected output:
```
=======================================================
 Running Multimodal Attendance & Engagement Agent Tests
=======================================================

test_audio_file_analysis (test_audio_analysis.TestAudioAnalysis) ... ok
test_nonexistent_audio_file_fallback (test_audio_analysis.TestAudioAnalysis) ... ok
test_attendance_and_finalize (test_api_endpoints.TestAPIEndpoints) ... ok
test_dashboard_report_metrics (test_api_endpoints.TestAPIEndpoints) ... ok
test_session_lifecycle (test_api_endpoints.TestAPIEndpoints) ... ok
test_student_crud (test_api_endpoints.TestAPIEndpoints) ... ok
test_login_invalid_credentials (test_auth.TestAuth) ... ok
test_login_success_and_session (test_auth.TestAuth) ... ok
test_logout (test_auth.TestAuth) ... ok
test_password_hashing (test_auth.TestAuth) ... ok
test_detector_safe_fallback (test_cv_tracker.TestCVTracker) ... ok
test_minimum_presence_threshold (test_cv_tracker.TestCVTracker) ... ok
test_multiple_distinct_participants (test_cv_tracker.TestCVTracker) ... ok
test_track_initialization_and_deduplication (test_cv_tracker.TestCVTracker) ... ok
test_fatigue_trend_triggers_break (test_recommendations.TestRecommendations) ... ok
test_monologue_triggers_interactive_recommendation (test_recommendations.TestRecommendations) ... ok
test_recommendation_engine_fallback_when_no_api_key (test_recommendations.TestRecommendations) ... ok

----------------------------------------------------------------------
Ran 17 tests in 1.482s

OK
[SUCCESS] All unit & integration tests passed!
```

---

## 🛡 Ethical AI, Privacy & Governance

Educational institutions operate under strict student privacy guidelines (e.g. FERPA, GDPR). This system adheres to strict principles:

1. **Observable Physical Proxies vs Internal States**:
   The system measures physical signals (visual movement displacement, centroid drift, acoustic decibels, speech bursts). It **never claims** to detect student comprehension, sincere emotions, or cognitive capability from facial appearance alone.
2. **Prohibition of Automated Disciplinary Actions**:
   Attendance and engagement analytics are designed as supportive coaching tools for instructors to refine their teaching cadence, never for punitive actions against students.
3. **Ephemeral Media Storage**:
   Uploaded videos and audio streams are processed in memory and purged immediately after feature extraction. Raw recordings are never stored by default.
4. **Explicit Consent**:
   Cameras and microphones are never activated silently. A transparent consent dialog precedes all stream initiations.

---

## 🔮 Known Limitations & Future Roadmap

- **Identity Matching**: Currently uses stable centroid tracking (`Participant #101`) and links to registered students via instructor review. An optional voluntary facial recognition consent envelope (e.g. via MediaPipe FaceMesh / FaceNet with explicit opt-in) is planned for future releases.
- **Multi-Camera Sync**: In large lecture halls with multiple camera angles, spatial re-identification across overlapping camera fields of view would further enhance tracking coverage.
- **Text-to-Speech Interventions**: Future versions can optionally whisper audio prompts directly to the teacher's earbud during live lectures.

---

## 📄 License
Academic & Educational Use Only. Developed for institutional pair-programming and educational research.

---

## Created By 
Akshra shukla
