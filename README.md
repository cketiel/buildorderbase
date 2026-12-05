# Build Order Base

**English** · [Español](README.es.md) · [한국어](README.ko.md)

[![Check](https://github.com/cketiel/buildorderbase/actions/workflows/check.yml/badge.svg)](https://github.com/cketiel/buildorderbase/actions/workflows/check.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-blue.svg)](LICENSE)

The official database of build orders for StarCraft: Brood War and Remastered, made for
[Build Order Studio](https://github.com/cketiel/buildorderstudio). Every build order is a `.bo` text file, organised by
race and matchup, with its counters and a help page in English, Spanish and Korean.

> [!NOTE]
> 142 build orders cover the nine matchups, each with a help page in English and Spanish. Times are
> estimates worked out by `buildorderstudio --retime`; the Korean help is still to be written.

## Contents

| | |
| --- | --- |
| [`builds/`](builds/) | Build orders, `builds/<race>/<matchup>/<id>.bo` |
| [`units.txt`](units.txt) | Unit counters: which unit beats which |
| [`units-data.txt`](units-data.txt) | Game data of every unit: cost, time, size, damage and its type |
| [`STATS.md`](STATS.md) | Statistics: build orders per matchup, type, difficulty and era, and the help's progress per language |
| [`help/`](help/) | The help: glossary, notation, unit counters, matchups and one page per build order, in [English](help/en/), [Spanish](help/es/) and [Korean](help/ko/) |
| [`database.txt`](database.txt) | Manifest: version, date and number of build orders |
| [`docs/FORMAT.md`](docs/FORMAT.md) | The format of every file |

Each build order also says its difficulty and era (classic or modern), the maps where it is strong or weak, checkpoints (where you should be at each moment), what to scout to recognise the opponent's plan, its variations (a variation tree) and professional games where it was played.

## Using it

**In Build Order Studio**: **Database → Download the official database** downloads the latest release and
checks it; **Check for updates** says whether there is a newer one. Build Order Studio does not connect to the
internet unless you ask it to.

**By hand**: download `buildorderbase-<version>.zip` from
[Releases](https://github.com/cketiel/buildorderbase/releases) and open its folder in Build Order Studio, or
clone the repository. The files are plain text, readable in any editor.

Build orders you add in Build Order Studio go to your own local database, shown next to the official one and
marked as not official. Updates of the official database never touch them.

## Versions

Each release is named after its date (`2026.12.04`), the same as `version` in `database.txt`. What
changes in each one is in the [CHANGELOG](CHANGELOG.md).

## Contributing

Suggestions are welcome: use the issue form **Suggest a build order**, or **Suggest for the official
database** in Build Order Studio, which fills it in for you. Pull requests follow
[CONTRIBUTING.md](CONTRIBUTING.md). Every text is written in our own words, and every contribution is
published under CC BY 4.0.

## License

The build orders, unit counters and help are licensed under
[Creative Commons Attribution 4.0](LICENSE): free to use, share and adapt, crediting
"Build Order Base". The scripts are MIT.

StarCraft and Brood War are trademarks of Blizzard Entertainment, Inc. This project is not affiliated
with Blizzard Entertainment.
