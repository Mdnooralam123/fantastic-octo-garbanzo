"""
Sorry App - Flask + Gemini TTS (Odia, live). Sab settings: settings.py
Run (Termux/laptop):  pip install flask && python app.py   ->  http://localhost:5000/studio
Vercel:               folder deploy karo (GEMINI_API_KEY env ya settings.py me)
"""
import os, re, json, base64, struct, time, hashlib, tempfile, urllib.request
from pathlib import Path
from flask import Flask, Response, request

import settings as S

HERE = Path(__file__).parent
app = Flask(__name__)
API = "https://generativelanguage.googleapis.com/v1beta"
VOICE_NAMES = [v[0] for v in S.VOICES]


def _js(o):
    return json.dumps(o, ensure_ascii=False).replace("</", "<\\/")


def _key():
    return (S.GEMINI_API_KEY or os.environ.get("GEMINI_API_KEY", "")).strip()


def _pw():
    return os.environ.get("STUDIO_PASSWORD") or S.STUDIO_PASSWORD


# ------------------------- permanent save (voice + model) -------------------------
def _kv():
    url = S.KV_URL or os.environ.get("KV_REST_API_URL") or os.environ.get("UPSTASH_REDIS_REST_URL") or ""
    tok = S.KV_TOKEN or os.environ.get("KV_REST_API_TOKEN") or os.environ.get("UPSTASH_REDIS_REST_TOKEN") or ""
    return (url.rstrip("/"), tok) if url and tok else None


def _kv_cmd(cmd):
    url, tok = _kv()
    req = urllib.request.Request(url, data=json.dumps(cmd).encode(),
                                 headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=8) as r:
        return json.load(r).get("result")


SAVE_FILE = Path(S.SAVE_FILE) if S.SAVE_FILE else HERE / "saved.json"
_sv = {"t": 0, "d": {}}


def load_saved():
    if time.time() - _sv["t"] < 3:
        return _sv["d"]
    d = {}
    try:
        if _kv():
            raw = _kv_cmd(["GET", "sorry_settings"])
            d = json.loads(raw) if raw else {}
        elif SAVE_FILE.exists():
            d = json.loads(SAVE_FILE.read_text("utf-8"))
    except Exception:
        d = {}
    _sv.update(t=time.time(), d=d)
    return d


def save_saved(d):
    if _kv():
        _kv_cmd(["SET", "sorry_settings", json.dumps(d)])
        where = "kv"
    else:
        SAVE_FILE.write_text(json.dumps(d), "utf-8")
        where = "file"
    _sv.update(t=time.time(), d=d)
    return where


def effective():
    sv = load_saved()
    voice = sv.get("voice") if sv.get("voice") in VOICE_NAMES else S.TTS_VOICE
    model = sv.get("model") if sv.get("model") in ["auto"] + S.TTS_MODELS else S.TTS_MODEL
    return voice, model


# ------------------------- texts that may be spoken -------------------------
def _voice_map():
    m = {"thanks": S.THANKS_OD, "preview": S.PREVIEW_OD}
    for i, t in enumerate(S.STEP_VOICE):
        if t:
            m[f"step{i}"] = t
    for i, s in enumerate(S.SHAYARI):
        m[f"sh{i}"] = s["od"].replace("\n", " । ")
    return m


VTXT = _voice_map()   # sirf yehi lines bol sakti hain (key ka galat use nahi ho sakta)


def ver(model):
    return hashlib.md5(json.dumps([VTXT, S.TTS_STYLE, S.TTS_STYLE_LEGACY, model, S.PAUSE_TAGS], ensure_ascii=False).encode()).hexdigest()[:8]


# ------------------------- Gemini calls -------------------------
def _wav(pcm, rate=24000):
    return (b"RIFF" + struct.pack("<I", 36 + len(pcm)) + b"WAVEfmt " +
            struct.pack("<IHHIIHH", 16, 1, 1, rate, rate * 2, 2, 16) + b"data" + struct.pack("<I", len(pcm)) + pcm)


def _to_wav(raw, mime=""):
    if raw[:4] == b"RIFF":
        return raw
    m = re.search(r"rate=(\d+)", mime or "")
    return _wav(raw, int(m.group(1)) if m else 24000)


def _find(o, out):
    """JSON me audio blocks dhoondo (3.8 interactions: type=audio | purane: inlineData)."""
    if isinstance(o, dict):
        if o.get("type") == "audio" and isinstance(o.get("data"), str):
            out.append((o["data"], o.get("mime_type") or o.get("mimeType") or ""))
        if isinstance(o.get("inlineData"), dict) and isinstance(o["inlineData"].get("data"), str):
            out.append((o["inlineData"]["data"], o["inlineData"].get("mimeType", "")))
        for v in o.values():
            _find(v, out)
    elif isinstance(o, list):
        for v in o:
            _find(v, out)


def _post(url, body, timeout=50):
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "x-goog-api-key": _key()})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def gen(model, text, voice):
    if model.startswith("gemini-3.8"):
        t = text.replace("। ", "। <short pause> ") if S.PAUSE_TAGS else text
        body = {
            "model": model,
            "input": [{"type": "user_input", "content": [{"type": "text", "text": t,
                       "annotations": [{"type": "speech_metadata", "style": S.TTS_STYLE}]}]}],
            "response_format": {"type": "audio"},
            "generation_config": {"speech_config": [{"voice": voice}]},
        }
        data = _post(f"{API}/interactions", body)
    else:
        body = {
            "contents": [{"parts": [{"text": f"{S.TTS_STYLE_LEGACY}: {text}"}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}},
        }
        data = _post(f"{API}/models/{model}:generateContent", body)
    out = []
    _find(data, out)
    if not out:
        raise RuntimeError("audio nahi mila")
    b64, mime = out[-1]
    return _to_wav(base64.b64decode(b64), mime)


def chain(pref):
    first = [pref] if pref != "auto" else []
    return first + [m for m in S.TTS_MODELS if m != pref]


_mem = {}


def synth(vid, voice, pref):
    ck = f"{vid}|{voice}|{ver(pref)}"
    if ck in _mem:
        return _mem[ck]
    disk = Path(tempfile.gettempdir()) / ("sorry_" + hashlib.md5(ck.encode()).hexdigest() + ".wav")
    try:
        if disk.exists():
            _mem[ck] = (disk.read_bytes(), "cache")
            return _mem[ck]
    except Exception:
        pass
    err = "koi model nahi chala"
    for model in chain(pref):
        try:
            audio = gen(model, VTXT[vid], voice)
            _mem[ck] = (audio, model)
            try:
                disk.write_bytes(audio)
            except Exception:
                pass
            return _mem[ck]
        except Exception as e:
            err = f"{model}: {str(e)[:120]}"
    raise RuntimeError(err)


# ------------------------- routes -------------------------
def public_cfg():
    voice, model = effective()
    return {"her_name": S.HER_NAME, "your_name": S.YOUR_NAME, "whatsapp": S.WHATSAPP, "ps": S.PS,
            "apology_hi": S.APOLOGY_HI, "apology_od": S.APOLOGY_OD, "step_voice": S.STEP_VOICE,
            "thanks_voice": S.THANKS_OD, "mistakes": S.MISTAKES, "stats": S.STATS, "promises": S.PROMISES,
            "shayari": S.SHAYARI, "voices": S.VOICES, "tts_voice": voice, "tts_ver": ver(model)}


def _read(name):
    return (HERE / name).read_text(encoding="utf-8")


@app.get("/")
def home():
    return Response(_read("page.html").replace("__CONFIG__", _js(public_cfg())), mimetype="text/html")


@app.get("/studio")
def studio():
    voice, model = effective()
    html = (_read("studio.html").replace("__VOICES__", _js(S.VOICES)).replace("__MODELS__", _js(S.TTS_MODELS))
            .replace("__CUR__", _js({"voice": voice, "model": model, "store": "kv" if _kv() else "file"})))
    return Response(html, mimetype="text/html")


@app.get("/health")
def health():
    voice, model = effective()
    return {"ok": True, "gemini_key": bool(_key()), "voice": voice, "model": model, "chain": chain(model),
            "store": "kv" if _kv() else "file"}


@app.get("/api/tts")
def tts():
    vid, voice = request.args.get("id"), request.args.get("voice")
    if voice not in VOICE_NAMES:
        voice = effective()[0]
    if not _key() or vid not in VTXT:
        return Response(json.dumps({"error": "unavailable"}), 503, mimetype="application/json", headers={"Cache-Control": "no-store"})
    try:
        audio, used = synth(vid, voice, effective()[1])
    except Exception as e:
        return Response(json.dumps({"error": str(e)[:200]}), 502, mimetype="application/json", headers={"Cache-Control": "no-store"})
    return Response(audio, mimetype="audio/wav", headers={
        "Cache-Control": "public, max-age=31536000, s-maxage=31536000, immutable", "X-TTS-Model": used})


def _auth():
    b = request.get_json(silent=True) or {}
    return b if b.get("password") == _pw() else None


@app.post("/api/save")
def save():
    b = _auth()
    if b is None:
        return {"ok": False, "error": "password galat"}, 403
    d = dict(load_saved())
    if b.get("voice") in VOICE_NAMES:
        d["voice"] = b["voice"]
    if b.get("model") in ["auto"] + S.TTS_MODELS:
        d["model"] = b["model"]
    try:
        where = save_saved(d)
    except Exception as e:
        return {"ok": False, "error": "Yahan file save nahi ho sakti (Vercel read-only). Upstash/KV jodo, ya settings.py me TTS_VOICE badlo. " + str(e)[:80]}, 501
    return {"ok": True, "where": where, "voice": d.get("voice"), "model": d.get("model")}


@app.post("/api/model-test")
def model_test():
    b = _auth()
    if b is None:
        return {"ok": False, "error": "password galat"}, 403
    model = b.get("model")
    voice = b.get("voice") if b.get("voice") in VOICE_NAMES else effective()[0]
    if model not in S.TTS_MODELS or not _key():
        return {"ok": False, "error": "model/key nahi"}, 400
    t0 = time.time()
    try:
        audio = gen(model, S.PREVIEW_OD, voice)
        return {"ok": True, "ms": int((time.time() - t0) * 1000), "bytes": len(audio)}
    except Exception as e:
        return {"ok": False, "ms": int((time.time() - t0) * 1000), "error": str(e)[:160]}


@app.errorhandler(404)
def not_found(e):
    # galat ya purana link khola to bhi sorry page dikhao (API ko chhodke)
    if request.method == "GET" and not request.path.startswith("/api/"):
        return home()
    return {"error": "not found"}, 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
