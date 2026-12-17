---
name: windhamlaw
description: "Build Windham Law (Ben F. Windham, P.C.) ad scripts from video or audio the client sent us. Transcribes each clip, treats each clip (or each Hold) as one video idea, and writes the script from the words actually spoken, with best-take timestamps for the editor. Uses the client's research pack (clients/<client>.md) to fill the concept fields. Use when the user sends client footage or audio and wants scripts, e.g. 'build scripts from Ben's clips', 'what did he film', 'script these holds'. For Jones Contracting full packages, use /jones."
---

# Windham Law: Clip to Script

Client footage in, one script per clip out. The script is what the person actually said on camera. We never write lines that weren't filmed unless the user asks.

## Inputs
- Clip links: a Drive file, a Drive folder, or local files. Video or audio (mp4, mov, mp3, m4a, wav).
- Client name. Load `clients/<client>.md` if it exists (e.g. `clients/windham-law.md`). If there's no research file, ask whether to run the research skills first (usp, brand-research, evolve-research, market-sophistication, differentiator, objections, ad-roadmap) or go transcript-only.

Ask only for what's missing. If clips are linked, don't ask about clips.

## Step 1. List the clips
- Drive folder: list the files with the Google Drive search tool (`parentId = '<folder id>'`), keep video and audio files, sort by name.
- Note each clip's name. "Hold" in a file or folder name = one filmed idea. Each clip or Hold is one video idea.

## Step 2. Transcribe every clip
Run the bundled helper per clip (files must be shared "anyone with the link"; it streams audio only, so multi-GB files are fine):

```
pip install -q faster-whisper   # once per session
python3 -I .claude/skills/windhamlaw/scripts/transcribe.py "<drive link or file id or local path>" <out.txt>
```

Save each transcript next to the package as `<client>/<clip-name>-transcript.txt`.

## Step 3. Pull the clean takes
For each clip:
- Ignore direction, off-camera talk, restarts, and lines read out to the talent ("the line will be...").
- Group repeated reads of the same line. Pick the best take: complete, no stumble, usually the last clean read.
- If a line was never finished cleanly in any take, flag it. Don't patch it with new words.

## Step 4. Build one script per clip
- Script lines are the spoken words of the best takes, in the order that makes the ad flow (hook first, CTA last).
- Allowed: trim, shorten, or reorder spoken words. Not allowed: new wording, unless the user asks to refine.
- If the clip has extra lines that could serve as alternate hooks, list them as hook options with timestamps.
- Word count and runtime: estimate from the takes (~2.5 words per second).

## Step 5. Fill the concept fields from the research
Match each clip to the closest avatar, angle and mechanism in the client research file. Quote the research, don't invent. If a clip doesn't match any research angle, say so and describe what the clip is actually pitching.

## Output (one block per clip)

### Clip: <file name> | Idea <n>: <short name>
**Concept Fields**
Ad Concept (Test Type):
Desire (LF8):
Avatar:
Angle:
Mechanism:
Awareness Level:
Why we testing it?

**Script** (spoken words only, no labels, no em dashes)

**Editor Table**
| Time | Script Line | Best Take (source timecode) | What You Should See On Screen | Notes |
|------|-------------|-----------------------------|-------------------------------|-------|

**Alternate hooks** (from this clip only, with timecodes)

**Flags** (unfinished lines, claims to confirm, compliance)

End with a one-line summary table: Clip | Idea | Avatar | Runtime | Ready or Needs pickup.

## Rules
- Never invent lines. The footage is the script.
- Keep the speaker's words as said, including small wording changes from any planned script. Captions must match the audio.
- Give the source timestamp for every line so the editor doesn't scrub.
- Paste-ready output: rendered markdown tables, no code blocks.
- Compliance: flag claims the client must stand behind. Law firms: results lines need the firm's "past results don't guarantee future outcomes" disclaimer; check bar rules (see the client research file's Gaps sections). Home services: flag the Meta Housing special ad category. Not legal advice.
- No em dashes anywhere.

## Adding a new client
Save the client's research pack as `clients/<client-slug>.md`. Same format as `clients/windham-law.md` (USP to Ad Roadmap).
