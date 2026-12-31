"""Gemini TTS (Google AI Studio key) -> WAV. No extra packages: plain REST.

    python suara/gemini_tts.py --list                                  # TTS models your key can use
    python suara/gemini_tts.py script.txt out.wav [--voice Puck] [--style "Say it fast, deadpan:"] [--model ...]
    python suara/gemini_tts.py --text "Hello there" out.wav --voice Kore
    python suara/gemini_tts.py --compare script.txt out_dir [--voices Puck,Kore,Charon,Fenrir]
    python suara/gemini_tts.py script.txt vo.wav --voice Orus --chunk-words 150 --tape 1.31   # whole script

Key: GEMINI_API_KEY in keys.env (or the environment). Get one at https://aistudio.google.com/apikey
Output: 24 kHz mono 16-bit WAV (raw PCM from 2.5 models is wrapped; 3.x models already send a WAV).
--style is a natural-language direction placed before the text (Gemini TTS is steerable by prompt).
"""
import argparse
import base64
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import wave

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import settings  # noqa: E402

API = "https://generativelanguage.googleapis.com/v1beta"
DEFAULT_MODEL = "gemini-3.8-flash-tts"  # newest stable one this key lists (Dec 2026); --list shows all
SR = 24000
# A few of the prebuilt voices (full list in Google's speech-generation docs).
VOICES = ["Puck", "Kore", "Charon", "Fenrir", "Aoede", "Leda", "Orus", "Zephyr", "Enceladus", "Sadachbia"]


def call(method, path, key, body=None, tries=4):
    for attempt in range(tries):
        req = urllib.request.Request(f"{API}/{path}", method=method,
                                     data=json.dumps(body).encode() if body else None,
                                     headers={"x-goog-api-key": key, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")
            # Free tier allows only a few TTS requests per minute: wait the time Google asks for, then retry.
            m = re.search(r"retry in ([\d.]+)s", msg)
            if e.code == 429 and m and "PerDay" not in msg and attempt < tries - 1:
                wait = float(m.group(1)) + 2
                print(f"  rate limit: waiting {wait:.0f}s ...", flush=True)
                time.sleep(wait)
                continue
            sys.exit(f"HTTP {e.code}: {msg[:600]}")


def list_models(key):
    out, token = [], ""
    while True:
        d = call("GET", "models?pageSize=200" + (f"&pageToken={token}" if token else ""), key)
        out += [m["name"].split("/", 1)[1] for m in d.get("models", []) if "tts" in m["name"].lower()]
        token = d.get("nextPageToken")
        if not token:
            return out


def synth(key, text, voice, model, style=""):
    # Style goes in a "director's notes" block. Written as a plain lead-in ("Narrate slowly...: <text>") the 3.x
    # models read the instructions out loud. 3.x TTS models reject systemInstruction (HTTP 400).
    prompt = f"### DIRECTOR'S NOTES\n{style.strip()}\n\n#### TRANSCRIPT\n{text}" if style else text
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    t = time.time()
    d = call("POST", f"models/{model}:generateContent", key, body)
    try:
        part = d["candidates"][0]["content"]["parts"][0]["inlineData"]
    except (KeyError, IndexError):
        sys.exit("No audio in response: " + json.dumps(d)[:600])
    return base64.b64decode(part["data"]), part.get("mimeType", ""), time.time() - t


def to_pcm(data):
    """Response bytes -> (int16 numpy array, sample rate). 3.x models send a WAV file, 2.5 models raw 24 kHz PCM."""
    import io
    import numpy as np
    if data[:4] == b"RIFF":
        with wave.open(io.BytesIO(data)) as w:
            return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16), w.getframerate()
    return np.frombuffer(data, dtype=np.int16), SR


def trim(x, sr, db=-45):
    """Cut leading/trailing silence so the gaps between chunks are all the same length."""
    import numpy as np
    hop = int(sr * 0.01)
    env = np.array([np.abs(x[i:i + hop]).max() if len(x[i:i + hop]) else 0 for i in range(0, len(x), hop)])
    loud = np.where(env > 32768 * 10 ** (db / 20))[0]
    if not len(loud):
        return x
    return x[max(0, (loud[0] - 2) * hop):(loud[-1] + 3) * hop]


def write_wav(x, sr, out):
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes())
    return len(x) / sr


def save(data, out):
    x, sr = to_pcm(data)
    return write_wav(x, sr, out)


def cut_spoken_notes(x, sr, text):
    """Safety net: if the model still read anything before the script's first words, cut it off.
    Uses faster-whisper. Skipped quietly if it is not installed."""
    import tempfile
    import numpy as np
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return x
    norm = lambda w: re.sub(r"[^a-z]", "", w.lower())
    first = [norm(w) for w in text.split()[:3]]
    with tempfile.TemporaryDirectory() as td:
        tmp = os.path.join(td, "head.wav")
        write_wav(x[:int(sr * 40)], sr, tmp)  # the first 40 s is plenty
        segs, _ = WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(tmp, word_timestamps=True)
        words = [w for s in segs for w in s.words]
    for i in range(len(words) - 2):
        if [norm(words[i + k].word) for k in range(3)] == first:
            start = words[i].start
            if start < 0.6:
                return x  # nothing extra was read
            a, b, hop = int(max(0, start - 0.4) * sr), int(start * sr), int(sr * 0.01)
            env = [np.abs(x[j:j + hop].astype(np.int32)).mean() for j in range(a, b, hop)]
            print(f"  cut {start:.1f}s of spoken instructions", flush=True)
            return x[a + int(np.argmin(env)) * hop:]
    print("  WARNING: could not find the script's first words in the audio; listen to the start", flush=True)
    return x


def chunks(text, max_words):
    """Group whole paragraphs (blank-line separated) into pieces of at most ~max_words."""
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    out, cur = [], []
    for para in paras:
        if cur and len(" ".join(cur).split()) + len(para.split()) > max_words:
            out.append("\n\n".join(cur)); cur = []
        cur.append(para)
    if cur:
        out.append("\n\n".join(cur))
    return out


def tape(src, dst, k):
    """Play k times faster (pitch and speed both rise by k), then an optional tone filter."""
    import subprocess
    with wave.open(src) as w:
        sr = w.getframerate()
    chain = ["asetrate=%d,aresample=%d:resampler=soxr" % (round(sr * k), sr)]
    flt = (settings.load()["voice"].get("filter") or "").strip()
    chain += [flt] if flt else []
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", ",".join(chain), "-c:a", "pcm_s16le", dst],
                   check=True)


def long_read(key, text, voice, model, style, out, max_words, gap):
    """A whole script: one request per chunk, edges trimmed, joined with identical gaps."""
    import numpy as np
    parts, sr = [], SR
    pieces = chunks(text, max_words)
    cache = os.path.join(os.path.dirname(os.path.abspath(out)), "_chunks")
    os.makedirs(cache, exist_ok=True)
    for i, piece in enumerate(pieces, 1):
        # finished chunks are kept, so a run stopped by the daily limit resumes where it stopped (no wasted requests)
        h = hashlib.sha1(json.dumps([piece, voice, model, style]).encode()).hexdigest()[:12]
        cp = os.path.join(cache, f"{voice}_{h}.wav")
        if os.path.exists(cp):
            data, secs = open(cp, "rb").read(), 0
        else:
            data, _, secs = synth(key, piece, voice, model, style)
            x0, sr0 = to_pcm(data)
            write_wav(x0, sr0, cp)
            data = open(cp, "rb").read()
        x, sr = to_pcm(data)
        x = trim(cut_spoken_notes(x, sr, piece) if style else x, sr)
        n = len(piece.split())
        print(f"  chunk {i}/{len(pieces)}: {n:3d} words  {len(x) / sr:5.1f}s  {n / (len(x) / sr):4.2f} words/s  ({secs:.0f}s)",
              flush=True)
        parts += [x, np.zeros(int(sr * gap), dtype=np.int16)]
    return write_wav(np.concatenate(parts[:-1]), sr, out)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("src", nargs="?", help="script file (or omit with --text)")
    p.add_argument("out", nargs="?", help="out.wav, or a folder with --compare")
    p.add_argument("--text"); p.add_argument("--voice", default="Puck"); p.add_argument("--style", default="")
    p.add_argument("--model", default=DEFAULT_MODEL); p.add_argument("--list", action="store_true")
    p.add_argument("--compare", action="store_true"); p.add_argument("--voices", default=",".join(VOICES[:4]))
    p.add_argument("--chunk-words", type=int, default=0,
                   help="long scripts: one request per group of paragraphs up to this many words (e.g. 150)")
    p.add_argument("--gap", type=float, default=0.45, help="silence between chunks, seconds")
    p.add_argument("--tape", type=float, default=0,
                   help="also write <out>_x<k>.wav: sped up like a tape (pitch+speed by k)")
    a = p.parse_args()
    if a.text and a.src and not a.out:
        a.out, a.src = a.src, None
    key = settings.key("GEMINI_API_KEY") or settings.key("GOOGLE_API_KEY")
    if not key:
        sys.exit("No key. Add GEMINI_API_KEY=... to keys.env (get one at https://aistudio.google.com/apikey).")
    if a.list:
        print("\n".join(list_models(key)) or "(no TTS models visible to this key)")
        return
    text = a.text or open(a.src, encoding="utf-8").read().strip()
    words = len(text.split())
    voices = a.voices.split(",") if a.compare else [a.voice]
    for v in voices:
        out = os.path.join(a.out, f"gemini_{v}.wav") if a.compare else a.out
        if a.chunk_words:
            dur = long_read(key, text, v.strip(), a.model, a.style, out, a.chunk_words, a.gap)
            print(f"{v:10s} {dur:6.2f}s audio  {words / dur:4.2f} words/s  -> {out}")
        else:
            pcm, mime, secs = synth(key, text, v.strip(), a.model, a.style)
            x, sr = to_pcm(pcm)
            dur = write_wav(cut_spoken_notes(x, sr, text) if a.style else x, sr, out)
            print(f"{v:10s} {dur:6.2f}s audio  {words / dur:4.2f} words/s  took {secs:4.1f}s  {mime}  -> {out}")
        if a.tape:
            dst = os.path.splitext(out)[0] + f"_x{a.tape:g}.wav"
            tape(out, dst, a.tape)
            with wave.open(dst) as w:
                d2 = w.getnframes() / w.getframerate()
            print(f"{'':10s} {d2:6.2f}s audio  {words / d2:4.2f} words/s  tape x{a.tape:g} -> {dst}")


if __name__ == "__main__":
    main()
