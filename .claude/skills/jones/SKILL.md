---
name: jones
description: "Generate full Jones Contracting ad packages: concept fields, timing table with visual directions, style rules, and AI prompts. Use when rewriting or building 45-second ad scripts for Jones. Always ask for supporting clips first if not provided. Can transcribe the talking-head video to extract spoken lines. Incorporates brand research outputs."
type: workflow
lifecycle: active
---

# Jones Ad Package — Full Script + Editor Guideline

When the user asks to rewrite a script or build an ad for Jones Contracting, deliver the full package below. Before generating, ask where the supporting clips or stills are if the user has not already linked them. If a talking-head video link is provided, transcribe it first and use the successful takes as the source for the script lines.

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
- No new hooks. Hooks are already filmed on the talking-head video. Never write fresh hook wording. To rework a hook, only trim, shorten or reorder words actually spoken in the video transcript, so the editor can cut it from real takes. Fix flow problems (like a hook repeating the body opener) in the edit.
- Before writing claims, flag Meta Housing special ad category uncertainty if relevant. Not legal advice.

## Transcription Step
If the user provides a talking-head video link (Google Drive or similar):
1. Open the link and attempt to access the video.
2. Transcribe the spoken lines, focusing on the clean takes (ignore direction, restarts, and off-camera talk).
3. Extract the usable hook and body lines from the successful takes.
4. Use those transcribed lines as the base for the script in the package. Do not invent new wording unless the user asks to refine.
5. Give the editor the source timestamp of the best take for each line.

How to get the audio from a large Drive video (works on multi-GB files shared "anyone with the link"):
- Stream the audio only, no full download: `ffmpeg -nostdin -y -i "https://drive.usercontent.google.com/download?id=<FILE_ID>&export=download&confirm=t" -vn -ac 1 -ar 16000 audio.wav`
- Transcribe with faster-whisper (`pip install faster-whisper`, model `small.en`, timestamps on). Load the wav with Python's wave module and pass the samples as a numpy array.
- Off-camera director lines and "the line will be" read-outs are not takes. Use the talent's clean reads.

## Static / Collage Requests
When the deliverable is a static or collage, write the editor brief only. Do not design or render the collage.
Brief contents: Links, Concept Fields, Specs (size, export, file names), Layout System (logo tile, headline, subline, grid, CTA, safe area), Iterations table (Version | Headline | Grid | Photos in order | Notes), Photo Prep, Style Rules, Flags.
Open the stills to pick photos by what they actually show, and name each by file name with a short description.
Headlines reuse the video script wording so the static and video say the same thing.

## Research Integration
If research is needed first, run the brand research skills in /workspace/artifacts/skills/ (usp, brand-research, evolve-research, market-sophistication, differentiator, objections, ad-roadmap). Use the outputs to fill Desire, Avatar, Angle, and Mechanism.

## Workflow
1. Confirm supporting clips or stills location. Ask if missing.
2. If a talking-head video is linked, transcribe it and extract the clean spoken lines.
3. Pull or confirm research angles if needed.
4. Pull the hooks from the transcript (or as given). Any hook variations must be trims or reorders of spoken words only, and must splice cleanly into one body.
5. Build the timing table with visual directions and preferred assets.
6. Output the full package in the format above.
