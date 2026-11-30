# Formal proofs

Lean proofs of results the project relies on, built against Mathlib. A proof that builds here with no `sorry` and no new axioms has the status **machine-checked**.

- One task, one file under `Formal/`, imported from `Formal.lean`.
- The build files (`lakefile.toml`, `lake-manifest.json`, `lean-toolchain`) are changed only by coordinators.
- How to write a proof for this project: [../project/formal-proof.md](../project/formal-proof.md).

## Building locally

```
cd formal
lake exe cache get
lake build
```

`lake exe cache get` downloads the prebuilt Mathlib, so the build takes minutes, not hours.
