CREATE TABLE categories (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    slug VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE events (
    id SERIAL PRIMARY KEY,
    category_id INTEGER NOT NULL REFERENCES categories(id),
    name VARCHAR(150) NOT NULL,
    slug VARCHAR(150) NOT NULL UNIQUE,
    description TEXT NOT NULL,
    event_date DATE,
    venue VARCHAR(200),
    registration_deadline TIMESTAMP,
    min_team_size INTEGER NOT NULL DEFAULT 1,
    max_team_size INTEGER NOT NULL DEFAULT 1,
    registration_open BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CHECK (min_team_size >= 1),
    CHECK (max_team_size >= min_team_size)
);

CREATE TABLE participants (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    aurora_id VARCHAR(20)
    GENERATED ALWAYS AS (
    'AUR27-' || LPAD(id::TEXT, 6, '0')
    ) STORED UNIQUE,
    full_name VARCHAR(150) NOT NULL,
    email VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    college VARCHAR(200),
    password_hash TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CHECK (LENGTH(TRIM(full_name)) > 0)
);

CREATE TABLE event_registrations (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    participant_id BIGINT NOT NULL
    REFERENCES participants(id) ON DELETE CASCADE,
    event_id INTEGER NOT NULL
    REFERENCES events(id) ON DELETE RESTRICT,
    registered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(30) NOT NULL DEFAULT 'Registered',
    UNIQUE (participant_id, event_id),
    CHECK (
        status IN ('Registered', 'Cancelled', 'Waitlisted')
    )
);

CREATE UNIQUE INDEX unique_participant_email
    ON participants (LOWER(email));
