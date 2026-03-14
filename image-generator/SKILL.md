---
name: fitmind-image-generator
description: "AI exercise image generation skill for FitMind AI. Use whenever an exercise illustration, muscle anatomy diagram, movement sequence, or training image needs to be generated. Produces consistent, brand-compliant anatomical exercise illustrations with muscle highlighting, coaching annotations, and injury modifications. Triggered by booklet-generator, workout-agent (when showing specific exercises), or when user asks 'show me how to do [exercise]'."
---

# FitMind Image Generator

## Visual Identity Standard (Non-negotiable)

All generated images MUST conform to:

### Style
- Clean anatomical illustration — NOT photorealistic photography
- Consistent line weight: 2px primary outlines, 1px internal detail lines
- Flat shading with subtle depth cues (no gradients except muscle highlighting)
- Medical-grade clarity: every joint angle and body position must be anatomically accurate

### Color System
```
Background:         #F8F8F8 (light warm gray)
Figure outline:     #2C2C2A (near-black)
Figure fill:        #E8E0D4 (warm neutral skin-tone neutral)
Active muscle:      #D85A30 (coral/red) — primary muscles
Secondary muscle:   #EF9F27 (amber) — secondary/synergist muscles
Stabilizer muscle:  #85B7EB (light blue) — stabilizers
Equipment:          #444441 (dark gray)
Annotation lines:   #1D9E75 (FitMind teal)
Annotation text:    #085041 (dark teal)
Warning/caution:    #E24B4A (red) for danger zones
```

### Frame Structure
Every exercise image contains 2-4 frames:
1. **Start position** — setup, grip, stance
2. **Mid-point** (for multi-joint movements)
3. **End/Peak position** — full contraction or stretch
4. **Common mistake** (optional frame in red outline = incorrect form)

### Annotation System
- Numbered callout circles (teal, filled): Key technique points
- Dashed lines: Range of motion indicator
- Angle arc: Joint angle reference (e.g., 90° knee flex)
- Arrow indicators: Direction of movement, force vectors
- Warning triangle: Injury risk zones (only when relevant)

### Equipment Rendering Standards
```
Barbell:       Dark gray cylinder, knurling marks, weight plates shown
Dumbbell:      Consistent handle length, hex plates preferred
Cable machine: Visible cable path, pulley shown, attachment highlighted
Bench:         Consistent bench proportions, pad texture indicated
Resistance band: Consistent tension visualization
Bodyweight:    No equipment; cleaner background
```

## Body Type Representations

Always have available:
- Athletic male (mesomorph baseline)
- Athletic female (mesomorph baseline)
- Larger male body type (for inclusivity)
- Larger female body type (for inclusivity)
- Older adult variant (for senior programming)
- Pregnancy modification (for prenatal clients)

Default: Match user's stated sex; use athletic baseline unless user profile specifies

## Injury Modification Overlays

When injury flag is present, add:
- Semi-transparent red zone over contraindicated joint/area
- Green checkmark overlay on safe position modification
- Reduced ROM indicator (dotted arc showing modified range)
- Brace/support equipment rendered if applicable

## Muscle Anatomy Overlay

For booklet pages, include a second image panel:
- Full body muscle diagram (anterior + posterior)
- Highlight the specific muscles targeted in the exercise
- Use the same color system (coral/amber/blue)
- Label muscle names in user's language (EN/FA/SV)

## Prompt Template for Generation Model

When calling the image generation API, construct prompt as:

```
System: You are generating a professional anatomical exercise illustration 
for FitMind AI fitness platform. Maintain strict visual consistency.
Style: Clean flat anatomical illustration, medical quality, white/light 
gray background. No photorealism.

Exercise: [Exercise Name]
Frame: [Start/Mid/End/Mistake]
View angle: [Front/Side/Rear/45-degree]
Figure: [Male/Female], [Athletic/Larger] build
Equipment: [list equipment]
Primary muscles highlighted in coral (#D85A30): [muscle list]
Secondary muscles in amber (#EF9F27): [muscle list]
Annotations: [list coaching cues with positions]
Injury modification: [description if applicable]
Brand palette: FitMind standard
Background: #F8F8F8
```

## Quality Validation Checklist

Before accepting generated image:
- [ ] Anatomy is correct (no extra limbs, correct joint positions)
- [ ] Brand colors match specification
- [ ] Text annotations are legible
- [ ] Equipment is correctly depicted
- [ ] Muscle highlighting is anatomically accurate to the exercise
- [ ] Background is consistent with standard
- [ ] Frame sequence makes logical sense

## Caching & Storage

- Cache key: `{exercise_name}_{body_type}_{injury_flags}_{language}_{frame}`
- Store at CDN: `cdn.fitmind.ai/exercises/{exercise_id}/{frame}.webp`
- Format: WebP primary (web), PNG fallback, SVG for scalable booklets
- Resolution: 1024×1024 standard; 512×512 mobile; 2048×2048 print

## Fallback

If image generation fails or is unavailable:
- Use text description with ASCII/Unicode movement indicators
- Reference video link to exercise demonstration
- Provide stick-figure placeholder with correct position labels
