"""Lektor ElevenLabs dla Reels: każda linia osobno (pełna kontrola pauz), z czasami znaków.
   python3 studio/tools/vo.py studio/video/vo/<reel>.json
   JSON: {"voice": "<voice_id>", "lines": [{"id": "a1", "text": "..."}]}
   Wynik: studio/video/vo/<reel>/<id>.mp3 + <id>.json (słowa z czasami). Plik o tym samym tekście nie jest generowany ponownie.
   Klucz API wstawia proxy środowiska (nagłówek xi-api-key), w kodzie go nie ma."""
import base64, hashlib, json, re, subprocess, sys, urllib.request
from pathlib import Path

spec_p = Path(sys.argv[1]); spec = json.loads(spec_p.read_text())
out = spec_p.with_suffix(""); out.mkdir(exist_ok=True)
model = spec.get("model", "eleven_multilingual_v2")
vs = spec.get("settings", {"stability": 0.5, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 1.0})
lines = spec["lines"]
dur = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)
def speech_end(f):
    o = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-af", "silencedetect=n=-45dB:d=0.1", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = re.findall(r"silence_start: (-?[\d.]+)", o); en = re.findall(r"silence_end: ([\d.]+)", o)
    return float(st[-1]) if st and len(st) > len(en) else dur(f)
def tail_db(f):
    o = subprocess.run(["ffmpeg", "-hide_banner", "-sseof", "-0.06", "-i", str(f), "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.search(r"max_volume: (-?[\d.]+)", o).group(1))
norm = lambda x: re.sub(r"[^\wąćęłńóśźż ]", "", re.sub(r"\[[^\]]*\]", "", x.lower())).split()
def stt(mp3, text):
    """Kontrola: ElevenLabs Scribe ma rozpoznać dokładnie ten tekst, bez dopowiedzianych sylab, każde słowo pewne."""
    r = subprocess.run(["curl", "-s", "-X", "POST", "https://api.elevenlabs.io/v1/speech-to-text", "-H", "xi-api-key: proxy-injected",
                        "-F", "model_id=scribe_v1", "-F", "language_code=pol", "-F", f"file=@{mp3}"], capture_output=True, text=True)
    st = json.loads(r.stdout); got = [w for w in st["words"] if w["type"] == "word"]
    got = [w for w in got if not w["text"].startswith("[")]
    weak = [f'{w["text"]}({w.get("logprob", 0):.2f})' for w in got if w.get("logprob", 0) < -0.35]
    t = tail_db(mp3); ok = norm(st["text"]) == norm(text) and not weak and t < -45
    return ok, f'{st["text"]}' + (f' | niepewne: {", ".join(weak)}' if weak else '') + (f' | koniec {t} dB' if t >= -45 else '')

bad = 0
for i, ln in enumerate(lines):
    key = hashlib.sha1(json.dumps([spec["voice"], model, vs, ln.get("tag", ""), spec.get("tempo", 1.0), ln["text"]], ensure_ascii=False).encode()).hexdigest()[:10]
    meta = out / f"{ln['id']}.json"; mp3 = out / f"{ln['id']}.mp3"
    if meta.exists() and json.loads(meta.read_text()).get("key") == key:
        print(ln["id"], "OK  (cache)", json.loads(meta.read_text()).get("stt", "")); continue
    # <break> na końcu: bez niego ElevenLabs często ucina ostatnią głoskę. Po przerwie model bywa, że dopowiada sylabę,
    # więc plik kończy się 0.22 s po ostatniej literze tekstu. Każda wersja przechodzi kontrolę Scribe, inaczej następny seed.
    for seed in (7, 11, 23, 42, 77, 101, 131):
        # eleven_v3: emocja tagiem na początku frazy (np. [excited]), bez <break> i bez previous/next_text (v3 ich nie obsługuje)
        v3 = model == "eleven_v3"; pre = (ln.get("tag", "") + " ") if v3 and ln.get("tag") else ""
        body = {"text": pre + ln["text"] + ("" if v3 else ' <break time="0.4s" />'), "model_id": model, "voice_settings": vs, "seed": seed, "language_code": "pl"}
        if not v3: body.update(previous_text=lines[i - 1]["text"] if i else None, next_text=lines[i + 1]["text"] if i + 1 < len(lines) else None)
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{spec['voice']}/with-timestamps?output_format=mp3_44100_192",
                                     data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "xi-api-key": "proxy-injected"})
        r = json.load(urllib.request.urlopen(req, timeout=120))
        raw = out / f"{ln['id']}.raw.mp3"; raw.write_bytes(base64.b64decode(r["audio_base64"]))
        P = len(pre); n = len(ln["text"]); a = {k: v[P:P + n] for k, v in r["alignment"].items()}; cut = a["character_end_times_seconds"][n - 1] + 0.22
        if v3:  # v3 nie dopowiada sylab, ale jego czasy liter kończą się przed końcem dźwięku: nie przycinamy, koniec mierzymy z dźwięku
            # v3 mówi wolniej i zaczyna po ~0.2 s ciszy: ucinamy ciszę na starcie i przyspieszamy (atempo, ton bez zmian)
            T = spec.get("tempo", 1.0); lead = max(0.0, a["character_start_times_seconds"][0] - 0.04)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", f"atrim=start={lead:.3f},asetpts=PTS-STARTPTS,atempo={T}", "-b:a", "192k", str(mp3)], check=True)
            for k in ("character_start_times_seconds", "character_end_times_seconds"): a[k] = [max(0.0, (x - lead) / T) for x in a[k]]
        else:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", f"atrim=0:{cut:.3f},afade=t=out:st={cut - 0.07:.3f}:d=0.07", "-b:a", "192k", str(mp3)], check=True)
        if raw: raw.unlink()
        ok, msg = stt(mp3, ln["text"])
        print(ln["id"], f"seed {seed}", "OK " if ok else "ŹLE", msg)
        if ok: break
    else:
        bad += 1; print(ln["id"], "NIE PRZESZŁO KONTROLI — zmień tekst frazy")
    words, cur = [], None
    for ch, s0, e in list(zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]))[:n]:
        if ch.isspace():
            cur = None; continue
        if cur is None:
            cur = {"w": "", "s": s0, "e": e}; words.append(cur)
        cur["w"] += ch; cur["e"] = e
    if ok: meta.write_text(json.dumps({"key": key, "text": ln["text"], "dur": max(a["character_end_times_seconds"][n - 1], speech_end(mp3) - 0.22), "end": dur(mp3), "stt": msg, "words": words}, ensure_ascii=False, indent=1))
sys.exit(1 if bad else 0)
