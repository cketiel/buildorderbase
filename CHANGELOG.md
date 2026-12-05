# Changelog

All notable changes to the database are documented in this file. Releases are named after their
date (`YYYY.MM.DD`), the same as `version` in database.txt.

## [Unreleased]

### Added

- The structure of the database: manifest, one folder per race and matchup, unit counters file.
- The format (docs/FORMAT.md) and the checks CI runs (scripts/check.py).
- The skeleton of the help in English, Spanish and Korean.
- Build order fields for difficulty, era, strong and weak maps, checkpoints, scouting, references to
  professional games and variations (`parent`).
- Unit game data (`units-data.txt`) and generated statistics (`STATS.md`, `scripts/stats.py`).
- Issue forms to suggest a build order and to report a correction.
