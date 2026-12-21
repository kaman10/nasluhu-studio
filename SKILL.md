---
name: nasluhu-studio
description: Prepare short-form video, propose silence cuts, transcribe Russian speech locally and animate word captions in Remotion. Use for Reels, interviews and motion graphics.
---
# NASLUHU Studio
Confirm the intended deliverable from the brief. Inspect source frame rate, color, rotation and sound. Keep originals untouched. Run commands in README.md relative to this folder, using absolute media paths and a private cache outside the repository.
1. Use scripts/studio.py to generate preview, audio and suggested intervals. Only enable speech for spoken material. Inspect names and figures against the brief.
2. Copy timeline.json outside the cache. Review each silence, preserve breaths, meaning and music. For a single recording with sound, use scripts/draft.py with the original and revised plan. Review transitions before finalizing.
3. Retimestamp captions after editing. Subtract each retained interval's start and add the total preceding retained duration. Drop removed words and check boundary words manually. Pass ordered Caption objects in milliseconds to assets/Words.tsx. Check readability on a phone and respect each project's palette.
4. Render the master from originals. Inspect sync, loudness, color, first and last frames and all cuts. Report untested stages. Never publish footage or cache data without explicit permission.
