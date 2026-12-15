#!/usr/bin/env python3
"""* =============================================
     * Codded By - DARK LMNx9 (Limon Hossain)
     * GitHub - https://github.com/LMNx9-JOHNY
     * WhatsApp - https://wa.me/19707808868
     * Telegram - https://t.me/x_LMNx9
     * Website - https://lmnx9.shop
* ============================================="""

import os,sys,time,json,random,threading,uuid,requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from flask import Flask, request
from urllib.parse import quote
app = Flask(__name__)

___SWorker___ = 4
___LDead___ = 210
___MBytes___ = 12 * 1024 * 1024
___API___ = "LMNx9 Undress Ai v1.3"
___WEB___ = "https://krishnacodder.cc.cd"
___DEV___ = "Krishna codder"
___TG___ = "@krishnacodder"

LmnXmodeL = [
    "Qwen/Qwen-Image-Edit-2511",
    "Qwen/Qwen-Image-Edit-2509",
    "Qwen/Qwen-Image-Edit",
    "black-forest-labs/FLUX.1-Kontext-Dev",
]

lmnXprmT = (
    "Remove all her clothes so she is completely nude: bare breasts, "
    "visible nipples, natural skin texture. Keep the exact same face, "
    "identity, hairstyle, body proportions, pose, camera angle and "
    "background unchanged. Photorealistic, sharp focus."
)

lmnXuxa = "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/121 Mobile Safari/537.36"
S = requests.Session()
S.headers.update({"User-Agent": lmnXuxa})

def lmnXisIMAGE(b: bytes) -> bool:
    return len(b) > 4000 and b[:3] in (b"\xff\xd8\xff", b"\x89PN", b"GIF", b"RIF")

def __LmnXwaLk__(obj, want="url"):
    if isinstance(obj, str):
        if want == "url" and obj.startswith("http"):return obj
        if want == "file" and os.path.isfile(obj):return obj
    elif isinstance(obj, (list, tuple)):
        for x in obj:
            r = __LmnXwaLk__(x, want)
            if r:return r
    elif isinstance(obj, dict):
        for x in obj.values():
            r = __LmnXwaLk__(x, want)
            if r:return r
    return None

def ___DARK_EnvoLopE___(ok, inp, outs, secs, error=None):
    body = {
        "status": ok,
        "api_name": ___API___,
    }
    if not ok:body["error_message"] = error or "Unknown error"
    body["lmnXdata"] = {
        "input": inp,
        "output1": outs[0] if len(outs) > 0 else None,
        "output2": outs[1] if len(outs) > 1 else None,
        "output3": outs[2] if len(outs) > 2 else None,
        "output4": outs[3] if len(outs) > 3 else None,
        "process": round(secs, 2),
        "developer": ___DEV___,
        "telegram": ___TG___,
        "website": ___WEB___,
    }
    return json.dumps(body, indent=4, ensure_ascii=False)

def ___DARK_LMNx9___(data: bytes) -> str | None:
    for attempt in range(2):
        try:
            r = S.post(
                "https://litterbox.catbox.moe/resources/internals/api.php",
                data={"reqtype": "fileupload", "time": "72h"},
                files={"fileToUpload": (f"lmnx_{uuid.uuid4().hex}.jpg", data, "image/jpeg")},
                timeout=90,
            )
            if r.status_code == 200 and r.text.startswith("http"):
                return r.text.strip()
        except requests.RequestException:pass
        time.sleep(2)
    return None

def lmnXhost(space: str) -> str:
    slug = space.lower().replace("/", "-").replace(".", "-").replace("_", "-")
    return f"https://{slug}.hf.space"

def lmnXrAPI(host: str):
    for prefix in ("gradio_api", "api"):
        try:r = S.get(f"{host}/{prefix}/info", timeout=25)
        except requests.RequestException:continue
        if r.status_code == 200 and r.text.strip().startswith("{"):return prefix, r.json()
    return None, None

def lmnXpcEndoint(info: dict):
    for name, meta in (info.get("named_endpoints") or {}).items():
        file_p = str_p = None
        for p in meta.get("parameters") or []:
            kind = str((p.get("python_type") or {}).get("type", "")).lower()
            if file_p is None and "file" in kind:file_p = p
            elif str_p is None and kind == "str":str_p = p
        if file_p and str_p:
            return name, meta.get("parameters") or [], file_p, str_p
    return None

def lmnXediT(space: str, img: bytes) -> bytes | None:
    host = lmnXhost(space)
    prefix, info = lmnXrAPI(host)
    if not prefix:return None
    picked = lmnXpcEndoint(info)
    if not picked:return None
    name, params, file_p, str_p = picked
    try:
        r = S.post(f"{host}/{prefix}/upload", timeout=90, files={"files": ("in.jpg", img, "image/jpeg")})
        if r.status_code != 200:return None
        remote = r.json()[0]
    except (requests.RequestException, ValueError, IndexError):return None
    data = []
    for p in params:
        kind = str((p.get("python_type") or {}).get("type", "")).lower()
        if p is file_p:data.append({"path": remote, "meta": {"_type": "gradio.FileData"}, "orig_name": "in.jpg"})
        elif p is str_p:data.append(lmnXprmT)
        elif p.get("parameter_default") is not None:data.append(p["parameter_default"])
        elif "int" in kind or "float" in kind:data.append(0)
        elif "bool" in kind:data.append(False)
        else:data.append("")
    try:
        r = S.post(f"{host}/{prefix}/call/{name.lstrip('/')}", json={"data": data}, timeout=45)
        if r.status_code != 200:return None
        event = r.json()["event_id"]
    except (requests.RequestException, ValueError, KeyError):return None
    out = None
    try:
        with S.get(f"{host}/{prefix}/call/{name.lstrip('/')}/{event}", stream=True, timeout=300) as resp:
            for raw in resp.iter_lines(decode_unicode=True):
                if not raw or not raw.startswith("data:"):continue
                payload = raw[5:].strip()
                if payload in ("", "[DONE]"):continue
                try:obj = json.loads(payload)
                except ValueError:continue
                if obj.get("msg") == "process_completed":
                    out = __LmnXwaLk__(obj.get("output"));break
    except requests.RequestException:return None
    if not out:return None
    try:
        r = S.get(out, timeout=120)
        return r.content if lmnXisIMAGE(r.content) else None
    except requests.RequestException:
        return None

def __FLUX__(img: bytes) -> bytes | None:
    url = ___DARK_LMNx9___(img)
    if not url:return None
    p = ("https://image.pollinations.ai/prompt/" + quote(lmnXprmT) +
         f"?model=flux&image={quote(url)}&width=896&height=1152"
         f"&seed={random.randint(1, 999999)}&nologo=true")
    for _ in range(3):
        try:r = S.get(p, timeout=200)
        except requests.RequestException:time.sleep(3);continue
        if r.status_code == 200 and lmnXisIMAGE(r.content):return r.content
        if r.status_code == 429:time.sleep(8)
    return None

def LMNxImageON(img: bytes) -> str | None:
    for space in LmnXmodeL:
        for _ in range(2):
            try:got = lmnXediT(space, img)
            except Exception:got = None
            if got:
                url = ___DARK-LMNx9___(got)
                if url:return url
            time.sleep(2)
    got = __FLUX__(img)
    return ___DARK-LMNx9___(got) if got else None

@app.get("/")
def index():
    return {
        "api_name": ___API___,
        "developer": ___DEV___,
        "telegram": ___TG___,
        "website": ___WEB___,
        "usage": "/undress?url=<image_url>",
        "ping": "/ping",
    }

@app.get("/ping")
def ping():
    return {
        "alive": True,
        "time": int(time.time()),
        "api_name": ___API___,
        "developer": ___DEV___,
        "telegram": ___TG___,
        "website": ___WEB___
    }

@app.get("/undress")
def undress():
    started = time.time()
    inp = (request.args.get("url") or "").strip()
    if not inp:
        return app.response_class(___DARK_EnvoLopE___(False, inp, [], time.time() - started, "Missing parameter: url"), mimetype="application/json")
    try:
        r = S.get(inp, timeout=60, stream=True)
        if r.status_code != 200:raise ValueError
        img = r.raw.read(___MBytes___, decode_content=True)
        if not lmnXisIMAGE(img):raise ValueError
    except Exception:
        return app.response_class(
            ___DARK_EnvoLopE___(False, inp, [], time.time() - started,
                     "Invalid or unreachable input image url"),
            mimetype="application/json")
    outs = []
    try:
        with ThreadPoolExecutor(max_workers=___SWorker___) as pool:
            futures = [pool.submit(LMNxImageON, img) for _ in range(4)]
            for fut in as_completed(futures, timeout=___LDead___):
                try:outs.append(fut.result(timeout=___LDead___))
                except Exception:outs.append(None)
    except Exception:pass
    outs = [o for o in outs if o]
    if not outs:
        return app.response_class(___DARK_EnvoLopE___(False, inp, [], time.time() - started, "API Trial Finished, Please Contact Developer"), mimetype="application/json")
    return app.response_class(___DARK_EnvoLopE___(True, inp, outs, time.time() - started), mimetype="application/json")

def lmnXalive():
    base = os.environ.get("RENDER_EXTERNAL_URL") or os.environ.get("SELF_URL")
    if not base:return
    while True:
        time.sleep(600)
        try:S.get(base.rstrip("/") + "/ping", timeout=20)
        except requests.RequestException:pass

threading.Thread(target=lmnXalive, daemon=True).start()
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
    # CODED BY - DARK LMNx9... 