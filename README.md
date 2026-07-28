# Data Structures uv Project

This project is a Python-only version of [DataStructures](https://github.com/chrislattman/DataStructures) that uses [uv](https://docs.astral.sh/uv/), a popular build automation tool for Python projects maintained by Astral.

A uv project has at its root folder:

- A `pyproject.toml` file, which defines dependencies, settings, etc.
- A `src` folder and a `tests` folder
- A `.venv` folder which contains the virtual environment
- A `.python-version` file which pins the specific Python version
- A `uv.lock` file comparable to `requirements.txt` for traditional Python projects (uv uses `pip` under the hood)
- An optional `README.txt` file explaining the project (this file, which uses Markdown instead)

uv commands defined by this project:

- `uv run ruff format` runs a battery of formatters through `ruff`
- `uv run ruff check --fix` runs a battery of linters through `ruff`
- `uv run pytest` runs all unit tests and produces a code coverage report in `htmlcov/index.html`
- `uv build` creates a `.whl` file of the project
- `uv run mkdocs build` generates HTML documentation of the source code in `site/index.html`
- `uv sync --upgrade` updates all dependency version numbers in `pyproject.toml`
- `uv tree --no-dev` outputs the dependency tree of the project, excluding test (dev) dependencies
