"""Check src/videos.json and rebuild index.html. Run: python3 build.py"""
import base64, json, os, re, subprocess, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
TYPES = {"sleep", "lift", "sci", "me"}
TEXT = ("id", "type", "hook", "caption", "why")
errors = []

videos = json.load(open("src/videos.json", encoding="utf-8"))
ids = [v.get("id") for v in videos]
for n, v in enumerate(videos, 1):
    who = f"Video {n} ({v.get('id')})"
    for k in TEXT:
        if not isinstance(v.get(k), str) or not v[k].strip():
            errors.append(f"{who}: '{k}' is missing or empty")
    for k in ("script", "shots"):
        if not isinstance(v.get(k), list) or not v[k] or not all(isinstance(x, str) and x.strip() for x in v[k]):
            errors.append(f"{who}: '{k}' must be a list of lines")
    if v.get("type") not in TYPES:
        errors.append(f"{who}: 'type' must be one of {sorted(TYPES)}")
    if not re.fullmatch(r"[a-z0-9-]+", str(v.get("id"))):
        errors.append(f"{who}: 'id' may use only a-z, 0-9 and hyphens")
    if len(set(map(str, v.get("shots") or []))) != len(v.get("shots") or []):
        errors.append(f"{who}: two shots are the same")
    src = v.get("src")
    if src is not None and not (isinstance(src, list) and len(src) == 2 and str(src[1]).startswith("https://")):
        errors.append(f"{who}: 'src' must be [\"name\", \"https://link\"]")
if len(set(ids)) != len(ids):
    errors.append("Two videos have the same id")

old = subprocess.run(["git", "show", "origin/main:src/videos.json"], capture_output=True, text=True)
if old.returncode == 0:
    gone = {v["id"] for v in json.loads(old.stdout)} - set(ids)
    if gone and "--allow-removed" not in sys.argv:
        errors.append(f"These ids are gone: {sorted(gone)}. Put them back. Only if the person asked to remove "
                      "those videos, run: python3 build.py --allow-removed")
if errors:
    sys.exit("Not built. Fix these first:\n- " + "\n- ".join(errors))

data = [{**v, "script": "\n\n".join(v["script"])} for v in videos]
page = open("src/page.html", encoding="utf-8").read()
photo = base64.b64encode(open("src/photo.webp", "rb").read()).decode()
font = base64.b64encode(open("src/inter.woff2", "rb").read()).decode()
page = page.replace("url(INTER)", f"url(data:font/woff2;base64,{font})")
page = page.replace("url(HERO)", f"url(data:image/webp;base64,{photo})")
page = page.replace("VIDEOS_JSON", json.dumps(data, ensure_ascii=False, indent=1).replace("<", "\\u003c"))
open("index.html", "w", encoding="utf-8").write(page)
print(f"Built index.html with {len(videos)} videos")
