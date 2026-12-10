# Changelog

All notable changes to the database are documented in this file. Releases are named after their
date (`YYYY.MM.DD`), the same as `version` in database.txt.

## [Unreleased]

## [2026.12.10]

### Changed

- The opponent of a variation is now the id of its build order whenever the database has it
  (`id = zvp-9-pool`), not its steps written again: 52 variations in 38 build orders. Steps stay
  written only for lines no build order of the database covers.

### Fixed

- Every build order now follows the game's rules: no step comes before what it needs is finished
  (Protoss warp-in included), a building makes or researches one thing at a time, and Zerg steps
  wait for a larva. 118 build orders had steps too early; each one moved only by the frames it
  lacked (mostly 1–30 frames; a few research steps by up to a minute, waiting for their building).

## [2026.12.05]

First release.

### Changed

- The database is now **Build Order Base** (repository `cketiel/buildorderbase`): the manifest starts
  `BuildOrderBase database 1`, its id is `buildorderbase` and every build order has
  `source = BuildOrderBase`.
- Review automation: a bot summary of each proposal (`scripts/review_summary.py`), labels by matchup,
  kind and door, a weekly digest and optional Discord notices.

### Added

- The structure of the database: manifest, one folder per race and matchup, unit counters file.
- The format (docs/FORMAT.md) and the checks CI runs (scripts/check.py).
- The skeleton of the help in English, Spanish and Korean.
- Build order fields for difficulty, era, strong and weak maps, checkpoints, scouting, references to
  professional games and variations (`parent`).
- Unit game data (`units-data.txt`) and generated statistics (`STATS.md`, `scripts/stats.py`).
- Issue forms to suggest a build order and to report a correction.
- 142 build orders across the nine matchups (ZvT, ZvP, ZvZ, TvZ, TvP, TvT, PvZ, PvT, PvP), written
  from scratch with estimated times, counters, maps, variations and reference games.
- A help page for every build order in English and Spanish.
- Every build order signed by Build Order Studio as its first contributor, with a link to its repository.
- The `contributor` key, which credits the people who wrote or improved a build order; `check.py`
  checks its shape and rejects `[help]` sections, which belong in user files.
- A contributing guide for pull requests, in English and Spanish (CONTRIBUTING.es.md).
