---
name: car-reel
description: Full pipeline for a 15-20 s vertical car reel from Canon C-Log3 footage - grade in DaVinci Resolve Studio with the user's Canon DRX PowerGrade, cut camera on/off shake by measurement, assemble a beat-cut sequence in Premiere Pro, stabilize only shaky shots (rigid vidstab, verified by measurement - Warp swims), generate a different original track per car (phonk / Brazilian funk / jazz), export a 4K master and a light client-review copy. Use when the user gives a folder of car clips (6N8A*.MP4) and asks to grade, edit, "собери ролик как с Kia", "покрась в моём стиле", or similar.
---

# Car reel: Canon C-Log3 → Resolve (Canon DRX) → Premiere → beat-cut reel

Proven on Kia Sportage and Peugeot 3008 (Nov 2026). Scripts live in `scripts/`, the grade in `assets/Canon.drx`.
Talk to the user in Russian. Keep their originals untouched; write new files next to the footage.

## Folder convention (per car)
```
<car folder>/6N8A*.MP4        raw Canon C-Log3, 3840x2160 HEVC 23.976, shot vertical
<car folder>/cc/*.mov         graded clips rendered from Resolve (2160x3840 H.264)
<car folder>/grade/Canon.drx  copy of the DRX used
<car folder>/рендер/          music .wav, 4K master, "*_на_проверку.mp4" review copy
```
Working/QA files: `C:\Users\Admin\Desktop\for claude\herk-edit-kit\video-projects\<car>-reel\qa\`.

## Environment
Resolve scripting (Resolve Studio 20.x, external scripting already enabled):
```bash
export RESOLVE_SCRIPT_API="C:/ProgramData/Blackmagic Design/DaVinci Resolve/Support/Developer/Scripting"
export RESOLVE_SCRIPT_LIB="C:/Program Files/Blackmagic Design/DaVinci Resolve/fusionscript.dll"
export PYTHONPATH="$RESOLVE_SCRIPT_API/Modules"
```
If `scriptapp('Resolve')` returns None, Resolve is not running (or crashed): start
`"/c/Program Files/Blackmagic Design/DaVinci Resolve/Resolve.exe"` and poll until a project is available.
Premiere: `premiere-pro-mcp` (CEP bridge) is installed; drive it with `node scripts/ppro.mjs call <tool> '<json>' ...`
(Premiere must be open with the MCP panel). Use forward slashes in JSON paths.
Never pass a JSON value containing spaces through an unquoted shell variable (word splitting breaks the call).

## 1. Grade in Resolve with the Canon DRX
The look: `CST IN (Canon Cinema Gamut/C-Log3 → DWG) → EXP → WB → CON → HSV SAT → … → CST OUT → LUT Rec709_Cinematic`.
Template project `krzysiu kia` holds the settings to copy: timeline 2160x3840, 23.976, DaVinci YRGB,
timeline DaVinci WG/Intermediate, output Rec.709-A; clip transform Rotation 90, Zoom 0.58.
```bash
python -X utf8 scripts/resolve_grade.py setup "krzysiu kia" "<new project>" "<car folder>" "<skill>/assets/Canon.drx"
python -X utf8 scripts/resolve_grade.py stills "<new project>" <qa>/stills     # one graded frame per clip
python -X utf8 scripts/resolve_grade.py render "<new project>" "<car folder>/cc"
```
Critical Resolve API quirks (each one crashed Resolve once):
- `Graph.ApplyGradeFromDRX` / `SetLUT` work only for the CURRENT clip on the Color page. Never call them on other clips.
  Apply to the current clip, then `currentItem.CopyGrades(otherItems)`.
- The DRX does not carry the LUT path; set node 12 to `5 Free Luts\Rec709_Cinematic.cube` after applying.
- `Timeline.ApplyGradeFromDRX` does not exist in 20.2.
- Never modify the user's other projects (peug, peugeot, pug, ...); create a new one.
### Technical Rec.709 check and correction (ALWAYS, the user asked "проверяй контраст, экспозицию, пересветы")
The DRX alone is not enough: on Kia it gave milky blacks (p1 9-12 %) and washed exteriors (mids 72-80 %), dark interiors.
1. Measure: `python -I -X utf8 scripts/scopes.py "<car>/cc/*.mov"` (p1/p50/p99, clip%, crush%, WB on neutrals, flags).
2. Correct in Resolve on a NEW local colour version "rec709" per clip (`AddVersion`/`LoadVersionByName`; the user's
   Version 1 stays), CDL on node 3 "WB" only, closed loop on exported stills:
   `python -X utf8 scripts/resolve_tune.py "<project>" <qa>/grade/tune 3 rec709` - exposure (offset), contrast/black point
   (slope around pivot 0.42), WB (per-channel offset). Converges for exteriors in 4-6 steps.
   Hard clips (interior with bright windows, glossy close-ups): `scripts/resolve_tune3.py ... "<clip>:<p1>:<p50>:<p99>,..."`
   adds power (gamma) for mids; if Newton stalls, grid-search offset/slope/power. With power ~0.4 the WB offset gain is
   ~1/580 per % - correct WB with small steps or interpolate the zero crossing, otherwise it oscillates.
   Targets: p1 4-5 %, exterior with sky p50 ~55, close-up ~48-50, interior ~20-24 (keep it an interior), p99 <= 93-94,
   INTERIORS: windows must keep detail - p99 <= ~86-88 and < 1 % of pixels >= 93 % (the user called a 9 % near-white
   windscreen "пересвет"); use slope < 1 (0.8) + power ~0.55 + negative offset, grid-search with that constraint.
   Glowing lamps (LED DRL, taillights) may exceed it - that's light, not clipping.
   clip% < 0.5 (glints only), |wbR|,|wbB| < 1.
3. Render to `<car>/cc_rec709/` (never overwrite the user's `cc/`), re-run scopes.py on the renders, look at a
   before/after tile.
4. In Premiere never relink with `relink_media` (CEP relink can hang Premiere). Import cc_rec709, rebuild subclips with the
   same frame ranges and a new sequence.
Check the stills tile before rendering: upright, not clipped, colours natural. The user wants "a nice log with normal contrast
and colours"; do not invent per-clip looks. Only if a clip is clearly off (exposure/WB), adjust node 2 EXP or 3 WB via `SetCDL`
on the current clip.

## 2. Measure shake, choose shots
```bash
python -I scripts/shake.py "<car folder>" <qa>/shake.json "*.MP4" "transpose=1"
```
Per clip it prints suggested in/out where camera on/off shake ends (jitter of global motion vs its 0.5 s average,
speed and sharpness). Drop clips that are short or shaky throughout; drop accidental 1-2 s clips.

Shot list - the user wants LONG shots: every shot 8 beats (2 bars = 3.34 s at 143.86 BPM), never shorter.
Default: 6 shots x 8 beats = 48 beats = 12 bars = 20.0 s (music with 12 bars), cuts on every second bar line,
first cut on the drop (beat 8). 1 intro wide → 2 light/detail → 3 orbit/3-4 → 4 rear → 5 ONE interior → 6 hero ending.
Pick each 80-frame window with `sway.py --scan <clip> 80` (calmest first) and check the frames visually.
Order: wide → light/detail → badge → 3/4 → rear → taillight → badge/hybrid/logo → interior → hero front.
Content check (client feedback): no protective film / plastic / covers visible on floors, seats or mats (Peugeot 6316
showed blue film in the driver's footwell → removed). Look at every interior frame tile before building.
```bash
python -I -X utf8 scripts/beat_plan.py <qa>/shake.json <qa>/beat_plan.json 10 "6311:8:общий план,6321:4:фара,..."
```
`10` = beat length in frames. Each window is the steadiest part of the trimmed range (score = jitter + small speed
penalty; a smooth gimbal slide is good, only jitter is bad).
Light check (client feedback): the car must read as ONE paint colour. Reject shots where hard sun hits the front and the
side stays in cold shade - it looks like a repainted panel. Prefer even/overcast light for the opening wide shot; tile
candidate frames and look before choosing.

## 3. Music (original, never the reference track)
Tempo is chosen so one beat is an integer number of frames at 23.976 fps, so every cut is frame-exact:
- 10 frames/beat = 143.86 BPM (phonk, default), 12 frames/beat = 119.88 BPM (jazz).
```bash
python -I scripts/make_phonk.py <out_raw.wav> 11 [a|b]     # a = F phrygian tune (Kia), b = G phrygian tune (Peugeot); add new variants per car
python -I scripts/make_jazz.py  <out_raw.wav> <seconds> 119.88
ffmpeg -i <raw> -af "loudnorm=I=-14:TP=-1.0:LRA=9" -ar 48000 -c:a pcm_s24le "<car>/рендер/фонк_<car>_18s.wav"
```
Phonk = distorted gliding 808 (low F/G), pitched cowbell melody, half-time clap, hats with rolls; bars 0-1 intro, drop on bar 2,
final 808 dive.
Every car needs a genuinely DIFFERENT track: the user said Peugeot's phonk variant "is just the same thing slowed down"
(half-time clap + same 808/cowbell recipe = same feel). Change groove, instruments and key, not just the melody:
```bash
python -I scripts/make_funk.py <out_raw.wav> 11 [seed]   # full-time Brazilian funk: clap on 2&4, syncopated kick, short 808s,
                                                          # saw chord stabs, bell arp, snare-roll build, tape-stop end, D minor
```
Keep a log of which recipe/key went to which car and don't repeat - the user wants a COMPLETELY different genre per car,
not a variant: Kia = drift phonk (make_phonk.py a, F phrygian, 143.86 BPM); Peugeot = French house / nu-disco
(`scripts/make_house.py <out> 10` - four-on-the-floor, disco chords, octave bass, A major, 119.88 BPM = 12 frames/beat,
10 bars = 20.02 s). make_funk.py (D minor Brazilian funk) is still unused for a final.
Interior with something unwanted at the bottom (film, covers): punch in instead of dropping the shot - Premiere
`set_clip_scale 140` + `set_clip_position x=1080 y=2688` keeps the top 71 % of a 2160x3840 frame. If the user sends a reference (TikTok etc.), ask before downloading, then measure BPM, groove, key and
balance (see the Kia session: snare spacing gives the true tempo) and write a new tune in that style.

## 4. Premiere
New project per car (`create_project` in `Documents/Adobe/Premiere Pro/25.0/<car>.prproj`; save the open one first), then:
`create_bin` → `import_media` (cc/*.mov) → `create_subclip` per shot from beat_plan (`in_s/out_s`) →
`create_sequence_from_clips` → verify every clip starts on an integer beat (`get_sequence_structure`, start*fps/beatFrames) →
`import_media` music → `overwrite_clip` on `audio_track_index: 1` at 0 → `save_project`.

Stabilization - the user's rule (Peugeot v1-v4): light Warp on usable shots, never Warp on strongly shaky ones.
1. Measure every chosen window on the SOURCE with `scripts/sway.py <cc clip> <t0> <frames>` (trajectory sway in px of a
   1080x1920 frame = what the eye calls shake):
   - < 2 px steady, 2-4.5 px light  → keep, Warp Stabilizer with the USER'S PRESET (read off their own Peugeot Warp,
     2026-12-04, "всегда ставь такие" - supersedes the older 15 % / Additional Scale 104 rule):
     Smoothness **10**, Method Subspace Warp, Framing = Stabilize, Crop, Auto-scale (2), Maximum Scale 150,
     Action-safe 0, **Additional Scale 100** (no extra crop), Advanced: **Detailed Analysis ON** (prop index 17 = true),
     Rolling Shutter Ripple = Automatic (0), Crop Less <-> Smooth More 50, Synthesis defaults.
     `stabilize_clip {"smoothness":10}`. The user may leave a shot without Warp (Peugeot finale 6315) - keep it that way.
     Extending a warped clip leaves "New frames need analyzing; click Analyze" burned into the export. Toggling
     Detailed Analysis does NOT re-analyze; what works: `remove_effect_by_name` Warp → `stabilize_clip {"smoothness":10}`
     → `set_effect_property` index 17 true (all in one ppro.mjs call), then check frames of the export for the banner.
     ALSO ALWAYS turn ON Advanced > "Detailed Analysis" (the user pointed out it was missing - without it Warp tracks
     fewer points and floats on moving shots). It is an analysis setting: set it right after `stabilize_clip`, before the
     analysis finishes (like smoothness); in get_effect_properties the Advanced checkboxes show as unnamed booleans,
     so find its index first and read it back. If it cannot be set from the script, tell the user to tick it in
     Effect Controls instead of silently skipping it.
     The user prefers this over rigid ffmpeg vidstab (which needed ~15 % zoom). Do not switch Method from a script -
     Premiere keeps Subspace Warp in the render regardless (measured on Kia).
   - > 4.5 px strong → do NOT use the window. `sway.py --scan <clip> 40` lists the calmest windows of the clip; take one
     < ~2.5 px, else replace the shot with another clip (Peugeot: shaky "hybrid" badge → steering wheel).
2. Smoothness 12-15 still removes most bob (Peugeot gimbal shots: 1.0 px → 0.4 px) with auto-scale only ~100.6-101 % and
   almost no bending. Smoothness 50 (Kia/Peugeot v1) made shaky shots swim (swim up to 4.2); NO Warp at all (v3) left visible
   bob that the user called "strong shake". Don't repeat either.
3. Setting Warp's Method via `set_effect_property` reads back but Premiere doesn't re-stabilize from a script - useless.
   Smoothness passed in `stabilize_clip` does apply (auto-scale drops). Wait until `inspect_stabilizer_status` shows an
   Auto-scale value on every clip before exporting.
4. After export ALWAYS measure: `sway.py --plan <beat_plan.json> <export> 10` (every shot ≤ ~1.5 px), `swim.py` (Warp
   bending, keep < ~1) and `wobble.py` (jitter ≤ ~0.07). A single big `peak` with normal sway is usually an ffmpeg -ss seek
   duplicating a frame - confirm with exact frame selection (`select=between(n,...)`) before treating it as a stutter.
Rigid ffmpeg vidstab (`scripts/rigid_stab.py`) is a fallback only - it zooms ~15 %, the user wants Warp with their preset (smoothness 10, no extra crop).

## 5. Export and verify
```
export_sequence  preset "C:/Program Files/Adobe/Adobe Premiere Pro 2025/MediaIO/systempresets/4E49434B_48323634/01 - Match Source - High bitrate.epr"
→ <car>/рендер/<Car>_фонк_18s_4K.mp4
ffmpeg -vf scale=1080:1920 -c:v libx264 -preset slow -b:v 9M -maxrate 12M -bufsize 18M -c:a aac -b:a 192k -movflags +faststart
→ <car>/рендер/<Car>_фонк_18s_на_проверку.mp4   (~20 MB, fits messengers; send it to the user with SendUserFile)
```
Verify: duration, loudness (~-13 LUFS, peak < -0.5 dB), scene-cut times divided by beat length are integers, a 9-frame tile
of mid-shot frames looks right. Do not send anything to the client yourself.
