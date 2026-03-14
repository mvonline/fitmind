-- Enable pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- User Profile Table
CREATE TABLE user_profiles (
    user_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email TEXT UNIQUE NOT NULL,
    full_name TEXT,
    bio_gender TEXT CHECK (bio_gender IN ('male', 'female', 'other')),
    date_of_birth DATE,
    height_cm FLOAT,
    weight_kg FLOAT,
    activity_level FLOAT, -- 1.2 to 1.9
    goal TEXT, -- 'cut', 'bulk', 'maintain', 'strength', 'health'
    experience_level TEXT, -- 'beginner', 'intermediate', 'advanced'
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Muscles Table
CREATE TABLE muscles (
    id SERIAL PRIMARY KEY,
    name TEXT UNIQUE NOT NULL,
    category TEXT -- 'chest', 'back', 'legs', etc.
);

-- Exercise Knowledge Base
CREATE TABLE exercises (
    id SERIAL PRIMARY KEY,
    name TEXT UNIQUE NOT NULL,
    description TEXT,
    primary_muscle_id INTEGER REFERENCES muscles(id),
    secondary_muscles INTEGER[], -- Array of muscle IDs
    equipment TEXT[],
    difficulty TEXT,
    embedding vector(1536), -- For semantic search (e.g., Ada-002 or similar)
    instructions TEXT[],
    cautions TEXT[],
    iranian_translation TEXT,
    swedish_translation TEXT
);

-- Injury Protocol Library
CREATE TABLE injury_protocols (
    id SERIAL PRIMARY KEY,
    name TEXT UNIQUE NOT NULL,
    red_flags TEXT[],
    forbidden_movements TEXT[],
    rehab_movements TEXT[],
    phase_1_instructions TEXT,
    phase_2_instructions TEXT
);

-- User Logs (Workout)
CREATE TABLE workout_logs (
    id SERIAL PRIMARY KEY,
    user_id UUID REFERENCES user_profiles(user_id),
    exercise_id INTEGER REFERENCES exercises(id),
    sets INTEGER,
    reps INTEGER,
    weight FLOAT,
    rpe FLOAT,
    logged_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
-- Muscle Anatomy Seed Data
INSERT INTO muscles (name, category) VALUES 
('Pectoralis Major', 'Chest'),
('Pectoralis Minor', 'Chest'),
('Latissimus Dorsi', 'Back'),
('Trapezius', 'Back'),
('Rhomboids', 'Back'),
('Erector Spinae', 'Back'),
('Quadriceps', 'Legs'),
('Hamstrings', 'Legs'),
('Gluteus Maximus', 'Legs'),
('Gastrocnemius', 'LegS'),
('Anterior Deltoid', 'Shoulders'),
('Lateral Deltoid', 'Shoulders'),
('Posterior Deltoid', 'Shoulders'),
('Biceps Brachii', 'Arms'),
('Triceps Brachii', 'Arms'),
('Rectus Abdominis', 'Core'),
('Obliques', 'Core');
-- Injury Protocol Seed Data
INSERT INTO injury_protocols (name, red_flags, forbidden_movements, rehab_movements, phase_1_instructions) VALUES 
(
    'Lumbar Disc Herniation', 
    ARRAY['Radiating leg pain', 'Numbness in groin', 'Loss of bladder control'],
    ARRAY['Heavy Squats', 'Deadlifts', 'Spinal Flexion'],
    ARRAY['McKenzie Press-ups', 'Bird-Dog', 'Plank'],
    'Focus on spinal neutrality and inflammation reduction. Avoid sitting for long periods.'
),
(
    'Shoulder Impingement',
    ARRAY['Sharp pain on overhead reach', 'Inability to sleep on side'],
    ARRAY['Upright Rows', 'Behind neck press'],
    ARRAY['External Rotations', 'Face Pulls', 'Scapular pushups'],
    'Restore range of motion without inflammation. Avoid heavy overhead pressing.'
);
INSERT INTO exercises (name, difficulty, iranian_translation, swedish_translation, instructions, cautions) VALUES ('Barbell Back Squat', 'Intermediate', 'Ø§Ø³Ú©ÙˆØ§Øª Ù‡Ø§Ù„ØªØ± Ù¾Ø´Øª', 'KnÃ¤bÃ¶j med skivstÃ¥ng', ARRAY['Place barbell on traps', 'Feet shoulder width', 'Squat to parallel', 'Drive up'], ARRAY['Keep back straight', 'Don''t let knees cave']) ON CONFLICT (name) DO NOTHING;
INSERT INTO exercises (name, difficulty, iranian_translation, swedish_translation, instructions, cautions) VALUES ('Flat Barbell Bench Press', 'Intermediate', 'Ù¾Ø±Ø³ Ø³ÛŒÙ†Ù‡ Ù‡Ø§Ù„ØªØ±', 'BÃ¤nkpress', ARRAY['Lie on bench', 'Grip barbell', 'Lower to chest', 'Press up'], ARRAY['Don''t bounce off chest', 'Keep feet planted']) ON CONFLICT (name) DO NOTHING;
INSERT INTO exercises (name, difficulty, iranian_translation, swedish_translation, instructions, cautions) VALUES ('Conventional Deadlift', 'Advanced', 'Ø¯Ø¯Ù„ÛŒÙØª Ú©Ù„Ø§Ø³ÛŒÚ©', 'Marklyft', ARRAY['Approach bar', 'Hinge at hips', 'Grip bar', 'Pull while keeping back flat'], ARRAY['No rounding of back', 'Engage core']) ON CONFLICT (name) DO NOTHING;
