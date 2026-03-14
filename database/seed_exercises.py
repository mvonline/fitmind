import os

# Expanded exercise data for seeding
exercises = [
    {
        "name": "Barbell Back Squat",
        "difficulty": "Intermediate",
        "fa_name": "اسکوات هالتر پشت",
        "sv_name": "Knäböj med skivstång",
        "instructions": ["Place barbell on traps", "Feet shoulder width", "Squat to parallel", "Drive up"],
        "cautions": ["Keep back straight", "Don't let knees cave"]
    },
    {
        "name": "Flat Barbell Bench Press",
        "difficulty": "Intermediate",
        "fa_name": "پرس سینه هالتر",
        "sv_name": "Bänkpress",
        "instructions": ["Lie on bench", "Grip barbell", "Lower to chest", "Press up"],
        "cautions": ["Don't bounce off chest", "Keep feet planted"]
    },
    {
        "name": "Conventional Deadlift",
        "difficulty": "Advanced",
        "fa_name": "ددلیفت کلاسیک",
        "sv_name": "Marklyft",
        "instructions": ["Approach bar", "Hinge at hips", "Grip bar", "Pull while keeping back flat"],
        "cautions": ["No rounding of back", "Engage core"]
    }
]

def generate_seed_sql(data):
    lines = []
    for ex in data:
        # Escape single quotes for SQL safety
        instr_list = ["'{}'".format(i.replace("'", "''")) for i in ex['instructions']]
        caut_list = ["'{}'".format(c.replace("'", "''")) for c in ex['cautions']]
        
        instr_array = "ARRAY[" + ", ".join(instr_list) + "]"
        caut_array = "ARRAY[" + ", ".join(caut_list) + "]"
        
        ex_name = ex['name'].replace("'", "''")
        
        lines.append(
            "INSERT INTO exercises (name, difficulty, iranian_translation, swedish_translation, instructions, cautions) "
            "VALUES ('{}', '{}', '{}', '{}', {}, {}) "
            "ON CONFLICT (name) DO NOTHING;".format(
                ex_name, ex['difficulty'], ex['fa_name'], ex['sv_name'], instr_array, caut_array
            )
        )
    return "\n".join(lines)

if __name__ == "__main__":
    sql = generate_seed_sql(exercises)
    output_path = "database/seed_exercises.sql"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(sql)
    print(f"Generated comprehensive seed SQL for {len(exercises)} exercises in {output_path}")
