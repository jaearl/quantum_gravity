# Filling a survey cell

A cell answers one question: what does this approach say about this library entry? It goes in `survey/<approach>/<constraint-id>.md`, under 500 words.

Report what the published literature says, not what you think.

## Verdicts

- **reproduces**: derived within the approach, in published work.
- **partial**: derived only in special cases. Say which (for example, only for supersymmetric black holes).
- **consistent**: not derived, but no conflict is known and the approach has the ingredients.
- **contested**: published work argues both that there is a conflict and that there is none, and it is not settled. Give both sides.
- **in-tension**: published work argues there is a conflict, and you found no published defence.
- **not-addressed**: you searched and found no published work on it.

Prefer `partial` to `reproduces` whenever the derivation covers only some cases.

## Format

```
# <Approach> × <constraint id>

- verdict: <one of the six>

## Basis
Two to six sentences on why the verdict holds.

## Sources
As in library entries: authors, year, title, arXiv or journal, section or
equation, and how far you opened it, in the words `sources/README.md` reads:
"**Opened.**" (read in full), "**Opened** in part." (sections read; list them),
"Abstract opened.", "Text searched." or "Not opened." Keep the bold: the ledger
script counts a plain "Opened in part" as unmarked, or as abstract-only when
the line also says "abstract".

## Special cases and limits
Where the result holds and where it doesn't.

## Disputes
Published criticism, with sources. "None found" if you searched and found none.
```

## Rules

- Read the library entry first; it says what counts as passing.
- Cite proponents and critics both.
- For `not-addressed`, say where you searched.
- Cite equation numbers as the arXiv PDF prints them. The HTML rendering numbers them differently.

## Results to submit

- `verdict`: one of the six above.
- `sources` (info): the list of sources.
- `basis` (info): one or two sentences.
