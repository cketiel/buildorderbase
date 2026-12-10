# Format of the database

Version 1. Every file is UTF-8 text with LF line endings.

## Layout

```text
buildorderbase/
├── database.txt                     manifest
├── builds/<race>/<matchup>/<id>.bo  one build order per file
├── units.txt                        unit counters
├── help/<language>/                 the help: en (default), es, ko
└── scripts/check.py                 the checks CI runs
```

- `<race>` is `protoss`, `terran` or `zerg`; `<matchup>` is `pvp`, `pvt`, `pvz`, `tvp`, `tvt`, `tvz`,
  `zvp`, `zvt` or `zvz`. A build order that works against any race goes in each matchup it is meant for.
- The file name is the build order's `id` followed by `.bo`.

## `database.txt`

```text
BuildOrderBase database 1
id = buildorderbase
title = Build Order Base
version = 2026.12.04
updated = 2026-12-04
build-orders = 0
license = CC-BY-4.0
homepage = https://github.com/cketiel/buildorderbase
```

| Key | Meaning |
| --- | --- |
| `version` | Release of the content: the date it was published, `YYYY.MM.DD` (`0.0.0` before the first one). |
| `updated` | The same date, `YYYY-MM-DD`. |
| `build-orders` | Number of `.bo` files under `builds/`. CI checks it. |

Build Order Studio refuses a database whose first line has a newer version number than it understands.

## Build orders (`.bo`)

The `.bo` format of Build Order Studio ([FILE-FORMATS.md](https://github.com/cketiel/buildorderstudio/blob/main/docs/FILE-FORMATS.md)),
with these header keys on top of the usual ones (`title`, `race`, `matchup`, `tags`, `notes`):

| Key | Required | Meaning |
| --- | --- | --- |
| `origin` | yes | `scratch` for a build order written step by step, `edited` for one taken from a replay and corrected. |
| `id` | yes | Stable id, `<matchup>-<name>` in lower case with hyphens: `zvt-2-hatch-muta`. Never reused or renamed. |
| `source` | yes | Always `BuildOrderBase`. |
| `type` | yes | `cheese`, `aggressive`, `all-in`, `balanced`, `economic` or `defensive`. |
| `alias` | no | Another name the build order is known by, one per line: `alias = 투해처리 뮤탈`. |
| `counters` | no | Id of a build order this one beats clearly, one per line. |
| `counters-soft` | no | Id of a build order this one has the edge against. |
| `parent` | no | Id of the build order this one is a variation of. The `parent` links make the variation tree. |
| `difficulty` | yes | `beginner`, `intermediate` or `advanced`. |
| `era` | yes | `classic` (played before Remastered, 2017), `modern` (the current meta) or `both`. |
| `map-strong` | no | A map where the build order is strong, one per line: `map-strong = Fighting Spirit`. |
| `map-weak` | no | A map where it is weak, one per line. |
| `checkpoint` | no | Where the player should be at a moment: `checkpoint = 3:30 \| 2 Gateway, Cybernetics Core, 18 Probes`. One per line, in time order. |
| `scout` | no | What to look for and when, to recognise the opponent's plan: `scout = 1:40 \| Pool started before the Hatchery: 9 Pool`. One per line. |
| `reference` | no | A professional game where it was played: `reference = <url> \| ASL S17 Ro8, Flash vs Soulkey, game 2`. One per line. |
| `contributor` | no | Someone credited on the build order: `contributor = Flash \| timings of variation 2 \| 2026-12-05 \| https://…` (name, what they did, date, and an optional link to a profile or site). One per line, the original author first. |
| `help` | no | Name of its help page in `help/<language>/builds/`, without `.md`; by default the id. |
| `timing` | no | `estimated` when the step times were worked out from the game's costs and build times and not taken from a game; they keep the steps in order but are not exact. Left out when the times come from a replay. |

Counter links are written on one side only, on the build order that wins. Build Order Studio works out the
reverse ("countered by").

```text
BuildOrderStudio build-order 1
origin = scratch
id = zvp-9-pool
title = 9 Pool
race = Zerg
matchup = ZvP
type = aggressive
alias = 9풀
difficulty = beginner
era = both
counters = pvz-14-nexus
checkpoint = 2:00 | 6 Zerglings on the way
scout = 1:00 | Natural Nexus first: go
source = BuildOrderBase
tags = early pool, zerglings

[steps]
# time  frame  supply  item  | note
0:00    0      4/9     Drone
…
```

### Anchors and variations

A step can wait for something, written after its item: `@done(Spawning Pool)`, `@pct(50 Lair)`,
`@gas(100)`, `@min(300)`. With them, `buildorderstudio --retime <files>` works out the frames of every line.

The answers to what the opponent does go in variations, not in notes:

```text
[variation 1 "vs 9 Pool" from 6]
trigger = 1:45 | Spawning Pool started before 10 supply
2:10    3100   10/17   Sunken Colony @done(Creep Colony)

[variation-opponent 1]
1:05    1560   9/9     Spawning Pool
```

- Ids are numbered like chapters: `1`, `2`… branch off the main line, `1.1` off variation 1.
- `from` is the step (counted from 1) of that line where the variation takes over.
- `trigger` is what is seen of the opponent: an optional time, `|`, and the text.
- `[variation-opponent <id>]` says what the opponent does in that line. When that build order is in the
  database, write only its id (`id = zvp-9-pool`): the viewer reads it, so it is written once. Write
  the opponent's steps only when no build order of the database is that line.
- The `parent` key still links separate build orders; variations stay inside one file.

Step notes and the `notes` key are written in our own words (see CONTRIBUTING.md).

Build Order Studio also reads `[help <lang>]` sections, the help inside a user's own `.bo`. They are not used
here: the help of the database lives in `help/` (below), and `check.py` rejects them.

## `units.txt`

```text
Build Order Studio units 1
# winner > loser | note
Vulture > Zealot | open ground, kiting
```

One relation per line. Unit names are the English names Build Order Studio uses.

## `units-data.txt`

Game data of every unit, the facts the computed counters come from: one line per unit, columns
separated by `|`.

```text
Build Order Studio unit-data 1
# unit | race | minerals | gas | supply | time (s) | size | hp | shields | armor | ground damage | ground type | air damage | air type | range | flags
Zealot | Protoss | 100 | 0 | 2 | 25 | small | 100 | 60 | 1 | 8x2 | normal | - | - | 1 | ground
```

Sizes are `small`, `medium` and `large`; damage types `normal`, `explosive` and `concussive`. Times are
in seconds of Fastest speed.

## `STATS.md`

Generated by `python scripts/stats.py`, never edited by hand: build orders per matchup, type,
difficulty and era, and how much of the help each language has. CI checks it is up to date.

## Help

`help/<language>/` holds the same files in every language, with the English one as reference:

| File | Contents |
| --- | --- |
| `README.md` | Index of the help |
| `glossary.md` | Terms and abbreviations |
| `notation.md` | How a build order is written and read |
| `unit-counters.md` | Damage types, unit sizes and what beats what |
| `matchups/<matchup>.md` | Overview of a matchup: its plans and the main build orders |
| `builds/<id>.md` | One page per build order |

A help page that is not translated yet is simply missing; Build Order Studio then shows the English one.
