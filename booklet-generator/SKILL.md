---
name: fitmind-booklet-generator
description: "Training booklet and program document generator for FitMind AI. Use when a user requests a training booklet, program PDF, workout PDF, weekly plan document, exercise guide, personal training manual, body-part program document, or says 'make me a PDF', 'generate my program', 'create a booklet for [body part/goal]', 'I want a printable plan', or 'give me a weekly schedule I can download'. Generates fully personalized DOCX/PDF training booklets with AI-generated exercise images, muscle anatomy, step-by-step instructions, and progress tracking sheets. Available for Pro and Elite subscribers only."
---

# FitMind Booklet Generator

## Booklet Types

| Type | Trigger | Content |
|------|---------|---------|
| Weekly Program Booklet | "Generate my weekly plan" | Full 7-day schedule with all exercises |
| Body-Part Focus Booklet | "I want a leg program" / "neck exercises" | Targeted exercises for specific region |
| Rehabilitation Booklet | "I have ACL injury program" | Phase-based rehab protocol |
| Goal Program Booklet | "12-week hypertrophy program" | Full mesocycle with weekly progression |
| Nutrition + Training Combined | "Complete program with diet" | Exercise + meal plan integrated |

## Booklet Structure Template

Every booklet follows this standard structure:

### 1. Cover Page
- User's name
- Program title (e.g., "Ali's 8-Week Lower Body Power Program")
- Goal statement
- Start date (Jalali/Gregorian/Swedish format per language)
- FitMind AI branding
- "Week X of Y" indicator

### 2. About This Program (1 page)
- Your goal summary
- How this program was designed for you
- Key principles used (e.g., progressive overload, periodization type)
- What to expect each week
- When to contact your coach (FitMind AI)

### 3. Weekly Schedule Overview (1 page)
- Calendar view of the full program
- Color-coded: Training / Rest / Active Recovery / Deload
- Daily focus labels
- Estimated session durations

### 4. Exercise Pages (1 page per exercise, or 2-per-page compact)
For each exercise:
- **AI-Generated Image**: 2-4 frame sequence (start → mid → end)
  - Active muscles highlighted in red/coral
  - Secondary muscles in amber
  - Injury modification shown if applicable
- **Muscles targeted**: Primary and secondary with anatomical diagram
- **Equipment needed**
- **Sets × Reps × Rest × Tempo**
- **Step-by-step instructions** (numbered, max 6 steps)
- **Coaching cues** (3 key points)
- **Common mistakes** to avoid
- **Modification options**: Easier / Harder / Injured version
- **Log section**: Date | Weight | Reps | RPE | Notes (4 rows)

### 5. Nutrition Guidelines (1-2 pages)
- Daily caloric and macro targets
- Pre/post workout meal recommendations
- Sample day of eating (culturally adapted: Iranian / Swedish / International)
- Hydration targets
- Supplement schedule (if applicable)

### 6. Weekly Progress Tracking Sheets
One sheet per week:
- Body weight (daily log, 7 boxes)
- Weekly measurements (waist, hip, chest, arms, legs)
- Energy level (1-10)
- Sleep quality (1-10)
- Adherence checkboxes per session
- Notes section

### 7. Wearable Goals Page
- Target metrics for the program period
- Weekly milestones for: HRV baseline, resting HR, VO2max, steps
- How to interpret wearable data in context of this program
- When to modify the program based on wearable signals

### 8. Exercise Index & Quick Reference
- Alphabetical index of all exercises
- Muscle group cross-reference
- Equipment needed summary
- Video QR codes (links to demonstration videos)

## Image Generation Specification

For each exercise image, pass to fitmind-image-generator:

```json
{
  "exercise": "Bulgarian Split Squat",
  "user_profile": {
    "body_type": "athletic_male",
    "injury": "left_knee_pain"
  },
  "view": "lateral_45_degree",
  "frames": ["start", "bottom_position"],
  "muscle_highlighting": {
    "primary": ["quadriceps", "gluteus_maximus"],
    "secondary": ["hamstrings", "core"],
    "color_primary": "#D85A30",
    "color_secondary": "#EF9F27"
  },
  "annotations": [
    {"point": "knee_tracking", "text": "Knee over second toe"},
    {"point": "torso", "text": "Slight forward lean"},
    {"point": "rear_foot", "text": "Laces down on bench"}
  ],
  "injury_modification": "reduce_ROM_front_foot_elevated",
  "style": "clean_anatomical_illustration",
  "background": "#F8F8F8",
  "brand_palette": "fitmind_standard"
}
```

## Multilingual Booklet Notes

| Language | Specific Requirements |
|----------|-----------------------|
| English | Standard LTR; metric or imperial per user preference |
| فارسی | Full RTL layout; Vazirmatn font; Jalali dates; Persian exercise names with Latin in parentheses; section titles in bold Persian |
| Svenska | LTR; metric; Swedish exercise terminology; Gregorian dates |

## Generation Output

Booklet is generated as:
1. **DOCX**: Editable Word format (user can customize)
2. **PDF**: Print-ready, locked format
3. **Mobile-optimized PDF**: Portrait, large text, tap-to-expand

Generation time estimate: 60-90 seconds for standard booklet (20-30 exercises)

## Subscription Check

Before generating:
- Free tier: Cannot generate; show upgrade prompt
- Pro tier: Full generation; standard template
- Elite tier: Full generation; premium custom design; branding customization

## Sample Booklet Programs by Focus

### Neck & Cervical Program (6 weeks)
Phase 1 (wk 1-2): Isometric neck exercises, postural correction
Phase 2 (wk 3-4): Dynamic cervical stabilization, scapular retraction
Phase 3 (wk 5-6): Progressive resistance, functional integration

### Leg Hypertrophy Program (8 weeks)
Weeks 1-2: High volume, moderate intensity (accumulation)
Weeks 3-4: Higher intensity, lower volume (intensification)
Week 5: Deload
Weeks 6-8: Peak intensity + volume supramaximal

### Lower Back Rehabilitation (12 weeks)
Phase 1 (wk 1-3): Pain management, gentle mobility, McGill protocol
Phase 2 (wk 4-6): Core stability, hip hinge relearning
Phase 3 (wk 7-9): Progressive loading, compound pattern reintroduction
Phase 4 (wk 10-12): Return to full training, sports-specific loading
