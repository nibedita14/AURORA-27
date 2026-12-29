import os

from collections import defaultdict
from db import get_db_connection
from psycopg.errors import UniqueViolation
from flask import Flask, render_template, request, session, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash

from helpers import login_required

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "dev-key-change-before-deployment"
)


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/events")
def events():
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT
            events.id,
            events.name,
            events.slug,
            events.description,
            categories.name AS category
        FROM events
        JOIN categories
        ON events.category_id = categories.id
        ORDER BY events.id
    """)
    all_events = cursor.fetchall()
    cursor.close()
    connection.close()
    return render_template("events.html", events=all_events)

@app.route("/events/<slug>")
def event_detail(slug):
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT
            events.id,
            events.name,
            events.slug,
            events.description,
            events.event_date,
            events.start_time,
            events.end_time,
            events.venue,
            events.min_team_size,
            events.max_team_size,
            events.registration_open,
            categories.name AS category
        FROM events
        JOIN categories
        ON events.category_id = categories.id
        WHERE events.slug = %s
    """, (slug,))
    event = cursor.fetchone()
    cursor.close()
    connection.close()
    if event is None:
        return "Event not found", 404
    return render_template("event_detail.html", event=event)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        college = request.form.get("college", "").strip()
        password = request.form.get("password", "")
        confirmation = request.form.get("confirmation", "")
        if not full_name or not email or not phone or not password:
            flash("Please fill in all required fields.")
            return redirect(url_for("register"))
        if password != confirmation:
            flash("Passwords do not match.")
            return redirect(url_for("register"))
        if len(password) < 8:
            flash("Password must be at least 8 characters long.")
            return redirect(url_for("register"))
        password_hash = generate_password_hash(password)
        connection = get_db_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("""
                INSERT INTO participants
                    (full_name, email, phone, college, password_hash)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING aurora_id
            """, (full_name, email, phone, college or None, password_hash))
            aurora_id = cursor.fetchone()[0]
            connection.commit()
            return render_template(
                "register_success.html",
                aurora_id=aurora_id
            )
        except UniqueViolation:
            connection.rollback()
            flash("An account with this email already exists.")
            return redirect(url_for("register"))
        finally:
            cursor.close()
            connection.close()
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        aurora_id = request.form.get("aurora_id", "").strip().upper()
        password = request.form.get("password", "")
        if not aurora_id or not password:
            flash("Please enter your AURORA ID and password.")
            return redirect(url_for("login"))
        connection = get_db_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("""
                SELECT id, aurora_id, password_hash
                FROM participants
                WHERE aurora_id = %s
            """, (aurora_id,))
            participant = cursor.fetchone()
        finally:
            cursor.close()
            connection.close()
        if participant is None or not check_password_hash(
            participant[2], password
        ):
            flash("Invalid AURORA ID or password.")
            return redirect(url_for("login"))
        session.clear()
        session["participant_id"] = participant[0]
        session["aurora_id"] = participant[1]
        flash("Login successful!")
        return redirect(url_for("dashboard"))
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.")
    return redirect(url_for("home"))

@app.route("/dashboard")
@login_required
def dashboard():
    if "participant_id" not in session:
        flash("Please log in to access your dashboard.")
        return redirect(url_for("login"))
    connection = get_db_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("""
            SELECT full_name, aurora_id, email, college
            FROM participants
            WHERE id = %s
        """, (session["participant_id"],))
        participant = cursor.fetchone()
        if participant is None:
            session.clear()
            flash("Participant account not found. Please log in again.")
            return redirect(url_for("login"))
        cursor.execute("""
            SELECT
                events.name,
                events.slug,
                events.event_date,
                events.start_time,
                events.end_time,
                events.venue,
                categories.name AS category
            FROM event_registrations
            JOIN events
                ON event_registrations.event_id = events.id
            JOIN categories
                ON events.category_id = categories.id
            WHERE event_registrations.participant_id = %s
              AND event_registrations.status = 'Registered'
            ORDER BY events.event_date, events.start_time
        """, (session["participant_id"],))
        registered_events = cursor.fetchall()
        cursor.execute("""
            SELECT
                categories.name,
                COUNT(*) 
            FROM event_registrations
            JOIN events
                ON event_registrations.event_id = events.id
            JOIN categories
                ON events.category_id = categories.id
            WHERE event_registrations.participant_id = %s
              AND event_registrations.status = 'Registered'
            GROUP BY categories.name
            ORDER BY categories.name
        """, (session["participant_id"],))
        category_counts = cursor.fetchall()
    finally:
        cursor.close()
        connection.close()
    return render_template(
        "dashboard.html",
        participant=participant,
        registered_events=registered_events,
        category_counts=category_counts
    )

@app.route("/event/<slug>/participant_reg", methods=["GET", "POST"])
@app.route("/event/<slug>/participant_reg", methods=["GET", "POST"])
def l_r_events(slug):
    if "participant_id" not in session:
        flash("Please register and log in before registering for an event.")
        return redirect(url_for("login"))
    connection = get_db_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("""
            SELECT id, name, slug, registration_open
            FROM events
            WHERE slug = %s
        """, (slug,))
        event = cursor.fetchone()
        if event is None:
            return "Event not found", 404
        if not event[3]:
            flash("Registration for this event is closed.")
            return redirect(url_for("event_detail", slug=slug))
        if request.method == "POST":
            cursor.execute("""
                INSERT INTO event_registrations
                    (participant_id, event_id, status)
                VALUES (%s, %s, %s)
                ON CONFLICT (participant_id, event_id) DO NOTHING
            """, (session["participant_id"], event[0], "Registered"))
            connection.commit()
            if cursor.rowcount == 0:
                flash("You are already registered for this event.")
            else:
                flash("Congratulations! Your event registration is successful.")
            return redirect(url_for("dashboard"))
        return render_template("confirm.html", event=event)
    finally:
        cursor.close()
        connection.close()

@app.route("/schedule")
def schedule():
    connection = get_db_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("""
            SELECT
                events.name,
                events.slug,
                events.description,
                events.event_date,
                events.start_time,
                events.end_time,
                events.venue,
                categories.name AS category
            FROM events
            JOIN categories
                ON events.category_id = categories.id
            ORDER BY events.event_date, events.start_time
        """)
        events = cursor.fetchall()
    finally:
        cursor.close()
        connection.close()
    grouped_events = defaultdict(list)
    for event in events:
        grouped_events[event[3]].append(event)
    schedule_days = [
        {"date": date, "events": day_events}
        for date, day_events in sorted(grouped_events.items())
    ]
    return render_template(
        "schedule.html",
        schedule_days=schedule_days
    )

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/faq")
def faq():
    return render_template("faq.html")