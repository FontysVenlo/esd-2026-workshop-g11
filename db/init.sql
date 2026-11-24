-- Runs once, the first time the Postgres container starts with an empty volume.

-- Tables
CREATE TABLE students (
    id   SERIAL PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE classes (
    id         SERIAL PRIMARY KEY,
    student_id INTEGER NOT NULL REFERENCES students(id),
    class_name TEXT NOT NULL,
    day        TEXT NOT NULL CHECK (day IN ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday')),
    time       TIME NOT NULL
);

-- Seed data

-- Students
INSERT INTO students (name) VALUES
    ('Jennifer'),  -- id 1
    ('Nick'),      -- id 2
    ('Paul');      -- id 3

-- Classes
INSERT INTO classes (student_id, class_name, day, time) VALUES
    -- Jennifer (id 1)
    (1, 'Software Factory',                'Monday',    '08:30'),
    (1, 'Colloquium',                      'Tuesday',   '09:00'),
    (1, 'Professional Skills',             'Wednesday', '13:00'),
    (1, 'Enterprise Software Development', 'Wednesday', '15:30'),
    (1, 'Project Management',              'Friday',    '12:30'),

    -- Nick (id 2)
    (2, 'Software Factory',                'Tuesday',   '10:30'),
    (2, 'Software Factory',                'Wednesday', '11:00'),
    (2, 'Enterprise Software Development', 'Thursday',  '14:30'),
    (2, 'Project Management',              'Friday',    '12:30'),

    -- Paul (id 3)
    (3, 'Colloquium',                      'Tuesday',   '09:00'),
    (3, 'Enterprise Software Development', 'Wednesday', '15:30'),
    (3, 'Professional Skills',             'Thursday',  '12:00'),
    (3, 'Software Factory',                'Friday',    '08:30');
