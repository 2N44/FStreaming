/*CREATE TABLE workflow_status (
    id INTEGER PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
    status VARCHAR(10)
)
INSERT INTO workflow_status (status) VALUES
    ('Created'),
    ('Processing'),
    ('Done'),
    ('Failed');
CREATE TABLE job_status (
    id INTEGER PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
    status VARCHAR(10)
);
INSERT INTO job_status (status) VALUES
    ('Created'),
    ('Waiting'),
    ('Downloaded'),
    ('Tagged'),
    ('Failed');
*/
CREATE TABLE workflow (
    id INTEGER PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
    workflow_status INTEGER NOT NULL,
    uri VARCHAR(255) NOT NULL,
    status_message VARCHAR(255) DEFAULT NULL
);
CREATE TABLE job (
    id INTEGER PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
    workflow_id INTEGER REFERENCES workflow (id),
    job_status INTEGER NOT NULL,
    download_uri TEXT NOT NULL,
    search_term VARCHAR(255) NOT NULL,
    status_message VARCHAR(255) DEFAULT NULL
);
CREATE TABLE metadata (
    id INTEGER PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
    job_id INTEGER REFERENCES job (id),
    title VARCHAR(50) NOT NULL,
    album VARCHAR(50) NOT NULL,
    artists VARCHAR(255) NOT NULL,
    album_artists VARCHAR(255) NOT NULL,
    track INTEGER NOT NULL,
    total_track INTEGER NOT NULL,
    art_uri VARCHAR(255) NOT NULL,
    bpm INTEGER NOT NULL,
    publishers VARCHAR(255) NOT NULL,
    lyrics TEXT NOT NULL,
    genres VARCHAR(255),
    length INTEGER NOT NULL,
    language VARCHAR(3) NOT NULL,
    composers VARCHAR(255) NOT NULL,
    mix_artists VARCHAR(255) NOT NULL,
    disc INTEGER NOT NULL,
    total_disc INTEGER NOT NULL,
    date TIMESTAMP NOT NULL
)

