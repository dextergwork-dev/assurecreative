# Changelog
## 2026-12-17
- Initial skill creation for Jones Contracting ad package format (concept fields + timing table + style rules + AI prompts).
- Added transcription step for talking-head video assets. When a video link is provided, extract clean spoken lines from successful takes and use them as the script source.
- Added "no new hooks" rule. Hook variations come only from trimming or reordering words spoken in the video transcript.
- Transcription method: stream audio from Drive with ffmpeg, transcribe with faster-whisper, list best-take timestamps.
- Added static/collage rule: editor brief only, no designs.
- Static/collage section rewritten as HiFi collage rules: layout system, HiFi devices, photo prep, style rules.
