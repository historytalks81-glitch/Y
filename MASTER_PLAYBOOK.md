# MASTER PLAYBOOK – Map-Animation Explainer Shorts

> Load this file + `map-short-template.zip` in a NEW chat, then type **`start`**.
> This file is the whole system: visual style, workflow commands, render method, rules.
> It contains **no topic, script or content** from any previous video.

---

## 0. HOW A NEW CHAT MUST USE THIS

1. Read this whole file before answering anything.
2. Unzip the template (once per chat) and prepare the engine:
   ```bash
   mkdir -p /home/claude/template && cd /home/claude/template
   unzip -o /mnt/user-data/uploads/map-short-template.zip
   pip install -r requirements.txt --break-system-packages
   python prep_texture.py            # ~10 s, builds tex/
   ```
3. For every new video copy the template to a fresh folder (`cp -r /home/claude/template /home/claude/video_N`) and only edit `story.py` + `assets/voiceover.mp3` in the copy. **Never edit or reuse a previous video's `story.py`.**
4. Work **one stage at a time** and wait for the user's confirmation between stages (see §5).
5. Deliverables go to `/mnt/user-data/outputs/` and are shown with `present_files`.

**Niche:** vertical (9:16) true-story / geography / history explainers told on a satellite-style animated map: one continuous camera flight, a route line, icons and labels popping on the exact words of a narrator. ~90–115 s.
**User preferences learned:** hook = fast camera move in the first 2 s · the map must fill the screen (no blue canvas / grid sheet around it) · no real photos, use the cartoon avatar · the user usually renders the final MP4 **themselves on GitHub Actions**, so the default deliverable is a ZIP project · the voiceover is made by the user in ElevenLabs (they used the voice "Todd – Clear, Engaging and Educational", model eleven_v4) · be concise, show test frames, do not over-explain.

---

## 1. ALWAYS ASK FOR THE TRANSCRIPT AND THE VO FILE FIRST

Before building any visual, ask for **both**:

1. **The voiceover audio file** (mp3/wav) – the only source of timing.
2. **The exact transcript of what is spoken** (paste as text), including numbers as spoken.

Then:
- Confirm audio length (ffprobe) and that the transcript matches the audio (word count vs duration ≈ 2.5–3.5 words/s).
- If transcript and audio differ, **the audio wins**; ask the user to fix the text or re-record.
- Ask which spelling to show for names (TTS spells names phonetically; captions must show the **correct real spelling** – verify by web search).
- Flag, before building, any sentence that is factually doubtful, outdated, or inconsistent with another sentence (e.g. two different numbers for the same thing). Ask the user to decide; never silently change their script, but captions may carry corrected spellings if the user agrees.
- Save the audio as `assets/voiceover.mp3` in the new project copy.

If either file is missing, stop and ask. Do not guess timings.

---

## 2. VISUAL STYLE (exact values to reproduce)

### 2.1 Format
- **720 × 1280 px (9:16), 30 fps**, ~90–115 s. One continuous shot – **no hard cuts**; the camera always moves.
- Encode: `libx264 -preset veryfast -crf 19 -pix_fmt yuv420p`, audio AAC 192 k. Frames are rendered one by one in Python (numpy / OpenCV / Pillow) and piped to ffmpeg.

### 2.2 Map ("background")
- **Satellite look**: NASA Blue Marble (5400×2700) up-sampled ×2 and sharpened with the shaded-relief image (high-pass relief modulation 0.035, clip ±0.45; unsharp 0.6; gamma 0.93 ×1.04) → 10 800×5400 texture + 6 mip levels (blended by zoom). Source: free pip package `basemap-data` (no downloads needed).
- **Mercator projection** drawn as a tilted, rotating plane with perspective (focal = distance = 1400 px).
- Distance **haze** toward (70,110,140), max 30 %. **Poles fade to dark navy** (7,20,38) beyond lat 82°→88° so there is never an empty void.
- **Rule: the map always fills the screen. Never show a blue canvas, grid sheet, or the map as a floating card.** Keep zoom ≥ ~4 px/deg and tilt ≤ 58° so edges never appear.
- Longitude "unroll": for journeys crossing the date line set `UNROLL_CUT=-30` (Americas east of Asia) so the route is one continuous strip.

### 2.3 Camera (the signature of the style)
Keys are `(time, lon, lat, zoom, rotation°, tilt°)`; position/rotation/tilt use smoothstep, zoom is interpolated in log space.
| zoom (px per degree of lon) | what you see |
|---|---|
| 72 | extreme close-up (hook start) |
| 90–110 | small area / one place (danger zone, border, house) |
| 40–60 | city / strait / region |
| 14–25 | country |
| 5–9 | continent |
| 3.8–4.5 | very wide (never lower; below ~3 the edge of the map risks showing) |

- **Tilt 34–58°** (never > 62°, horizon appears). **Rotation −30…+30°**, alternate the sign between beats (e.g. +14° → −10° → −22°). Tilt and rotation drift continuously, never freeze.
- **HOOK (first ≤ 2 s) – mandatory:** start at zoom 72, tilt 58°, rotation −38°, ease-OUT (cubic, fast start) to zoom ≈ 14, tilt 36°, rotation 0 at t ≈ 1.9 s, with strong motion blur (5 samples, ±0.0167 s). A hexagon avatar badge pops at 0.12 s (overshoot +14 %), spins from −34° to 0 over 1.4 s and **scales with the zoom** (r = 52·(zoom/14)^1.15, max 270 px) so it shrinks as the camera pulls out. The first key claim lands as a red tag right when the camera settles.
- **Whips:** crossing a long distance between beats = fast sweep (0.8–2 s) with motion blur; then settle.
- **Follow the route tip** while the line draws; **zoom in hard (70–110)** on the dramatic event of a sentence, then pull back for the next.
- **Motion blur** is automatic from camera speed (> 55 px/frame → 5 samples, > 22 → 3 samples, ±0.012–0.016 s).
- Camera key times = sentence starts; never rest longer than ~3–4 s without a move.

### 2.4 Route line
- Bright yellow `(255,232,20)`, gold edge `(196,150,0)`, 2 px dark drop shadow, width = clip(zoom·0.7+3, 5, 16) px, anti-aliased, **drawn progressively in sync with the narration** (tip position scheduled per time).
- Alternate leg styles: `s` cyan `(150,235,255)` with blue edge `(40,150,220)` (water crossings), `f` white (flights).
- Optional start pin (red dot, white rim, pulsing ring) and end pin.

### 2.5 Character / avatar (no photos, no 3D)
- Minimal cartoon head: skin `(238,196,156)`, **red cap `(170,40,40)`**, black dot eye, small smile, inside a **white-rimmed navy circle `(26,38,70)`** (or hexagon for the hook). Radius = clip(40·(zoom/14)^0.5, 26, 58) px, sits above the line tip, soft ground shadow.
- Companions: same head, different cap colour (e.g. blue `(40,90,170)`).
- Avatars are the only "characters". Everything else is icons and text.

### 2.6 Icons ("hexagon badges")
- Flat hexagon (rotated 30°), **white 5-px border**, soft coloured glow, white pictogram inside, pop-in 0.28 s with +16 % overshoot, optional bobbing.
- Fill colours: **red `(210,36,46)`** danger/negative · **blue `(40,150,240)`** neutral/info · **green `(30,170,80)`** success · **dark red `(190,30,44)`** captured/blocked · **royal blue `(50,90,190)`** documents/rules · teal `(30,110,200)` boats.
- Pictograms built in: `car plane ship boat skull rifle hat fist jail passport virus check house loop swimmer`.
- **Negation gag:** icons appear blue, turn red, then a white slash (9 px, dark core) crosses them one after another on the narrator's words.
- Hazard clusters: red circles with ripple rings (circle variant) popping one by one on listed words.
- Size is **world-anchored**: r = base·(zoom/ref)^0.8 (clipped) so icons shrink while the camera zooms out.

### 2.7 Labels, numbers, highlights
- Font **Montserrat** (variable TTF, weights ExtraBold/Black). Tag styles: **white** with dark stroke (≈0.09·size), **red box** `(214,36,46)` with white text, **yellow** `(255,214,64)`, **blue pill** `(24,62,170)` with white outline. Rotate ±4–9°, size 40–110 px, pop-in on the exact word.
- Big year / number tags: 110 px, top-left (170,150) or centre-top. Counters count up (smoothstep) then swap to the final text.
- Area highlights: green glowing polygon (danger zones), red tinted country fill (α 0.5) with a white "CLOSED"-style tag, cyan water-body fill detected from the terrain texture (α 0.42), **frost/ice** overlay with noise, cracks and falling snow for frozen scenes, green virus icons spreading for epidemics.
- Dashed **white arrow with label** to a destination; **red dashed line** for wrong-way / negative movement.
- **Speech bubble:** white rounded box, typewriter text 40 px ExtraBold dark `(18,24,40)`, emphasised line in orange `(224,96,20)`, tail pointing at the avatar.
- Confetti burst for the arrival/finish.

### 2.8 Captions
- Montserrat **ExtraBold 42 px**, white, **5-px dark stroke `(6,12,24)`**, centred at **y = 1060**.
- Chunks of ≤ 4 words / ≤ 22 characters, each shown for its share of the phrase window (word timing ∝ word length).
- Key words (numbers, names, nouns that matter) in **yellow `(255,214,64)`**.

### 2.9 Finale (optional but recommended)
- Cross-fade (0.45 s) to a **rotating Earth globe** (orthographic, radius 335 px, centre y 700, blue atmosphere glow, star field). The whole route draws across it, home pin at the end.
- Stacked **blue pills** (62 px, white outline) appear one per final phrase – a 3-beat punch (e.g. number / count / one idea).

### 2.10 Sync to the voiceover
- Each spoken phrase has a `(start, end)` window taken from the **pauses** in the audio (0.4–0.6 s = sentence end, 0.2–0.35 s = comma).
- Every sentence must trigger **at least one on-screen event** (tag, icon, highlight, camera move). Events are tied to **words** (`'w3:word'` = start of a chosen word in phrase 3), not to guessed seconds.
- Pace: a new visual every 2–3 s; ~2.5–3.5 words per second.

### 2.11 Colour palette
Yellow route `#FFE814` · caption yellow `#FFD640` · red `#D2242E` · blue `#2896F0` · green `#1EAA50` · cyan water `#46DCF0` · navy `#1A2646` (badge/pills `#183EAA`) · dark `#071426` · text stroke `#060C18`.

---

## 3. WORKFLOW COMMANDS

Wait for the user's confirmation after each command. One stage per message.

### `start`
1. Confirm this playbook is loaded; unzip the template and run `prep_texture.py` (see §0). Report only "ready" or the error.
2. In 4 lines restate the pipeline: `continue` → `topic: X` → record VO → `vo` → `description`.
3. Ask for **anything to avoid** (topics already published). Then wait for `continue`.

### `continue`  → 10 viral topics in this niche
- Use **web search** (≥ 3 searches, fresh news first) – never invent topics. Today's real date matters.
- Niche = real, verifiable true stories that move along a **path or between places** on a map (journeys, expeditions, escapes, migrations, border/geography oddities, records, "how X became Y").
- For each of 10 topics give: **working title · 1-line hook · why it can go viral** (extreme number, rule/constraint, obstacle chain, record, recent news) **· map fit 1–5** (does a route/places carry the story?) **· fact-check risk (low/med/high) · sources available**.
- Exclude topics the user lists as already made. Rank best-first. Then wait for the user to pick (`topic: X`).

### `topic: X`  → script + scene map
1. Research X with web search (≥ 4 sources; prefer official / major outlets). Collect dates, numbers, names (correct spellings), places with coordinates, order of events.
2. Write the script **in the user's exact style** (see §3.1) and show it.
3. Show a **fact-check table**: claim → source → confidence; mark anything unverified.
4. Show a **scene map** (§3.2).
5. Tell the user to record the voiceover and send it with `vo`. Stop.

#### 3.1 Script style (exact)
- **90–115 s ≈ 260–330 words**, plain spoken English, digits for numbers.
- Sentence 1 = **hook**: a bold claim + the single rule/constraint that makes the story special (`…with just one rule: …`).
- Then **chronological short sentences (6–20 words)**, each carrying a date, number or place and ideally one visual event. Rhythm: setup → obstacle → how it was overcome/what it cost → next obstacle.
- Quote the character's own words once if a reliable quote exists.
- Avoid lists, jargon, hedging, long subordinate clauses; one idea per sentence.
- Final beat = **3-part punch** (`<big number>. <count>. <one idea>.`).
- Every sentence must be mappable to a place or a timeline mark.

#### 3.2 Scene map (table, one row per sentence/phrase)
| # | phrase (start words) | est. time | map focus (lon, lat, zoom) | camera move | route (tip → waypoint) | events (type · anchor · word cue) |
|---|---|---|---|---|---|---|
Example row format only: `4 | "<first words of the sentence>…" | 26.9–31.4 | (<lon>, <lat>, 90) | slow push + rotate | stay | icon×8 hazard circles · geo cluster · one per listed word`.
Use real coordinates, keep camera moves physically sensible (whip between far places, zoom-in for events).

### `vo`  (with the audio file)  → build + render at the same quality
1. Do §1 (audio + transcript check). Copy the template: `cp -r /home/claude/template /home/claude/video_N`; save audio to `assets/voiceover.mp3`.
2. Run `python tools/audio_pauses.py assets/voiceover.mp3 --text transcript.txt` and **verify by hand**: words/second 1.8–4.5 per phrase; fix phrase boundaries to the neighbouring pause when a phrase is flagged. Split long sentences at inner pauses so events can hit exact sub-phrases.
3. Write `story.py`: `PHRASES`, `WAYPOINTS`, `ROUTE_SCHEDULE`, `CAMERA`, `EVENTS`, `FINALE`, `WALKER`.
4. **Test frames before any render:** `python render.py --test t1 t2 … t16` (8 per row). View them; at least one frame per beat plus every transition (whips, zoom-ins, finale). Fix: overlaps, off-screen labels, empty frames, blurry close-ups, anything below §2.
5. Run an exception sweep (render a frame every 0.5 s in Python) to catch crashes.
6. Deliver **the project as a ZIP** (default; the user renders on GitHub Actions) – clean folder: `engine.py, story.py, render.py, prep_texture.py, tools/, assets/ (audio, font, countries), .github/workflows/render.yml, README.md, requirements.txt` (no `tex/*.npy`, no `output/*`). If the user asks to render here, follow §4.4.
7. Report in ≤ 8 lines: what was built, anything uncertain (facts, timings), how to render.

### `description`
Return, ready to paste:
- **3 title options** (≤ 70 chars, curiosity + number, no clickbait lies).
- **Description:** hook sentence, 2–3 sentence summary, **chapters with timestamps** computed from the phrase windows (`0:00`, `0:11`, …), sources list, 5–8 hashtags.
- **Tags:** 15–25 comma-separated.
- **Pinned comment** (question to drive comments) and **thumbnail text** idea (≤ 4 words).
- Shorts-safe wording; no claim that failed the fact-check.

---

## 4. RENDER METHOD (repeatable without any old files)

### 4.1 Environment facts (claude.ai sandbox)
- Ubuntu, Python 3.12, **1 CPU, ~4 GB RAM, ~10 GB disk**, `bash` calls are killed after **300 s** and background processes die when the call returns → long jobs must be split into steps of < 300 s.
- **Network allowlist only:** PyPI (`pip install … --break-system-packages`), npm, GitHub (raw / releases / codeload; the GitHub API is rate-limited), Ubuntu apt. Everything else (Wikimedia, HuggingFace, tile servers, Google, NASA sites) is blocked – the user cannot widen it from the chat.
- Therefore **all assets come from pip or GitHub**: terrain from `basemap-data` (bmng.jpg 5400×2700 + shadedrelief.jpg 10800×5400), font Montserrat (GitHub `google/fonts`), country outlines (GitHub `johan/world.geo.json`) – already inside the template ZIP.
- Large images must be processed **in strips** (done in `prep_texture.py`) or the process is killed (OOM).
- Blender is possible (`uv python install 3.11` → `uv pip install bpy`) but is NOT needed and is far too slow on 1 CPU; the OpenCV renderer is the method.

### 4.2 Pipeline
1. `prep_texture.py` → `tex/L0..L5.npy` (terrain mip levels).
2. `render.py` → for each frame `t = i/30`:
   camera(t) → inverse perspective map (screen→ground) → sample terrain (mip blend) → haze + polar fade → route (near-plane clipped polylines) → walker avatar → **events** (OpenCV layer) → Pillow layer (tags, counters, bubbles, captions) → optional globe finale cross-fade → motion-blur average of 3–5 sub-frames when the camera is fast.
3. Frames are streamed as raw BGR into `ffmpeg … -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p`.
4. Multi-core: frames are split into N chunks (one process each, `--workers`), then `ffmpeg -f concat` joins the parts and muxes `assets/voiceover.mp3` (`-c:a aac -b:a 192k -shortest`).

### 4.3 Commands
```bash
python prep_texture.py                 # once per environment
python render.py --test 0.3 2 5 8 …    # contact sheet -> output/test.png  (ALWAYS before rendering)
python render.py --end 8               # quick 8-second preview video
python render.py                       # full render, all cores -> output/video.mp4
python render.py --range 0 600         # only frames 0..599 -> output/part.mp4 (for chunked rendering here)
```
Speed: ≈ 0.12–0.4 s per frame per core (fast-motion frames cost 3–5×). 111 s ≈ 3 300 frames ≈ 20–25 min on 1 core, ≈ 6–10 min on 4 cores.

### 4.4 Rendering inside the chat sandbox (only if the user asks)
Split into `--range` chunks of ≈ 250 frames (< 300 s each), write each part to `output/p1.mp4, p2.mp4…`, then
`ffmpeg -f concat -safe 0 -i list.txt -i assets/voiceover.mp3 -c:v copy -c:a aac -b:a 192k -shortest out.mp4`, copy to `/mnt/user-data/outputs/`, `present_files`.

### 4.5 GitHub Actions (default for the user)
The ZIP contains `.github/workflows/render.yml` (workflow_dispatch). User uploads the folder to a repo → Actions → *Render video* → Run (optional input = seconds for a preview) → downloads the artifact. Runner uses `ffmpeg` from apt, Python 3.11, `--workers $(nproc)`.

### 4.5b `story.py` cheat-sheet
All coordinates are real `(lon, lat)`. Time values accept `12.5`, `'p3'` (phrase start), `'p3e'` (phrase end), `'w3:word'` (word start), `'w3:word:e'`, plus `+0.4` offsets.

| key | meaning |
|---|---|
| `PHRASES` | `[(text, start, end, {highlight words lowercase})]` – captions + timing |
| `WAYPOINTS` | `[(name, lon, lat, mode)]` mode = how you arrive: `w` line, `s` cyan, `f` white |
| `ROUTE_SCHEDULE` | `[(time, waypoint index or name)]` – where the line tip is; two keys with the same time = jump |
| `CAMERA` | `[(t, lon, lat, zoom, rot°, tilt°)]` – first key = hook start |
| `WALKER` | avatar on the line tip (`t0,t1,base,ref,cap,hide,companions`) or `None` |
| `FINALE` | `dict(t0, pills=[(text,time)], spin=(lon0,lat0,lon1,lat1))` or `None` |
| `EVENTS` | list of dicts below |

Event `type`s (all take `t0`, `t1`, `fade`, and an anchor `geo=(lon,lat)` / `tip=True` / `screen=(x,y)` + `dx,dy` px):
`tag(text,size,rot,mode white|red|yellow|blue)` · `counter(fmt,n0,n1,c0,c1,final_fmt)` · `bubble(lines,highlight,type_t0)` · `icon(kind,r,fill,fill_to,t_change,slash_t0,shape hex|circle,world,rmin,rmax,bob)` · `badge(r,shape,spin,world,exp,cap)` · `pin` · `poly(coords,color,line,alpha)` · `country(names,color,alpha)` · `water(bbox,color,alpha)` · `frost(geo,rx,ry,snow)` · `arrow(a,b,gap,lift,label,color,dashed)` · `confetti(geo,dur,count)`.

---

## 5. RULES (non-negotiable)

1. **Never reuse old video content or code.** No old script text, names, places, route, `story.py`, camera keys or events. Only the engine and this style guide are reused. A new topic = a new `story.py`.
2. **Work one stage at a time** (`start` → `continue` → `topic` → `vo` → `description`). Finish a stage, show the result, wait for the user.
3. **Never fall below this quality:** hook within the first 2 s · continuous camera with motion blur on whips · map fills the whole screen (no canvas/grid) · every sentence triggers an event · captions synced with yellow keywords · icons/tags pop on the exact word · finale globe with 3-beat pills · 720×1280 @ 30 fps · test frames reviewed for every beat before delivering.
4. **Ask for the transcript and the VO file first** (§1). No timings without audio.
5. **Facts:** research with web search, cite sources in the fact-check table, correct name spellings, flag unverified claims and inconsistent numbers; do not present guesses as facts. Route lines are illustrative unless exact data exists – say so.
6. **Honesty about limits:** satellite texture is 30 px/deg – close-ups (zoom > 60) are soft, keep them short and covered by overlays/motion; no real photos; no generated video; no Hindi/other-language TTS (the user records the voice).
7. Keep story-specific logic **only in `story.py`**. Improve `engine.py` only when needed, and re-test all event types after any engine change.
8. Be concise: short status lines, contact-sheet images, a clear next step. Never expose internal tool chatter.

---

## 6. QUALITY CHECKLIST (run before delivering any video)
- [ ] First frame is already moving; landing at ~1.9 s; avatar pop + spin visible.
- [ ] No frame shows a void, a blue sheet/grid, or labels off-screen / overlapping the avatar.
- [ ] Each beat has a camera key and ≥ 1 event; events use word cues.
- [ ] Route tip matches the narration at every beat (check 3 random timestamps).
- [ ] Captions: ≤ 4 words/chunk, yellow keywords, correct name spellings.
- [ ] Close-ups (zoom > 60) are short; fast moves have motion blur.
- [ ] Finale pills match the last 3 phrases; globe route finishes at the home pin.
- [ ] Exception sweep passed; `--end 6` preview rendered; audio length = video length.
- [ ] Fact-check table delivered; unverified claims listed.

## 7. KNOWN PITFALLS (learned)
- Python 3.12 sandbox has no `bpy` wheel; irrelevant for this method.
- Mirrored/diagonal lines = points behind the camera → use near-plane clipping (`clip_runs`), keep tilt ≤ 58°.
- Dateline crossing → set `UNROLL_CUT`; Americas→Asia strip uses `-30`.
- Tiny regions (a few km) need zoom 70–110; icon radius must use `world=` scaling or they swallow the screen.
- Labels placed relative to the walker tip (`tip=True`) avoid overlaps better than geo anchors at high zoom.
- `audio_pauses.py` alignment is a **starting point**: verify with words/second and shift boundaries to the neighbouring pause when flagged.
- The first caption chunk can start slightly before the first spoken word if the audio has leading silence – set the phrase start at the real speech start.
