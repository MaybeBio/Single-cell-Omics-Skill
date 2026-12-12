# Contributing code

> Source: https://scanpy.scverse.org/en/stable/dev/code.html

## Development workflow

1.  [Fork the Scanpy repository](https://scanpy.scverse.org/en/stable/dev/getting-set-up.html#forking-and-cloning) to your own GitHub account

2.  Create a [development environment](https://scanpy.scverse.org/en/stable/dev/getting-set-up.html#dev-environments)

3.  [Create a new branch](https://scanpy.scverse.org/en/stable/dev/getting-set-up.html#creating-a-branch) for your PR

4.  Add your feature or bugfix to the codebase

5.  [Make sure all tests are passing](https://scanpy.scverse.org/en/stable/dev/testing.html#tests)

6.  [Build and visually check any changed documentation](https://scanpy.scverse.org/en/stable/dev/documentation.html#building-the-docs)

7.  [Open a PR back to the main repository](https://scanpy.scverse.org/en/stable/dev/getting-set-up.html#open-a-pr)

8.  [Add a release note to your PR](https://scanpy.scverse.org/en/stable/dev/documentation.html#adding-to-the-docs)

## Code style

Code contributions will be formatted and style checked using [Ruff](https://docs.astral.sh/ruff/). Ignored checks are configured in the `tool.ruff.lint` section of `pyproject.toml`. To learn how to ignore checks per line please read about [ignoring errors](https://docs.astral.sh/ruff/tutorial/#ignoring-errors). Additionally, we use Scanpy’s [EditorConfig](https://github.com/scverse/scanpy/blob/main/.editorconfig), so using an editor/IDE with support for both is helpful.

These checks run via our [commit hooks](https://scanpy.scverse.org/en/stable/dev/getting-set-up.html#prek), and in CI. You can also apply them to the whole repo with `hatch check fmt --fix` (formatting) and `hatch check code --fix` (linting).
