# Veo 3 / Google Flow prompts

Veo 3 could not be run from this build environment, so the homepage currently shows a still poster
(`src/img/hero-wide.webp`, `hero-tall.webp`) with the animated SVG street underneath. The video
wiring is already in place: drop the finished files in `src/video/`, run `python3 build.py`, and the
hero loads them automatically.

| File to create | Used for |
|---|---|
| `src/video/main-street-16x9.mp4` | Homepage hero, desktop and tablet |
| `src/video/main-street-9x16.mp4` | Homepage hero, phones (width under 700px) |
| `src/video/phone-call-16x9.mp4` / `-9x16.mp4` | Not wired yet. Intended for the AI receptionist page hero |
| `src/video/constituency-office-16x9.mp4` / `-9x16.mp4` | Not wired yet. Intended for the TDs and councillors page hero |

Rules for all three: 6 to 8 seconds, no on-screen text, no logos, no brand names, no people's faces in close-up
(hands, backs and silhouettes only), muted, no dialogue. Palette: deep navy shadows with warm gold lamp light.

**Seamless loop:** in Flow, generate with the first frame as the "Frames to video" start image, then reuse
the same image as the end frame so the last frame returns to the first. Add to every prompt: "The final frame matches the
first frame exactly, so the clip loops seamlessly."

## 1. Main street at dusk (homepage hero)

**16:9**
> Cinematic wide shot of a small Irish town main street at dusk, gentle steady rain, wet tarmac reflecting light.
> Painted traditional shopfronts in muted blue, oxblood, green and ochre, with hand-lettered fascia boards (no readable text).
> One by one, the shop windows glow warm gold, left to right, over seven seconds. Old street lamps already lit.
> A church spire silhouetted against a deep navy sky. Locked-off camera with an extremely slow push-in. No people.
> Shallow depth of field, soft film grain, warm gold against deep navy. No text, no logos, no signage lettering.
> The final frame matches the first frame exactly, so the clip loops seamlessly.

**9:16**
> Same scene, vertical framing: a low-angle view along the wet pavement toward two traditional Irish shopfronts, gentle rain,
> sky and church spire filling the top 55% of the frame (leave this area calm and empty for a headline).
> The shop windows glow warm gold one after the other. Locked-off camera, very slow push-in. No people, no text, no logos.
> The final frame matches the first frame exactly, so the clip loops seamlessly.

## 2. Phone on a shop counter (AI receptionist)

**16:9**
> Close-up of a smartphone lying on a wooden shop counter in warm lamp light. The screen lights up with an incoming call
> (abstract call screen, no readable text or names), then a thumb-less, hand-free "answered" state: the screen calms and a
> soft gold waveform pulses as if the call is being handled. Blurred shelves and a brass till in the background. Shallow depth
> of field, slow drift, warm gold and navy. No faces, no text, no logos.
> The final frame matches the first frame exactly, so the clip loops seamlessly.

**9:16**
> Same scene, vertical: top-down three-quarter view of the phone on the counter, the lit screen centred in the lower half,
> blurred warm shop interior above. Incoming call, then calm. No faces, no text, no logos.
> The final frame matches the first frame exactly, so the clip loops seamlessly.

## 3. Constituency office reception (TDs and councillors)

**16:9**
> A quiet constituency office reception desk in soft daylight from a tall window. A desk phone rings, its light blinking;
> the light then settles to steady and calm. Notepad, pen, a small plant and a closed laptop on the desk. A framed map on the wall
> (no readable text). Navy wall, wooden desk. Slow lateral camera drift. No people, no faces, no text, no logos, no party symbols.
> The final frame matches the first frame exactly, so the clip loops seamlessly.

**9:16**
> Same scene, vertical: the desk phone in the lower third, window light falling from the upper left, calm navy wall above.
> The phone light blinks, then settles. No people, no text, no logos, no party symbols.
> The final frame matches the first frame exactly, so the clip loops seamlessly.

## Compress to under 3 MB each

```bash
# 16:9 (about 1280 wide), no audio, web-optimised
ffmpeg -i in-16x9.mp4 -an -vf "scale=1280:-2" -c:v libx264 -crf 31 -preset slow -pix_fmt yuv420p -movflags +faststart src/video/main-street-16x9.mp4
# 9:16 (720 wide)
ffmpeg -i in-9x16.mp4 -an -vf "scale=720:-2" -c:v libx264 -crf 31 -preset slow -pix_fmt yuv420p -movflags +faststart src/video/main-street-9x16.mp4
# check size (must be under 3,000,000 bytes); raise -crf by 2 if over
ls -l src/video/*.mp4
# poster from the first frame, if you want to replace the SVG poster
ffmpeg -i in-16x9.mp4 -frames:v 1 -vf scale=1600:-2 poster.png
```

Do not use political party colours, symbols or real shopfronts. Check what Veo/Flow's licence says about commercial use before launch.
