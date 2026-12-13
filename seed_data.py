"""
Comprehensive Database Seeding Script.
Populates realistic educational data: instructors, students, sessions,
multimodal attendance tracking records, temporal engagement metrics, and recommendations.
"""

from datetime import datetime, timedelta
import math
from config import Config
from backend.models import db, User, Student, ClassSession, AttendanceRecord, EngagementMetric, RecommendationRecord

def seed_database(verbose: bool = True):
    """Seed application database with realistic demo data."""
    if verbose:
        print("[SEED] Clearing old database records...")

    # Drop and recreate schema
    db.drop_all()
    db.create_all()

    # 1. Seed Users (Teacher and Admin)
    if verbose:
        print("[SEED] Creating instructor and administrator accounts...")

    teacher = User(
        email=Config.DEMO_TEACHER_EMAIL,
        full_name="Dr. Sarah Mitchell",
        role="teacher",
        department="Computer Science & AI",
        is_active=True,
        created_at=datetime.utcnow() - timedelta(days=60)
    )
    teacher.set_password(Config.DEMO_TEACHER_PASSWORD)
    db.session.add(teacher)

    admin = User(
        email=Config.DEMO_ADMIN_EMAIL,
        full_name="Dean Robert Vance",
        role="admin",
        department="Academic Affairs & Quality",
        is_active=True,
        created_at=datetime.utcnow() - timedelta(days=90)
    )
    admin.set_password(Config.DEMO_ADMIN_PASSWORD)
    db.session.add(admin)

    db.session.commit()

    # 2. Seed Registered Students
    if verbose:
        print("[SEED] Seeding 20 registered students across two course sections...")

    students_data = [
        # CS402 Section A
        ("CS-2026-001", "Alice Johnson", "alice.j@academy.edu", "CS402 - Section A", "101"),
        ("CS-2026-002", "Benjamin Vance", "ben.vance@academy.edu", "CS402 - Section A", "102"),
        ("CS-2026-003", "Chloe Zhang", "chloe.z@academy.edu", "CS402 - Section A", "103"),
        ("CS-2026-004", "David Kim", "david.kim@academy.edu", "CS402 - Section A", "104"),
        ("CS-2026-005", "Emma Patel", "emma.p@academy.edu", "CS402 - Section A", "105"),
        ("CS-2026-006", "Felix Garcia", "felix.g@academy.edu", "CS402 - Section A", "106"),
        ("CS-2026-007", "Grace Hopper Jr.", "grace.h@academy.edu", "CS402 - Section A", "107"),
        ("CS-2026-008", "Hassan Al-Mansoor", "hassan.m@academy.edu", "CS402 - Section A", "108"),
        ("CS-2026-009", "Isabella Rossi", "isabella.r@academy.edu", "CS402 - Section A", "109"),
        ("CS-2026-010", "Jack Miller", "jack.m@academy.edu", "CS402 - Section A", "110"),

        # CS301 Section B
        ("CS-2026-011", "Kavya Sharma", "kavya.s@academy.edu", "CS301 - Section B", "201"),
        ("CS-2026-012", "Liam O'Connor", "liam.oc@academy.edu", "CS301 - Section B", "202"),
        ("CS-2026-013", "Mia Chen", "mia.chen@academy.edu", "CS301 - Section B", "203"),
        ("CS-2026-014", "Noah Williams", "noah.w@academy.edu", "CS301 - Section B", "204"),
        ("CS-2026-015", "Olivia Taylor", "olivia.t@academy.edu", "CS301 - Section B", "205"),
        ("CS-2026-016", "Paul Anderson", "paul.a@academy.edu", "CS301 - Section B", "206"),
        ("CS-2026-017", "Quinn Murphy", "quinn.m@academy.edu", "CS301 - Section B", "207"),
        ("CS-2026-018", "Rohan Mehta", "rohan.m@academy.edu", "CS301 - Section B", "208"),
        ("CS-2026-019", "Sophia Martinez", "sophia.m@academy.edu", "CS301 - Section B", "209"),
        ("CS-2026-020", "Thomas Scott", "thomas.s@academy.edu", "CS301 - Section B", "210"),
    ]

    student_objects = []
    for sid, name, email, cls, roll in students_data:
        stu = Student(
            student_id=sid,
            full_name=name,
            email=email,
            class_name=cls,
            roll_no=roll,
            is_active=True
        )
        db.session.add(stu)
        student_objects.append(stu)

    db.session.commit()

    # 3. Seed Classroom Sessions
    if verbose:
        print("[SEED] Creating classroom sessions...")

    now = datetime.utcnow()

    # Session 1: Completed Lecture
    sess1 = ClassSession(
        title="Lecture 14: Convolutional Neural Networks & Edge Filters",
        course_name="CS402: Deep Learning",
        class_name="CS402 - Section A",
        teacher_id=teacher.id,
        session_date=(now - timedelta(days=2)).strftime("%Y-%m-%d"),
        started_at=now - timedelta(days=2, hours=3),
        ended_at=now - timedelta(days=2, hours=2, minutes=5),
        status="completed",
        min_presence_seconds=15,
        total_detected_participants=9,
        average_engagement_score=81.4,
        session_notes="High student interaction during the edge convolution filter demonstration."
    )
    db.session.add(sess1)

    # Session 2: Completed Lecture with lower engagement dip
    sess2 = ClassSession(
        title="Lecture 15: Recurrent Networks & Sequence Vanishing Gradients",
        course_name="CS402: Deep Learning",
        class_name="CS402 - Section A",
        teacher_id=teacher.id,
        session_date=(now - timedelta(days=1)).strftime("%Y-%m-%d"),
        started_at=now - timedelta(days=1, hours=4),
        ended_at=now - timedelta(days=1, hours=3, minutes=10),
        status="completed",
        min_presence_seconds=15,
        total_detected_participants=10,
        average_engagement_score=68.2,
        session_notes="Long mathematical derivation caused mid-lecture fatigue. Teacher took note to add quick polls."
    )
    db.session.add(sess2)

    # Session 3: Active Live Lab
    sess3 = ClassSession(
        title="Lab 08: Transfer Learning & ResNet Fine-Tuning",
        course_name="CS402: Deep Learning",
        class_name="CS402 - Section A",
        teacher_id=teacher.id,
        session_date=now.strftime("%Y-%m-%d"),
        started_at=now - timedelta(minutes=35),
        status="active",
        min_presence_seconds=15,
        total_detected_participants=8,
        average_engagement_score=78.5,
        session_notes="Hands-on interactive lab in progress."
    )
    db.session.add(sess3)

    # Session 4: Scheduled Session
    sess4 = ClassSession(
        title="Lecture 16: Attention Mechanisms & Transformer Encoders",
        course_name="CS402: Deep Learning",
        class_name="CS402 - Section A",
        teacher_id=teacher.id,
        session_date=(now + timedelta(days=1)).strftime("%Y-%m-%d"),
        status="scheduled",
        min_presence_seconds=15,
        total_detected_participants=0,
        average_engagement_score=0.0,
        session_notes="Upcoming session on self-attention."
    )
    db.session.add(sess4)

    db.session.commit()

    # 4. Seed Attendance Records for Session 1 & Session 2
    if verbose:
        print("[SEED] Generating attendance tracking records...")

    sec_a_students = student_objects[:10]
    
    # Session 1 Attendance (9 present, 1 absent)
    for i, stu in enumerate(sec_a_students):
        if i == 9: # Jack Miller was absent
            rec = AttendanceRecord(
                session_id=sess1.id,
                student_id=stu.id,
                participant_label=stu.full_name,
                detection_source="video_upload",
                first_seen_seconds=0.0,
                last_seen_seconds=0.0,
                total_duration_seconds=0.0,
                confidence_score=0.0,
                status="Absent",
                is_verified=True,
                verified_by_user_id=teacher.id,
                notes="Did not attend or appear in camera tracking."
            )
        elif i == 8: # Isabella was late
            rec = AttendanceRecord(
                session_id=sess1.id,
                student_id=stu.id,
                participant_label=stu.full_name,
                detection_source="video_upload",
                first_seen_seconds=420.0,
                last_seen_seconds=3100.0,
                total_duration_seconds=2680.0,
                confidence_score=0.88,
                status="Late",
                is_verified=True,
                verified_by_user_id=teacher.id,
                notes="Arrived 7 minutes after start; tracked continuously afterwards."
            )
        else:
            rec = AttendanceRecord(
                session_id=sess1.id,
                student_id=stu.id,
                participant_label=stu.full_name,
                detection_source="video_upload",
                first_seen_seconds=12.0 + (i * 4.0),
                last_seen_seconds=3280.0,
                total_duration_seconds=3268.0,
                confidence_score=0.91 + (i % 5) * 0.015,
                status="Present",
                is_verified=True,
                verified_by_user_id=teacher.id,
                notes="Continuous facial and centroid presence verified."
            )
        db.session.add(rec)

    # Session 2 Attendance (All 10 present, plus 1 anonymous visitor)
    for i, stu in enumerate(sec_a_students):
        rec = AttendanceRecord(
            session_id=sess2.id,
            student_id=stu.id,
            participant_label=stu.full_name,
            detection_source="video_upload",
            first_seen_seconds=10.0 + (i * 3.0),
            last_seen_seconds=3000.0,
            total_duration_seconds=2990.0,
            confidence_score=0.89 + (i % 4) * 0.02,
            status="Present",
            is_verified=True,
            verified_by_user_id=teacher.id,
            notes="Deduplicated participant track verified."
        )
        db.session.add(rec)

    # Add 1 Anonymous participant to demonstrate anonymous ID handling
    anon_rec = AttendanceRecord(
        session_id=sess2.id,
        student_id=None,
        participant_label="Participant #109 (Anonymous)",
        detection_source="video_upload",
        first_seen_seconds=120.0,
        last_seen_seconds=2800.0,
        total_duration_seconds=2680.0,
        confidence_score=0.84,
        status="Pending Review",
        is_verified=False,
        notes="Unrecognized participant track; instructor can map to registered student or archive."
    )
    db.session.add(anon_rec)

    # Session 3 Attendance (Live ongoing)
    for i in range(8):
        stu = sec_a_students[i]
        rec = AttendanceRecord(
            session_id=sess3.id,
            student_id=stu.id,
            participant_label=stu.full_name,
            detection_source="live_camera",
            first_seen_seconds=5.0 + i * 2.0,
            last_seen_seconds=1800.0,
            total_duration_seconds=1795.0,
            confidence_score=0.93,
            status="Present",
            is_verified=False,
            notes="Live stream centroid tracking active."
        )
        db.session.add(rec)

    db.session.commit()

    # 5. Seed Multimodal Engagement Timeline Intervals (Session 1 & 2)
    if verbose:
        print("[SEED] Generating temporal multimodal engagement intervals...")

    # Session 1: Dynamic lecture with high participation
    for idx in range(16):
        t_sec = idx * 180.0 # 3 minute intervals
        # Create a lively curve
        mov = 55.0 + 22.0 * math.sin(idx * 0.7) + (5.0 if idx in (3, 7, 11) else 0.0)
        mov = min(95.0, max(25.0, mov))
        
        speech = 0.55 if idx in (2, 3, 7, 8, 12) else (0.25 if idx in (5, 9) else 0.40)
        db_lvl = -24.0 if speech > 0.5 else (-42.0 if speech < 0.2 else -31.0)
        faces = 9 if idx != 0 else 8
        comp = min(96.0, max(30.0, (mov * 0.45) + (speech * 100 * 0.35) + (max(0, db_lvl + 50) * 0.4)))
        
        ctx = "Q&A Discussion" if speech > 0.5 else ("Quiet Exercise" if speech < 0.2 else "Interactive Lecture")
        
        em = EngagementMetric(
            session_id=sess1.id,
            interval_index=idx,
            timestamp_offset_seconds=t_sec,
            visual_movement_score=round(mov, 1),
            detected_face_count=faces,
            audio_rms_db=round(db_lvl, 1),
            speech_activity_ratio=round(speech, 2),
            composite_engagement_score=round(comp, 1),
            confidence_level=0.88,
            pedagogical_context=ctx,
            observable_summary=f'{{"observable_movement": {round(mov, 1)}, "speech_ratio": {round(speech, 2)}, "sound_db": {round(db_lvl, 1)}}}'
        )
        db.session.add(em)

    # Session 2: Long derivation with mid-point lethargy dip
    for idx in range(15):
        t_sec = idx * 180.0
        # Sluggish dip around idx 6-10
        if 5 <= idx <= 9:
            mov = 24.0 + (idx % 3) * 3.0
            speech = 0.72 # teacher continuous monologue
            db_lvl = -26.0
            ctx = "Continuous Theory Monologue"
        elif idx in (11, 12):
            mov = 62.0
            speech = 0.60
            db_lvl = -22.0
            ctx = "Class Discussion & Poll"
        else:
            mov = 48.0
            speech = 0.38
            db_lvl = -33.0
            ctx = "Conceptual Overview"

        comp = min(95.0, max(25.0, (mov * 0.45) + (speech * 100 * 0.35) + (max(0, db_lvl + 50) * 0.4)))
        em = EngagementMetric(
            session_id=sess2.id,
            interval_index=idx,
            timestamp_offset_seconds=t_sec,
            visual_movement_score=round(mov, 1),
            detected_face_count=10,
            audio_rms_db=round(db_lvl, 1),
            speech_activity_ratio=round(speech, 2),
            composite_engagement_score=round(comp, 1),
            confidence_level=0.85,
            pedagogical_context=ctx,
            observable_summary=f'{{"observable_movement": {round(mov, 1)}, "speech_ratio": {round(speech, 2)}, "sound_db": {round(db_lvl, 1)}}}'
        )
        db.session.add(em)

    db.session.commit()

    # 6. Seed AI & Pedagogical Recommendations
    if verbose:
        print("[SEED] Generating pedagogical recommendations with observable rationales...")

    recs_data = [
        # For Session 1 (CNN Lecture)
        (
            sess1.id,
            "rule_engine",
            "pacing",
            "Maintain High-Interaction Cadence",
            "The combination of frequent audio exchanges and responsive participant posture created an optimal learning flow. Preserve this 10-minute cadence for next week's pooling layer discussion.",
            "Visual posture shift and speech alternation metrics remained stable within the top 20% quintile across intervals 3 through 12.",
            "low",
            "acknowledged"
        ),
        (
            sess1.id,
            "gemini_ai",
            "comprehension_check",
            "Targeted Concept Probe on 2D Kernel Stride",
            "Before transitioning to 3D feature depth, initiate a 90-second rapid comprehension check to ensure students distinguish stride size from dilation.",
            "Multimodal signals exhibited a transient drop in speech response ratio at the 35-minute mark following the mathematical convolution formula slide.",
            "medium",
            "applied"
        ),

        # For Session 2 (RNN Vanishing Gradient Lecture)
        (
            sess2.id,
            "rule_engine",
            "interactive_activity",
            "Insert Active Comprehension Polls During Extended Derivations",
            "Introduce a 60-second multiple-choice poll or peer think-pair-share whenever a theoretical derivation exceeds 12 consecutive minutes.",
            "Continuous teacher monologue (speech ratio > 70%) combined with a 38% decrease in student visual movement between minutes 15 and 30 indicated passive fatigue.",
            "high",
            "open"
        ),
        (
            sess2.id,
            "gemini_ai",
            "micro_break",
            "Scheduled 2-Minute Physical & Mental Reset",
            "Offer a 120-second standing break or allow students to discuss the LSTM cell diagram in pairs before resuming with GRU comparisons.",
            "A steady downward drift in participant movement metrics was recorded across five consecutive intervals with zero student question interruptions.",
            "medium",
            "open"
        )
    ]

    for sid, src, cat, title, desc, rat, prio, stat in recs_data:
        rec = RecommendationRecord(
            session_id=sid,
            source=src,
            category=cat,
            title=title,
            description=desc,
            rationale=rat,
            priority=prio,
            status=stat
        )
        db.session.add(rec)

    db.session.commit()

    if verbose:
        print("[SEED] Database seeding completed successfully!")
        print(f"[SEED] Teacher Account: {Config.DEMO_TEACHER_EMAIL} / {Config.DEMO_TEACHER_PASSWORD}")
        print(f"[SEED] Admin Account:   {Config.DEMO_ADMIN_EMAIL} / {Config.DEMO_ADMIN_PASSWORD}")

if __name__ == "__main__":
    from app import create_app
    app = create_app()
    with app.app_context():
        seed_database(verbose=True)
