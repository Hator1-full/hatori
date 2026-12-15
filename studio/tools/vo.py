"""Lektor ElevenLabs dla Reels: każda linia osobno (pełna kontrola pauz), z czasami znaków.
   python3 studio/tools/vo.py studio/video/vo/<reel>.json
   JSON: {"voice": "<voice_id>", "lines": [{"id": "a1", "text": "..."}]}
   Wynik: studio/video/vo/<reel>/<id>.mp3 + <id>.json (słowa z czasami). Plik o tym samym tekście nie jest generowany ponownie.
   Klucz API wstawia proxy środowiska (nagłówek xi-api-key), w kodzie go nie ma."""
import base64, hashlib, json, sys, urllib.request
from pathlib import Path

spec_p = Path(sys.argv[1]); spec = json.loads(spec_p.read_text())
out = spec_p.with_suffix(""); out.mkdir(exist_ok=True)
model = spec.get("model", "eleven_multilingual_v2")
vs = spec.get("settings", {"stability": 0.5, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 1.0})
lines = spec["lines"]
for i, ln in enumerate(lines):
    key = hashlib.sha1(json.dumps([spec["voice"], model, vs, ln["text"]], ensure_ascii=False).encode()).hexdigest()[:10]
    meta = out / f"{ln['id']}.json"
    if meta.exists() and json.loads(meta.read_text()).get("key") == key:
        continue
    body = {"text": ln["text"], "model_id": model, "voice_settings": vs, "seed": 7,
            "previous_text": lines[i - 1]["text"] if i else None, "next_text": lines[i + 1]["text"] if i + 1 < len(lines) else None}
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{spec['voice']}/with-timestamps?output_format=mp3_44100_192",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "xi-api-key": "proxy-injected"})
    r = json.load(urllib.request.urlopen(req, timeout=120))
    (out / f"{ln['id']}.mp3").write_bytes(base64.b64decode(r["audio_base64"]))
    a = r["alignment"]; words, cur = [], None
    for ch, s, e in zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]):
        if ch.isspace():
            cur = None; continue
        if cur is None:
            cur = {"w": "", "s": s, "e": e}; words.append(cur)
        cur["w"] += ch; cur["e"] = e
    meta.write_text(json.dumps({"key": key, "text": ln["text"], "dur": a["character_end_times_seconds"][-1], "words": words}, ensure_ascii=False, indent=1))
    print(ln["id"], round(a["character_end_times_seconds"][-1], 2), "s")
