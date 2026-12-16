---
name: jones-ad-package
description: "Generate full Jones Contracting ad packages: concept fields, timing table with visual directions, style rules, and AI prompts. Use when rewriting or building 45-second ad scripts for Jones. Always ask for supporting clips first if not provided. Incorporates brand research outputs."
type: workflow
lifecycle: active
---

# Jones Ad Package — Full Script + Editor Guideline

When the user asks to rewrite a script or build an ad for Jones Contracting, deliver the full package below. Before generating, ask where the supporting clips or stills are if the user has not already linked them.

## Output Format

Always produce this exact structure:

### Concept Fields
Ad Concept (Test Type):  
Desire (LF8):  
Avatar:  
Angle:  
Mechanism:  
Awareness Level:  
Why we testing it?  

### Timing Table
| Time | Script Line | What You Should See On Screen | Preferred Assets | Notes |
|------|-------------|-------------------------------|------------------|-------|

### Style Rules
- Slower pacing. Hold each B-roll or still long enough to read the line.
- Cover every talking-head cut with B-roll. No flash of face or clip tails.
- One idea fully covered, then back to talking head.
- Stable shots only. No shaky or in-between clips.
- Zoom only on a cut back to face for emphasis.
- No random SFX or risers.
- S-Log3: convert once, no double grading.
- Captions on, no typos, never covering the face, kept above the bottom Meta UI area.
- Clean any bad audio.

### AI Prompts
Only for sections where real footage may not clearly show the idea. Photoreal, Northeast Georgia job-site style, natural light.

## Rules
- Spoken words only in the script lines. No section labels, no overlay lines, no em dashes.
- ~100–115 words total for 45 seconds.
- Only claims the client can stand behind. Free quote CTA.
- Local signals (Comer, Northeast Georgia).
- Hook-first. Two hooks + same body when requested.
- Before writing claims, flag Meta Housing special ad category uncertainty if relevant. Not legal advice.

## Research Integration
If research is needed first, run the brand research skills in /workspace/artifacts/skills/ (usp, brand-research, evolve-research, market-sophistication, differentiator, objections, ad-roadmap). Use the outputs to fill Desire, Avatar, Angle, and Mechanism.

## Workflow
1. Confirm supporting clips or stills location. Ask if missing.
2. Pull or confirm research angles if needed.
3. Write two hooks (or the requested number) that splice cleanly into one body.
4. Build the timing table with visual directions and preferred assets.
5. Output the full package in the format above.
