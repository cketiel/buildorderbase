"""Descarga páginas de build orders de Liquipedia (StarCraft) a una caché local.

Respeta las normas de la API de Liquipedia: una petición cada 2 s como mínimo,
gzip y un User-Agent con contacto. Solo se usan hechos (nombres, pasos,
suministro, counters y la URL de la página); nunca se copia el texto, que es
CC-BY-SA 3.0.

Uso: python scripts/fetch_liquipedia.py ZvP   (o «all» para todas las razas)
"""
import gzip
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://liquipedia.net/starcraft/api.php"
UA = "Build Order Studio-buildorderbase/0.1 (https://github.com/cketiel/buildorderbase)"
CACHE = Path(__file__).resolve().parent.parent / "cache" / "liquipedia"
GAP = 2.1
RACES = {"P": "Protoss", "T": "Terran", "Z": "Zerg"}
_last = 0.0


def api(params):
    global _last
    wait = _last + GAP - time.time()
    if wait > 0:
        time.sleep(wait)
    url = API + "?" + urllib.parse.urlencode({**params, "format": "json"})
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            data = gzip.decompress(data)
    _last = time.time()
    return json.loads(data)


def titles(race):
    out, cont = [], {}
    while True:
        j = api({"action": "query", "list": "categorymembers", "cmtitle": f"Category:{race} Build Orders",
                 "cmlimit": "500", "cmnamespace": "0", **cont})
        out += [m["title"] for m in j["query"]["categorymembers"]]
        if "continue" not in j:
            return out
        cont = j["continue"]


def cache_name(title):
    return CACHE / (title.replace("/", "_").replace(":", "_") + ".wiki")


def fetch(title, force=False):
    path = cache_name(title)
    if path.exists() and not force:
        return path.read_text(encoding="utf-8")
    j = api({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main", "titles": title})
    page = next(iter(j["query"]["pages"].values()))
    text = page["revisions"][0]["slots"]["main"]["*"]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return text


def main():
    if len(sys.argv) > 1 and sys.argv[1].lower() == "all":
        everything = sorted({t for r in RACES.values() for t in titles(r)})
        print(f"{len(everything)} páginas en total")
        for t in everything:
            cached = cache_name(t).exists()
            fetch(t)
            print(("  (caché) " if cached else "  ") + t, flush=True)
        return
    mu = (sys.argv[1] if len(sys.argv) > 1 else "ZvP").upper().replace("V", "v")
    me, them = RACES[mu[0]], RACES[mu[2]]
    wanted = [t for t in titles(me) if t.endswith(f"(vs. {them})")]
    print(f"{len(wanted)} páginas {mu}")
    for t in wanted:
        cached = cache_name(t).exists()
        fetch(t)
        print(("  (caché) " if cached else "  ") + t)


if __name__ == "__main__":
    main()
