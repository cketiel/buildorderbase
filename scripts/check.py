"""Checks the database: manifest, file layout, required keys and links.

Usage: python scripts/check.py [root]. Exits with 1 if anything is wrong.
The rules are in docs/FORMAT.md. Only the Python standard library is used.
"""

import pathlib
import re
import sys

from stats import render as render_stats

RACES = {"protoss": "P", "terran": "T", "zerg": "Z"}
MATCHUPS = {r: [f"{c}v{o}" for o in "ptz"] for r, c in (("protoss", "p"), ("terran", "t"), ("zerg", "z"))}
TYPES = {"cheese", "aggressive", "all-in", "balanced", "economic", "defensive"}
ORIGINS = {"scratch", "edited"}
ROLES = {"project", "maintainer", "reviewer", "contributor"}
DOORS = {"github", "app", "file", "key"}
DIFFICULTIES = {"beginner", "intermediate", "advanced"}
ERAS = {"classic", "modern", "both"}
TIMED = re.compile(r"^\d+:[0-5]\d \| \S")
CONTRIBUTOR = re.compile(r"^[^|]*\S[^|]* \| [^|]+ \| \d{4}-\d{2}-\d{2}( \| https://\S+)?$")
ID = re.compile(r"^[a-z]v[a-z](-[a-z0-9]+)+$")


def header(path):
    """Header keys of a file (before its first [section]) as a list of pairs."""
    lines = path.read_text(encoding="utf-8").splitlines()
    pairs = []
    for line in lines[1:]:
        line = line.strip()
        if line.startswith("["):
            break
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        pairs.append((k.strip(), v.strip()))
    return (lines[0].strip() if lines else ""), pairs


def main(root):
    errors = []
    err = errors.append

    first, manifest = header(root / "database.txt")
    if not first.startswith("BuildOrderBase database "):
        err("database.txt: the first line must be 'BuildOrderBase database 1'")
    manifest = dict(manifest)
    if manifest.get("license") != "CC-BY-4.0":
        err("database.txt: license must be CC-BY-4.0")
    version, updated = manifest.get("version", ""), manifest.get("updated", "")
    if version != "0.0.0" and version.replace(".", "-") != updated:
        err("database.txt: version (YYYY.MM.DD) and updated (YYYY-MM-DD) must be the same date")

    files = sorted((root / "builds").rglob("*.bo"))
    if str(len(files)) != manifest.get("build-orders"):
        err(f"database.txt: build-orders = {manifest.get('build-orders')}, but there are {len(files)} files")

    credited = set()
    register = root / "CONTRIBUTORS.txt"
    if not register.exists():
        err("CONTRIBUTORS.txt is missing")
    else:
        for n, line in enumerate(register.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip() or line.startswith("#"):
                continue
            parts = [x.strip() for x in line.split("|")]
            if len(parts) != 5 or not all(parts):
                err(f"CONTRIBUTORS.txt:{n}: must look like 'login | credit name | role | since | door'")
                continue
            if parts[2] not in ROLES:
                err(f"CONTRIBUTORS.txt:{n}: role must be one of {', '.join(sorted(ROLES))}")
            if parts[4] not in DOORS:
                err(f"CONTRIBUTORS.txt:{n}: door must be one of {', '.join(sorted(DOORS))}")
            credited.add(parts[1])

    ids, links = {}, []
    for path in files:
        rel = path.relative_to(root).as_posix()
        parts = path.relative_to(root / "builds").parts
        first, pairs = header(path)
        keys = {}
        for k, v in pairs:
            keys.setdefault(k, []).append(v)
        one = lambda k: (keys.get(k) or [""])[0]
        if not first.startswith("BuildOrderStudio build-order "):
            err(f"{rel}: not a build order")
            continue
        if len(parts) != 3 or parts[0] not in RACES or parts[1] not in MATCHUPS[parts[0]]:
            err(f"{rel}: must be under builds/<race>/<matchup>/")
            continue
        race, matchup = parts[0], parts[1]
        for k in ("id", "title", "race", "matchup", "origin", "source", "type", "difficulty", "era"):
            if not one(k):
                err(f"{rel}: '{k}' is missing")
        bo_id = one("id")
        if bo_id and not ID.match(bo_id):
            err(f"{rel}: id '{bo_id}' must look like zvt-2-hatch-muta")
        if bo_id and path.stem != bo_id:
            err(f"{rel}: the file must be named {bo_id}.bo")
        if bo_id and not bo_id.startswith(matchup + "-"):
            err(f"{rel}: the id must start with '{matchup}-'")
        if one("race").lower() != race:
            err(f"{rel}: race '{one('race')}' does not match the folder")
        if one("matchup").lower() != matchup:
            err(f"{rel}: matchup '{one('matchup')}' does not match the folder")
        if one("source") != "BuildOrderBase":
            err(f"{rel}: source must be BuildOrderBase")
        if one("type") and one("type") not in TYPES:
            err(f"{rel}: type must be one of {', '.join(sorted(TYPES))}")
        if one("origin") and one("origin") not in ORIGINS:
            err(f"{rel}: origin must be scratch or edited")
        if one("difficulty") and one("difficulty") not in DIFFICULTIES:
            err(f"{rel}: difficulty must be beginner, intermediate or advanced")
        if one("era") and one("era") not in ERAS:
            err(f"{rel}: era must be classic, modern or both")
        for k in ("checkpoint", "scout"):
            for v in keys.get(k, []):
                if not TIMED.match(v):
                    err(f"{rel}: {k} = {v} must look like '3:30 | text'")
        for v in keys.get("contributor", []):
            if not CONTRIBUTOR.match(v):
                err(f"{rel}: contributor = {v} must look like 'name | what | YYYY-MM-DD' or '… | https://link'")
            elif credited and v.split("|")[0].strip() not in credited:
                err(f"{rel}: contributor {v.split('|')[0].strip()} is not in CONTRIBUTORS.txt")
        if re.search(r"^\s*\[help[ \]]", path.read_text(encoding="utf-8"), re.M):
            err(f"{rel}: [help] sections are not used in the database: the help goes in help/<lang>/builds/")
        for v in keys.get("reference", []):
            if not v.startswith("https://") or " | " not in v:
                err(f"{rel}: reference = {v} must look like 'https://… | description'")
        if bo_id in ids:
            err(f"{rel}: id '{bo_id}' is already used by {ids[bo_id]}")
        ids[bo_id] = rel
        for k in ("counters", "counters-soft", "parent"):
            links += [(rel, k, v) for v in keys.get(k, [])]

    for rel, k, target in links:
        if target not in ids:
            err(f"{rel}: {k} = {target}, but no build order has that id")

    stats = root / "STATS.md"
    if not stats.exists() or stats.read_text(encoding="utf-8") != render_stats(root):
        err("STATS.md is not up to date: run python scripts/stats.py")

    for e in errors:
        print(f"error: {e}")
    print(f"{len(files)} build orders, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")))
