# Contributing

Thank you for helping. There are two ways to contribute:

1. **Suggest a build order or a correction** with an issue form. No knowledge of git is needed, and
   BuildBase's **Suggest for the official database** fills in the form for you.
2. **Send a pull request** with the `.bo` file, following [docs/FORMAT.md](docs/FORMAT.md).

## Rules

- **One build order per file**, at `builds/<race>/<matchup>/<id>.bo`, and `build-orders` in
  `database.txt` updated.
- **Own words only.** Notes and help are written for this database. Do not copy text from wikis,
  forums, guides or videos, even translated. Facts (the steps, the timings, what beats what) are welcome
  from anywhere; the wording must be ours.
- **`source = BuildBase`** on every build order.
- **Checked steps.** The steps must be possible in the game: BuildBase refuses a build order that
  breaks the tech tree, and CI runs `python scripts/check.py .`.
- **Statistics.** Run `python scripts/stats.py` after adding or removing a build order or a help page.
- **Every language follows English.** A change to an English help page is marked in the pull request
  so the Spanish and Korean pages can follow.
- **License.** By contributing you agree that your contribution is published under CC BY 4.0
  ([LICENSE](LICENSE)).

## Releases

Maintainers publish a release when there is something new: they set `version` and `updated` in
`database.txt` to the date, move the changelog's Unreleased section under that date, and push a tag
`vYYYY.MM.DD`. CI checks the database and builds the zip that BuildBase downloads.
