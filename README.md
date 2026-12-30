# AURORA 2027 — A Universe of Possibilities

AURORA is a three-day multidisciplinary university festival concept that brings together technology, science, management, creativity, culture and gaming under one roof. Designed as a space for curious minds, passionate creators and competitive spirits, AURORA celebrates the freedom to explore, the courage to experiment and the excitement of discovering something new.

## Live Website Link - https://aurora-27.vercel.app/

## Features

- **Homepage:** Festival introduction, countdown timer, and navigation.
- **Event Discovery:** Browse events across multiple categories.
- **Event Details:** View event descriptions, schedules, venues, and team-size information.
- **Participant Registration:** Create an account and receive a unique AURORA ID.
- **Authentication:** Log in securely using an AURORA ID and password.
- **Event Registration:** Register for multiple events using one participant account.
- **Personalized Dashboard:** View profile information, AURORA_ID, registered events, and registration statistics.
- **Schedule:** Explore the three-day festival schedule.
- **About and FAQ:** Find festival information and answers to common questions.
- **Dark/Light Mode:** Switch between two visual themes.

## Technology Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript
- **Database:** PostgreSQL
- **Database Driver:** Psycopg
- **Authentication:** Werkzeug password hashing
- **Environment Management:** python-dotenv

## Project Structure

Aurora/
├── app.py
├── db.py
├── helpers.py
├── schema.sql
├── seed.sql
├── requirements.txt
├── templates/
│   ├── layout.html
│   ├── index.html
│   ├── events.html
│   ├── event_detail.html
│   ├── register.html
│   ├── login.html
│   ├── dashboard.html
│   ├── schedule.html
│   ├── about.html
│   ├── faq.html
│   └── confirm.html
└── static/
    ├── css/
    ├── js/
    ├── images/
    └── videos/

## Running Locally

### 1. Clone the repository

git clone <https://github.com/nibedita14/AURORA-27>
cd Aurora

### 2. Create and activate a virtual environment

python3 -m venv .venv
source .venv/bin/activate

### 3. Install dependencies

pip install -r requirements.txt

### 4. Configure environment variables

Create a `.env` file in the project root:

SECRET_KEY=your_secret_key
DB_HOST=localhost
DB_NAME=aurora_db
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_PORT=5432

Use your own local PostgreSQL credentials. Never commit `.env` to GitHub.

### 5. Set up the database

Create the PostgreSQL database, then execute the schema and seed files:

psql -U your_database_user -d aurora_db -f schema.sql
psql -U your_database_user -d aurora_db -f seed.sql

### 6. Start the Flask application

python3 -m flask --app app run --debug

Open `http://127.0.0.1:5000` in your browser.

## Database Design

The PostgreSQL database includes tables for:

- **categories:** Festival event categories.
- **events:** Event information, schedules, venues, and registration settings.
- **participants:** Participant profiles, unique AURORA IDs, and password hashes.
- **event_registrations:** Records linking participants to their registered events.

## Design Philosophy

AURORA uses a futuristic visual identity inspired by the colours and atmosphere of the aurora. Its interface combines a midnight-navy background, electric violet accents, cyan highlights, and cinematic visual elements.

The goal is to make event discovery and participant registration feel intuitive while maintaining a consistent festival identity.

## Project Status

The core festival browsing, participant authentication, and individual event-registration workflows have been developed. Deployment configuration and further improvements are ongoing.

---
