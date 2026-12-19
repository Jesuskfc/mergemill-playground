# mergemill-playground

A tiny Python package (`textkit`) used to exercise [mergemill](https://github.com/Jesuskfc/mergemill):
issues opened here are turned into reviewed pull requests by the factory.

- `factory.yaml` declares the pipeline (models per stage, budget caps, test commands, write policy).
- Label an issue `mergemill` (or run `mergemill run --repo . --issue N`) to start a run.

Run the tests: `python -m pytest -q`

## Lean: proven, not just reviewed

`Demo/` is a small Lean 4 project. `Demo/Spec.lean` states what `clamp` must do, `Demo/Impl.lean`
is the code an agent may change and `Demo/Proofs.lean` proves the one meets the other. The
`verify` reviewer in `factory.yaml` (`mergemill-falsify verify`, mergemill 0.5+) blocks a change that
leaves a `sorry`, adds an `axiom`, edits the spec or does not build. Needs Lean 4.15 (`lake build`).
