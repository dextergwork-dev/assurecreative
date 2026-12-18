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

## Static / Collage Requests (HiFi)
When the deliverable is a static or collage, write the editor brief only. Do not design or render the collage. Every collage is HiFi: polished and branded, never lo-fi.

Brief order: title, Concept Fields table (Field | Value, Angle as a "You'll..." line), Links, Specs, Layout System, Iterations, Photo Prep, Style Rules, Flags. State only what the new design should be. No notes about earlier drafts.

**Specs:** 4:5 portrait, 1080 x 1350 (plus a 2160 x 2700 master). JPG or PNG, sRGB. File names Jones_<Ad>_HiFi_A / _B / _C.

**Layout System (match the Jones bathroom collages):**
| Zone | Size (of 1080 x 1350) | Content |
|---|---|---|
| Top-left sage block | ~63% wide x ~40% tall | White horizontal JONES CONTRACTING logo at top. Headline bold black all caps, 2 to 3 lines. "Serving Northeast Georgia" regular weight. "GET YOUR FREE QUOTE TODAY" bold black caps at the bottom of the block. |
| Top-right photo | ~37% wide x ~40% tall | Tall supporting photo |
| Bottom-left column | ~33% wide x ~60% tall | Two stacked photos |
| Bottom-right hero | ~67% wide x ~60% tall | Hero photo that tells the story |
| Gutters | 10 to 12 px white | Same width everywhere. No borders, shadows or rounded corners. |
Type: one geometric sans (Montserrat or similar), Bold/ExtraBold for headline and CTA, Regular for subline. Text on the sage block only, except the one HiFi device.

**Iterations table:** Version | Headline (from the video script) | Hero | Top-right | Bottom-left (top / bottom) | HiFi Device. Usually 3 versions.
- Headlines: trims of lines actually spoken in that ad's video, with the source timecode. No new wording.
- One HiFi proof device per version, in brand sage and sans. Pick from:
  - Stage chips: small sage chips with white caps on 2 to 3 photos ("OPENING IT UP", "NEW FRAMING"). Use "BEFORE / NOW" only if a real before photo exists.
  - Callout: one thin white line plus label on the hero pointing at the change ("WALL CAME OUT HERE").
  - Plan tile: "OLD LAYOUT / NEW LAYOUT" line drawing, removed wall as a sage dashed line. Needs a sketch from the crew; give a photo fallback.
- Open the stills first and pick photos by what they actually show. Name each by file name with a short description.

**Photo Prep (HiFi finish):** convert RAW with camera white balance, one shared grade across all photos (bright, clean whites, natural wood), crop black edge strips, straighten verticals, lift shadows on framing shots to match finished rooms, clean small distractions without changing the work shown. Real job photos only, no stock, no AI rooms.

**Style Rules:** polished and branded like the references; one device per version; no clip-art badges, arrows, stars or emojis; headline max 3 lines, no orphans; all text 60 px inside every edge; spell-check headline, subline and CTA.

**Flags:** Meta Housing special ad category check (not legal advice); confirm any "since 2005" or other claim with Jones.

## Research Integration
If research is needed first, run the brand research skills in /workspace/artifacts/skills/ (usp, brand-research, evolve-research, market-sophistication, differentiator, objections, ad-roadmap). Use the outputs to fill Desire, Avatar, Angle, and Mechanism.

## Workflow
1. Confirm supporting clips or stills location. Ask if missing.
2. If a talking-head video is linked, transcribe it and extract the clean spoken lines.
3. Pull or confirm research angles if needed.
4. Pull the hooks from the transcript (or as given). Any hook variations must be trims or reorders of spoken words only, and must splice cleanly into one body.
5. Build the timing table with visual directions and preferred assets.
6. Output the full package in the format above.
