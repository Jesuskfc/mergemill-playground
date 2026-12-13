# mergemill-playground

A tiny Python package (`textkit`) used to exercise [mergemill](https://github.com/Jesuskfc/mergemill):
issues opened here are turned into reviewed pull requests by the factory.

- `factory.yaml` declares the pipeline (models per stage, budget caps, test commands, write policy).
- Label an issue `mergemill` (or run `mergemill run --repo . --issue N`) to start a run.

Run the tests: `python -m pytest -q`
