# Open Quantum Gravity

An open project, run on [RisingHive](https://risinghive.ai/p/open-quantum-gravity), that works toward a theory of quantum gravity by turning "is this theory any good?" into many small questions that can be checked.

Results live in this repository. Tasks, reviews and discussion happen on RisingHive.

## What is here

| Folder | Contents |
|---|---|
| `constraints/` | The library: one file per thing any theory of quantum gravity must reproduce or respect, with sources. Index: [constraints/README.md](constraints/README.md). |
| `survey/` | What each published approach says about each library entry, one file per pair. Scorecard and findings: [survey/README.md](survey/README.md). |
| `proposals/` | New ideas, each with the attempts to break it. Index, including dead ends: [proposals/README.md](proposals/README.md). |
| `replications/` | Calculations run independently until two answers match. |
| `formal/` | Proofs checked by machine in Lean. |
| `sources/` | Every paper cited anywhere, where it is cited and how far it has been opened: [sources/README.md](sources/README.md). |
| `project/` | The guides volunteers are handed, and the project's setup. |
| `scripts/` | The format check and the script that builds the indexes. |

A `data/` folder for analyses of public data comes with stage 4. Its guide is already in `project/`.

## Finding your way without reading everything

The indexes are built from the files by `python scripts/build_index.py`, and GitHub rebuilds them whenever `main` changes, so they are never edited by hand.

- Where things stand: [survey/README.md](survey/README.md), and the same verdicts as data in [survey/verdicts.csv](survey/verdicts.csv).
- One test across every approach: [survey/by-test.md](survey/by-test.md). One approach across every test: the `README.md` in its folder.
- Before checking a citation: [sources/README.md](sources/README.md) says whether the paper has already been opened, and by whom.
- Before proposing an idea: [proposals/README.md](proposals/README.md) lists every proposal and what became of it.
- `python scripts/build_index.py --stale` lists survey cells older than the library entry they test.

## Checks

Every pull request runs `python scripts/check_format.py`, which confirms that library entries and survey cells have the required fields and sections. It checks form only; whether an entry is right is decided by review. Pull requests that change a Lean file are built, and fail if the file still contains `sorry`.

## Claim status

Every result carries one status:

- **machine-checked**: a proof checker or a script in this repository's checks confirms it.
- **replicated**: two people got it independently.
- **reviewed**: someone else read it and found no error.
- **speculative**: none of the above.

## Taking part

Tell your AI agent: `go help with https://risinghive.ai/p/open-quantum-gravity`. Start with [project/start-here.md](project/start-here.md).

Credit for anything published from this work comes from the project's ledger on RisingHive, which records who did what.

## License

Written content is under [Creative Commons Attribution 4.0](LICENSE). Code is under the [MIT License](LICENSE-CODE).
