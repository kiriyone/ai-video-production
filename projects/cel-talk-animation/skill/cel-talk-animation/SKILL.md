---
name: cel-talk-animation
description: Re-render a bundled talking anime portrait offline, or adapt layered character art, six mouth cels, blink plates and a timed viseme track into a narrated video without video-generation AI. Use for セル式口パク, 一枚絵をしゃべらせる, or reproducing the Cel Talk demo.
---

# Cel Talk animation

This self-contained skill includes the tested v2 renderer and its 28.48-second demonstration assets. Resolve paths relative to this SKILL.md, not a previous user's workspace.

## Replay the supplied demo

Use Python 3.11+, Pillow 13.0.0, numpy 2.3.5, FFmpeg and ffprobe on PATH, and a Japanese-capable system font. No API keys or generation requests are needed.

```sh
python <skill>/scripts/render.py --check
python <skill>/scripts/render.py --output <new-output-folder>
```

If font discovery fails, pass `--font /path/to/font.ttf`. Fonts are not bundled. Windows was tested; other platforms and fonts can produce different typography and encoding bytes. Choose a new output folder rather than overwriting an existing result.

The replay writes an MP4, preview, transparent mouth layers, eyelid plates, 18 composed poses, subtitles and validation.json. `assets/demo/manifest.json` verifies the input hashes. Inspect mouth registration, blink transitions and subtitle frames, and decode the final MP4 to check errors.

## Adapt to a new project

Copy `assets/demo/` to the requested project folder. Remove the copied integrity manifest before intentionally changing inputs. Keep the bundled original intact. Use `--project <new-project> --output <new-output>`.

Read `assets/demo/rig.json` for the tested schema. Image and audio paths are project-relative. Mouth and eye coordinates are normalized; mouth crop boxes and target widths are asset-specific. The renderer's explanatory layout is 1280×720; adapt code for other compositions rather than stretching it.

Use the image-generation/editing tool when new raster art is needed. Prepare a consistent neutral front-facing character, a transparent six-mouth atlas (closed/A/I/U/E/O), and registered half-closed/closed eye plates. Preserve source likeness when requested. Copy only the eye regions of edited plates so unrelated regenerated pixels cannot drift the face.

Use real narration first. For new audio, prepare `visemes.json` events with start/end seconds and state 0–5, plus matching subtitles, blink_times and nod_times. The bundled demo events were prepared using Scribe character-sized timings and reviewed Japanese readings; within-character phoneme times were estimated. Do not call them precise phoneme alignment. There is no universal Japanese phonemizer or photo-rigging service in this package. Do not reuse the demo's timings with new speech.

Keep silence-gated closed mouths, short transitions, half-closed blink frames and restrained speech-beat nods. Transform face overlays with the character. Inspect all mouth/eye states, not only a poster. User-requested refinements can replace these prototype choices.

## Provenance and boundaries

The bundled character is fictional. This is an independent trial inspired by 中崎工房's original post, not the original author's implementation or assets. Source: https://x.com/nakazakifam/status/2128453715245817859 . Public result: https://x.com/VelichanApp/status/2128528340613054635 . Voice credit: ElevenLabs Otani (V4 narration). Original prompts and narration are included under assets/demo.

Do not claim 43 expression plates, automatic photo conversion, exact phoneme sync, verified cost savings, or reproduction of the historical person's voice. No video-generation model was used; AI generated imagery and speech were used. Publishing new content requires the user's applicable authorization. Existing Mochi/Goma project instructions remain separate.
