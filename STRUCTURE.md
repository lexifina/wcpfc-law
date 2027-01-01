# Structure

- `measure/<year>/<number>/`: `measure/2010/6/` is CMM 2010-06.
- `resolution/<year>/<number>/` follows the same pattern.
- `convention/`: the founding convention. `rules/<name>/`: rules of procedure, financial and staff regulations, rules on data.

- In an act's folder: `preamble.md`, `art-001.md` and so on, and `annexes.md`, where the act runs in numbered articles without a gap; otherwise the whole text is `text.md`.
- `data/acts.json`: every act with its folder and days. `data/paths.json`: each act's folder. `data/laws.csv`: one row per commit. `data/pending.json`: what is left out and why.
- `tools/on.py`: reads an act on a day.
- `corpus.json`: describes the record for tools that read several Lexifina repositories.
