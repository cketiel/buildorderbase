# Contributing

[Español](CONTRIBUTING.es.md)

Thank you for helping. This database is never finished: the meta moves and replays show better timings,
so every correction counts. There are three ways to take part:

1. **From Build Order Studio, without knowing GitHub.** Edit the build order in Build Order Studio and use **Propose to
   the official database** (coming: see the app's
   [MAINTENANCE.md](https://github.com/cketiel/buildorderstudio/blob/main/docs/MAINTENANCE.md)). Until then,
   use the issue form **Suggest a build order** or **Report a correction**.
2. **With a pull request**, if you know GitHub. The rest of this guide is for you.
3. **As a reviewer**: maintainers invite regular contributors to review others' proposals.

## Roles

| Role | Can | How you get it |
| --- | --- | --- |
| Contributor | Propose changes (pull requests, issues). Credited on the build orders they improve. | Anyone |
| Reviewer | Review and label proposals; their approval counts as advice | Invited by a maintainer |
| Maintainer | Merge into `main` and publish releases | The owner |

Every change reaches `main` through a pull request approved by a maintainer.

## Your first pull request

### What you need

- A GitHub account and [git](https://git-scm.com/).
- [Python 3](https://www.python.org/) for the checks (no packages needed).
- [Build Order Studio](https://github.com/cketiel/buildorderstudio), to edit and to recalculate times.

### Steps

1. **Fork** the repository on GitHub and clone your fork, on a branch named after your change:

   ```text
   git clone https://github.com/<you>/buildorderbase
   cd buildorderbase
   git checkout -b fix-pvz-gateway-fe
   ```

2. **Edit.** Open the `.bo` in Build Order Studio (or any text editor) and change what is wrong. If you change
   the steps of a build order with `timing = estimated`, recalculate its times:

   ```text
   buildorderstudio --retime builds/protoss/pvz/pvz-gateway-fe.bo
   ```

3. **Credit yourself.** Add a `contributor` line under the existing ones, with the name you want to be
   credited with, what you did and today's date:

   ```text
   contributor = YourName | timings of variation 2 from 12 replays | 2026-12-05
   ```

   On your first contribution, add yourself to `CONTRIBUTORS.txt`:
   `your-login | YourName | contributor | 2026-12-05 | github`.

4. **Help.** If the change alters what the help page says, update `help/en/builds/<id>.md` and, if you
   can, the other languages. Otherwise say in the pull request which languages need to follow.
5. **Check.** `check.py` must end with `0 errors`; CI runs it again.

   ```text
   python scripts/stats.py
   python scripts/check.py
   ```

6. **Commit, push and open a pull request** against `main` from GitHub:

   ```text
   git add -A
   git commit -m "Fix the gateway timings of PvZ Gateway FE"
   git push -u origin fix-pvz-gateway-fe
   ```

   In the description, say **why**: the replays you looked at (links or names), the games, what you saw.
   Evidence is what gets a change merged.

### After you send it

A bot labels it and comments a summary of what it changes. A maintainer reviews it, may ask for changes (push more commits to the same branch) and merges it. It
reaches Build Order Studio users in the next release. Bring your fork up to date before your next change:

```text
git remote add upstream https://github.com/cketiel/buildorderbase
git fetch upstream
git checkout main
git merge upstream/main
```

## What to change, and how

- **A new build order**: one file at `builds/<race>/<matchup>/<id>.bo`, with the keys in
  [docs/FORMAT.md](docs/FORMAT.md), its help page `help/en/builds/<id>.md`, and `build-orders` in
  `database.txt` raised by one.
- **A new answer to the opponent** goes in a variation, not in a note. A sub-variation (`1.1`) branches
  off a variation.
- **Never rename an id**: Build Order Studio users' studies refer to it. If a name is wrong, change `title` and
  add the old name as `alias`.
- **Counters** are written only on the build order that wins (`counters`, `counters-soft`).

## Rules

- **One build order per file**, at `builds/<race>/<matchup>/<id>.bo`.
- **Own words only.** Notes and help are written for this database. Do not copy text from wikis,
  forums, guides or videos, even translated. Facts (the steps, the timings, what beats what) are welcome
  from anywhere; the wording must be ours.
- **`source = BuildOrderBase`** on every build order.
- **Checked steps.** The steps must be possible in the game: Build Order Studio refuses a build order that
  breaks the tech tree, and CI runs `python scripts/check.py .`.
- **Statistics.** Run `python scripts/stats.py` after adding or removing a build order or a help page.
- **Every language follows English.** A change to an English help page is marked in the pull request
  so the Spanish and Korean pages can follow.
- **No `[help]` sections** in the `.bo` files here: the help lives in `help/`.
- **License.** By contributing you agree that your contribution is published under CC BY 4.0
  ([LICENSE](LICENSE)).

## Releases

Maintainers publish a release when there is something new: they set `version` and `updated` in
`database.txt` to the date, move the changelog's Unreleased section under that date, and push a tag
`vYYYY.MM.DD`. CI checks the database and builds the zip that Build Order Studio downloads.
