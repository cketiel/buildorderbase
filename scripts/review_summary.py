"""Readable summary of a proposal, for the reviewer: what changed in each build order and help page.

Usage: python scripts/review_summary.py <base-ref> <head-ref>
Prints Markdown. It only reads files through git (git show), never runs anything from the proposal.
Only the Python standard library is used.
"""

import difflib
import re
import subprocess
import sys

STEP = re.compile(r"^\s*(\d+:\d\d)\s+\d+\s+\S+\s+(.+?)\s*$")
VARIATION = re.compile(r'^\[variation ([\d.]+) "([^"]*)" from (\d+)\]$')
MAX_LINES = 25


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8").stdout


def show(ref, path):
    out = subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, text=True, encoding="utf-8")
    return out.stdout if out.returncode == 0 else None


def parse(text):
    """Header pairs, main steps, and variations {id: (name, from, steps)} of a .bo text."""
    header, lines, variations = [], {"main": []}, {}
    section = None
    for raw in (text or "").splitlines()[1:]:
        line = raw.strip()
        if line.startswith("[") and line.endswith("]"):
            m = VARIATION.match(line)
            if m:
                section = m.group(1)
                variations[section] = (m.group(2), m.group(3))
                lines[section] = []
            else:
                section = "main" if line == "[steps]" else "other"
            continue
        if section is None:
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                header.append((k.strip(), v.strip()))
        elif section in lines:
            m = STEP.match(raw)
            if m:
                lines[section].append(f"{m.group(1)}  {m.group(2)}")
    return header, lines, variations


def step_diff(old, new):
    out = []
    for d in difflib.unified_diff(old, new, lineterm="", n=0):
        if d.startswith(("---", "+++", "@@")):
            continue
        out.append(d)
    if len(out) > MAX_LINES:
        out = out[:MAX_LINES] + [f"… {len(out) - MAX_LINES} more lines"]
    return out


def summarise_bo(path, old_text, new_text):
    md = []
    if old_text is None:
        _, lines, variations = parse(new_text)
        title = dict(parse(new_text)[0]).get("title", path)
        md.append(f"### New: {title} (`{path}`)")
        md.append(f"{len(lines['main'])} steps, {len(variations)} variations.")
        return md
    if new_text is None:
        md.append(f"### Removed: `{path}`")
        return md
    oh, ol, ov = parse(old_text)
    nh, nl, nv = parse(new_text)
    md.append(f"### {dict(nh).get('title', path)} (`{path}`)")
    removed = [p for p in oh if p not in nh]
    added = [p for p in nh if p not in oh]
    if removed or added:
        md.append("**Header**")
        md.append("```diff")
        md += [f"- {k} = {v}" for k, v in removed] + [f"+ {k} = {v}" for k, v in added]
        md.append("```")
    for line in sorted(set(ol) | set(nl), key=lambda s: (s != "main", s)):
        if line == "other":
            continue
        name = "Main line" if line == "main" else f"Variation {line}"
        if line not in ol:
            md.append(f"**{name} added**: \"{nv[line][0]}\", from step {nv[line][1]}, {len(nl[line])} steps.")
            continue
        if line not in nl:
            md.append(f"**{name} removed**: \"{ov[line][0]}\".")
            continue
        head = line != "main" and ov[line] != nv[line]
        diff = step_diff(ol[line], nl[line])
        if head:
            md.append(f"**{name}**: \"{ov[line][0]}\" from {ov[line][1]} → \"{nv[line][0]}\" from {nv[line][1]}")
        if diff:
            if not head:
                md.append(f"**{name}**")
            md += ["```diff", *diff, "```"]
    return md


def main(base, head):
    changed = git("diff", "--name-status", f"{base}...{head}").splitlines()
    md = ["## Summary of the proposal", ""]
    bo, help_pages, other = [], [], []
    for row in changed:
        status, *paths = row.split("\t")
        path = paths[-1]
        if path.endswith(".bo"):
            bo.append((status, path))
        elif path.startswith("help/"):
            help_pages.append(f"`{path}` ({ {'A': 'new', 'D': 'removed'}.get(status[0], 'changed') })")
        else:
            other.append(f"`{path}`")
    md.append(f"{len(bo)} build orders, {len(help_pages)} help pages, {len(other)} other files.")
    for status, path in bo:
        md.append("")
        md += summarise_bo(path, None if status.startswith("A") else show(base, path),
                           None if status.startswith("D") else show(head, path))
    if help_pages:
        md += ["", "### Help pages", *[f"- {h}" for h in help_pages]]
    if other:
        md += ["", "### Other files", *[f"- {o}" for o in other]]
    print("\n".join(md))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
