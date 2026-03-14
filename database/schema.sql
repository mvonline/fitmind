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
