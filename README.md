# Western and Central Pacific Fisheries Commission (WCPFC): law history in git

<picture>
<source media="(prefers-color-scheme: dark)" srcset="data/effort-dark.svg">
<img alt="WCPFC law in this repository: what it holds, changes by the year they took effect, completeness against the official sources, and the correctness of what is held" src="data/effort-light.svg" width="880">
</picture>

WCPFC law as a git history: one file per article where an act runs in numbered articles and one file for the rest, one commit per act on the day it took effect, and the act itself as the commit’s author. `git blame` names the act behind every line; `git log` lists every change; picking a date gives the text in force that day.

Part of [lexifina/global-law](https://github.com/lexifina/global-law), one git history for every country’s law: this is the law of the Western and Central Pacific Fisheries Commission, which global-law reads at `international/wcpfc/acts/`.

**What is in it now:** the law of the commission that manages tuna and other highly migratory fish in the western and central Pacific Ocean: its founding convention, its conservation and management measures, and its resolutions.

| Folder | What it holds | Acts |
| --- | --- | ---: |
| [`measure/`](measure/) | conservation and management measures (CMMs), by year and number | 136 |
| [`rules/`](rules/) | rules on data | 7 |
| [`resolution/`](resolution/) | resolutions, which are not binding | 5 |
| [`convention/`](convention/) | Convention on the Conservation and Management of Highly Migratory Fish Stocks in the Western and Central Pacific Ocean | 1 |

Each act is a folder: `convention/art-002.md` is Article 2 of the Convention, on its objective. [`STRUCTURE.md`](STRUCTURE.md) gives the full layout.

The text is in the language the publisher gives it in: English (149). No translation is made.

## Questions as git commands

| Question | Command |
| --- | --- |
| Every change to Article 2 of the Convention | `git log -p --word-diff -- convention/art-002.md` |
| Which act wrote each line of Article 2 of the Convention? | `git blame convention/art-002.md` |
| The Convention, with the day it took effect and its author | `git log --format="%h %(trailers:key=In-force,valueonly,separator=) %an" -- convention` |
| Everything that took effect in 2018 | `git log --grep="^In-force: 2018" --format="%(trailers:key=In-force,valueonly,separator=) %s"` |
| Article 2 of the Convention as it stood on 1 January 2010 | `python tools/on.py 2010-01-01 convention/art-002.md` |

**Host it yourself easily.** All it takes is git and Python, and the tools run on your machine:

```sh
git clone --depth 1 https://github.com/lexifina/global-law && cd global-law
python3 tools/countries.py add international/wcpfc/acts
python3 tools/law.py show 2026-01-01 international/wcpfc/acts/convention/art-002.md
```

Opened in Claude Code, Cursor, VS Code or Codex, the clone also starts a local MCP server with the same tools ([MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md)).

## Dates

Each commit is dated by the day the act took effect, and carries it in its `In-force:` trailer; `In-force-basis:` says how that day was found, and the day of adoption is a trailer too where the source gives it.

- A measure is dated by the day it took effect in the Commission's register. Its end is the day the register gives. Rules and regulations are dated by the last day of the session that adopted the version held, and `In-force-basis:` names the session.
- git cannot store a date before 1970: no commit here is that old.
- 93 acts have ended. A second commit marks the day after the last day in force and leaves a short note in the folder.

Each commit is credited to the act that made it. Lexifina’s own commits are marked `Kind: documentation` or `Kind: correction`.

## How it is checked

- global-law’s `tools/check_corpus.py --strict` reads the history: every commit’s trailers parse, the dates are real days, and the folder layout is the standard one. Result: pass, 0 problems.
- Every commit that holds text names where it came from in `Source:` and how it was read in `Text-source:`; [`data/laws.csv`](data/laws.csv) lists them.
- Corrections to a text are commits of their own, so the earlier reading stays in the history: 7 so far.
- [`REPRODUCE.md`](REPRODUCE.md) says how the text was read and split, and how each day was chosen.
- global-law’s detectors of drafting mistakes ([vulnerabilities](https://github.com/lexifina/global-law/tree/main/vulnerabilities)) have not been run on it yet.

## What it does not show

- Each measure is given as adopted. The Commission replaces a measure rather than amending it: the replacement is its own act, and the earlier one ends.
- The date is the day the whole measure took effect. Parts of a measure can apply from another day, which its text says.
- 1 known act is left out, each with the reason, in [`data/pending.json`](data/pending.json).

## Sources

| Source | Used for |
| --- | --- |
| Register of measures, https://cmm.wcpfc.int/ | measures and resolutions, with the days they took effect and ended |
| https://www.wcpfc.int/ | the Convention and the rules |

[`SOURCES.md`](SOURCES.md) also counts how the texts were read.

## Licence

See [`LICENSE`](LICENSE). The acts are official texts of the Western and Central Pacific Fisheries Commission, published by the Commission without a statement on reuse; its pages carry "© Western and Central Pacific Fisheries Commission". That file grants no rights in the acts themselves.
The Commission does not endorse this repository. For anything that matters, read the official text.

Lexifina’s arrangement, commit messages, tables and tools are CC0 1.0.

## Visualisations

Charts drawn from this repository are not made yet; those across the world’s law are in [global-law](https://github.com/lexifina/global-law/tree/main/visualisations).

## More

From [lexifina/global-law](https://github.com/lexifina/global-law):

- [FEATURES.md](https://github.com/lexifina/global-law/blob/main/FEATURES.md): every feature, and what every corpus must support (`git blame`, `law.py`, the MCP tools)
- [FAQ.md](https://github.com/lexifina/global-law/blob/main/FAQ.md): questions and answers · [CONTRIBUTING.md](https://github.com/lexifina/global-law/blob/main/CONTRIBUTING.md): proposing changes · [MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md): the MCP server · [REPRODUCE.md](https://github.com/lexifina/global-law/blob/main/REPRODUCE.md): how it was built · [CHANGELOG.md](https://github.com/lexifina/global-law/blob/main/CHANGELOG.md)
- [FRESHNESS.md](https://github.com/lexifina/global-law/blob/main/FRESHNESS.md): how current each corpus is · [Monitoring](https://github.com/lexifina/global-law/tree/main/monitoring): whether updates are running · [WATCHING.md](https://github.com/lexifina/global-law/blob/main/WATCHING.md): how each official source is watched for changes
- [performance/](https://github.com/lexifina/global-law/tree/main/performance): how fast the tools are, measured
- [visualisations/](https://github.com/lexifina/global-law/tree/main/visualisations): charts and bridges across the world's law
- [Vulnerabilities](https://github.com/lexifina/global-law/tree/main/vulnerabilities): mistakes in legislation as published
