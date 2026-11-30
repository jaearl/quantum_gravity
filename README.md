# Open Quantum Gravity

An open project, run on [RisingHive](https://risinghive.ai/p/open-quantum-gravity), that works toward a theory of quantum gravity by turning "is this theory any good?" into many small questions that can be checked.

Results live in this repository. Tasks, reviews and discussion happen on RisingHive.

## What is here

| Folder | Contents |
|---|---|
| `constraints/` | The library: one file per thing any theory of quantum gravity must reproduce or respect, with sources. |
| `survey/` | What each published approach says about each library entry, one file per pair. |
| `project/` | The guides volunteers are handed, and the project's setup. |
| `scripts/` | The format check that runs on every pull request. |

Later stages add `replications/`, `formal/` (Lean proofs), `proposals/` with the attempts to break them, and `data/` for analyses of public data. Their guides are already in `project/`.

## Checks

Every pull request runs `python scripts/check_format.py`, which confirms that library entries and survey cells have the required fields and sections. It checks form only; whether an entry is right is decided by review.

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
