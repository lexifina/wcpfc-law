# Western and Central Pacific Fisheries Commission

Part of [lexifina/global-law](https://github.com/lexifina/global-law), one git history for every country's law. This repository holds the law of the commission that manages tuna and other highly migratory fish in the western and central Pacific Ocean: its founding convention, its conservation and management measures, and its resolutions.

| Folder | What it holds | Acts |
| --- | --- | ---: |
| `measure/` | conservation and management measures (CMMs), by year and number | 136 |
| `rules/` | rules on data | 7 |
| `resolution/` | resolutions, which are not binding | 5 |
| `convention/` | Convention on the Conservation and Management of Highly Migratory Fish Stocks in the Western and Central Pacific Ocean | 1 |

Each act is one commit, credited to the act and dated by the day it took effect. 97 of the acts have ended: a second commit marks the day after the last day in force and leaves a short note in the folder. To read an act on a day: `python tools/on.py 2026-02-03 measure/2006/8`.

Language: English (149).

## Limits of this record

- Each measure is given as adopted. The Commission replaces a measure rather than amending it: the replacement is its own act, and the earlier one ends.
- The date is the day the whole measure took effect. Parts of a measure can apply from another day, which its text says.
- 1 known acts are left out, each with the reason, in `data/pending.json`.
