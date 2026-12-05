"""Convierte las páginas de Liquipedia de la caché en borradores .bo.

Solo toma hechos: nombre, matchup, pasos con su suministro, counters y la URL
de la página (como `reference`). Las notas quedan vacías: se escriben luego
con nuestras propias palabras. Los tiempos (frames) son una estimación para
ordenar los pasos; hay que repasarlos en Build Order Studio.

Uso: python scripts/extract_liquipedia.py ZvP
"""
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "cache" / "liquipedia"
RACES = {"P": "Protoss", "T": "Terran", "Z": "Zerg"}
VS = {"Protoss": "P", "Terran": "T", "Zerg": "Z"}

# Nombres que usan las páginas → nombre del juego, y lo que ocupa cada uno.
ITEMS = {
    "drone": "Drone", "drones": "Drone", "overlord": "Overlord", "overlords": "Overlord",
    "spawning pool": "Spawning Pool", "pool": "Spawning Pool", "hatchery": "Hatchery", "hatch": "Hatchery",
    "extractor": "Extractor", "gas": "Extractor", "zergling": "Zergling", "zerglings": "Zergling", "lings": "Zergling",
    "lair": "Lair", "spire": "Spire", "hydralisk den": "Hydralisk Den", "den": "Hydralisk Den",
    "evolution chamber": "Evolution Chamber", "sunken colony": "Creep Colony", "creep colony": "Creep Colony",
    "metabolic boost": "Metabolic Boost", "zergling speed": "Metabolic Boost", "speed": "Metabolic Boost",
    "lurker aspect": "Lurker Aspect", "muscular augments": "Muscular Augments", "grooved spines": "Grooved Spines",
    "hydralisk speed upgrade": "Muscular Augments", "hydralisk speed": "Muscular Augments",
    "hydralisk range": "Grooved Spines", "hydralisk range upgrade": "Grooved Spines",
    "pneumatized carapace": "Pneumatized Carapace", "overlord speed": "Pneumatized Carapace",
    "scourge": "Scourge", "mutalisk": "Mutalisk", "mutalisks": "Mutalisk", "hydralisk": "Hydralisk",
}
BUILDINGS = {"Spawning Pool", "Hatchery", "Extractor", "Lair", "Spire", "Hydralisk Den", "Evolution Chamber", "Creep Colony"}
SUPPLY = {"Drone": 2, "Zergling": 2, "Hydralisk": 2, "Mutalisk": 4, "Scourge": 2}  # en medias unidades
STEP_FR = 290  # frames entre pasos: solo para ordenar


def clean(s):
    s = re.sub(r"\[\[(?:[^]|]*\|)?([^]]*)\]\]", r"\1", s)  # [[a|b]] → b
    s = re.sub(r"\((?:[^()]*see note[^()]*|[^()]*note[^()]*)\)", "", s, flags=re.I)
    return s.replace("—", "-").replace("–", "-").strip(" *")


def section(text, name):
    m = re.search(r"^==+\s*" + name + r"\s*==+\s*$(.*?)(?=^==[^=])", text + "\n==x==", re.M | re.S | re.I)
    return m.group(1) if m else ""


def items_in(desc):
    """(cantidad, item) de una descripción como '6 Zerglings and Natural Hatchery'."""
    out = []
    for part in re.split(r",| and |\+", desc):
        p = part.strip().lower()
        p = re.sub(r"@.*$", "", p)
        p = re.sub(r"\b(natural|research|morph|begin|start|production|at|3rd|base|main|expansion|second|trick)\b", "", p)
        n = 1
        m = re.match(r"\s*(?:x\s*)?(\d+)(?:\s*-\s*x?\d+)?\s*(?:x\s*)?(.*)", p)
        if m:
            n, p = int(m.group(1)), m.group(2)
        elif p.strip().startswith("two "):
            n, p = 2, p.strip()[4:]
        m = re.match(r"\s*(.*?)\s*\((\d+)\)", p)
        if m:
            p, n = m.group(1), int(m.group(2))
        p = re.sub(r"[^a-z ]", "", p).strip()
        if p in ITEMS:
            it = ITEMS[p]
            if it == "Zergling":
                n = max(1, n // 2)  # un huevo: dos zerglings
            out.append((n, it))
    return out


def parse(text):
    """Pasos (supply_at, item) y los descartados."""
    steps, dropped = [], []
    bo = section(text, "Build Order")
    for raw in bo.splitlines():
        if not raw.lstrip().startswith("*"):
            continue
        line = clean(raw)
        if "(optional)" in line.lower() or "trick" in line.lower():
            dropped.append(line)
            continue
        m = re.match(r"(\d+)(?:/\d+)?(?:th)?\s*(?:-\s*\d+)?\s*-?\s*(.*)", line)
        at = None
        if m and not line.startswith("@"):
            at, desc = int(m.group(1)), m.group(2)
        elif line.startswith("@"):
            desc = line.split("-", 1)[1] if "-" in line else ""
        else:
            desc = line
        got = items_in(desc)
        if not got:
            dropped.append(line)
            continue
        for n, it in got:
            steps.append((at, it, n))
    return steps, dropped


def simulate(steps):
    """Rellena los Drones implícitos y estima frames y suministro."""
    out = []
    sup, cap, frame = 8, 18, 0  # 4 drones (x2) y 9 de tope (x2)
    for at, it, n in steps:
        if at is not None:
            while sup // 2 < at:
                frame += STEP_FR
                sup += 2
                out.append((frame, sup, cap, "Drone"))
        for _ in range(n):
            frame += STEP_FR // 2 if out else 0
            if it in BUILDINGS:
                sup -= 2
            sup += SUPPLY.get(it, 0)
            if it == "Overlord":
                cap += 16
            elif it == "Hatchery":
                cap += 2
            out.append((frame, sup, cap, it))
    return out


def link_id(link, mine):
    m = re.match(r"\s*(.*?)\s*\(vs\.?\s*(\w+)\)", link)
    if not m:
        return None
    other = {"Protoss": "p", "Terran": "t", "Zerg": "z"}.get(m.group(2))
    who = mine if other is None else None
    return (m.group(1), m.group(2))


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def counters(text, me, them):
    """Ids de las builds que esta página dice que contrarresta (hard y soft)."""
    sec = section(text, "Counter To")
    hard = re.search(r"Hard Counters?\s*===(.*?)(?:===|$)", sec, re.S)
    soft = re.search(r"Soft Counters?\s*===(.*?)(?:===|$)", sec, re.S)
    def ids(block):
        out = []
        for name, vs in re.findall(r"\[\[([^]|(]+?)\s*\(vs\.?\s*(\w+)\)", block or ""):
            if vs == me:
                out.append(f"{them[0].lower()}v{me[0].lower()}-{slug(name)}")
        return out
    return ids(hard and hard.group(1)), ids(soft and soft.group(1))


def clock(fr):
    s = round(fr * 42 / 1000)
    return f"{s // 60}:{s % 60:02d}"


def write(title, text, mu, me, them):
    name = re.sub(r"\s*\(vs\.?.*\)$", "", title)
    bid = f"{mu.lower()}-{slug(name)}"
    steps, dropped = parse(text)
    if not steps:
        return bid, None, dropped
    hard, soft = counters(text, me, them)
    url = "https://liquipedia.net/starcraft/" + urllib.parse.quote(title.replace(" ", "_"))
    lines = ["BuildOrderStudio build-order 1", "origin = scratch", f"id = {bid}", f"title = {name}", f"race = {me}",
             f"matchup = {mu}", "type = balanced", "difficulty = intermediate", "era = both"]
    lines += [f"counters = {c}" for c in hard] + [f"counters-soft = {c}" for c in soft]
    lines += [f"reference = {url} | Liquipedia", "source = BuildOrderBase", "", "[steps]", "# time  frame  supply  item  | note"]
    for fr, sup, cap, it in simulate(steps):
        s = f"{sup // 2}{'.5' if sup % 2 else ''}/{cap // 2}"
        lines.append(f"{clock(fr):<7} {fr:<6} {s:<7} {it}")
    path = ROOT / "builds" / me.lower() / mu.lower() / f"{bid}.bo"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return bid, path, dropped


def main():
    mu = (sys.argv[1] if len(sys.argv) > 1 else "ZvP").upper().replace("V", "v")
    me, them = RACES[mu[0]], RACES[mu[2]]
    for f in sorted(CACHE.glob(f"*(vs. {them}).wiki")):
        bid, path, dropped = write(f.stem, f.read_text(encoding="utf-8"), mu, me, them)
        print(("OK   " if path else "VACÍA") + f" {bid}  ({len(dropped)} líneas sin usar)")


if __name__ == "__main__":
    main()
