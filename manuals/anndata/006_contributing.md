# Contributing

> Source: https://anndata.scverse.org/en/stable/contributing.html

AnnData follows the development practices outlined in the [Scanpy contribution guide](https://scanpy.readthedocs.io/en/latest/dev/release.html).

Key Contributors

- Isaac Virshup: anndata \>= 0.7, diverse contributions

- Sergei Rybakov: diverse contributions

- Alex Wolf: initial conception/development

- Philipp Angerer: initial conception/development, software quality

- Ilan Gold: improved cloud support, software quality

## Code checks

We use [prek](https://prek.j178.dev/) to run the [pre-commit](https://pre-commit.com/) hooks that enforce code style, formatting, and static type checking. Install it and run `prek install` once to set up the git hook, then `prek run --all-files` or `hatch check` to check the whole repository. The same hooks run in the `Pre-commit checks` job of the CI, and Dependabot keeps their versions current.

Static type checking is done by [mypy](https://mypy.readthedocs.io/) over `src` and `tests`, configured through `[tool.mypy]` in the `pyproject.toml`. Type hints are optional: mypy only checks functions that carry annotations, so untyped code can be annotated gradually.

## CI

### GPU CI

To test GPU specific code we have a paid self-hosted runner to run the gpu specific tests on. This CI runs by default on the main branch, but for PRs requires the `run-gpu-ci` label to prevent unnecessary runs.
