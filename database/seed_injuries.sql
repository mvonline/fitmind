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
