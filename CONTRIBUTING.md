# Contributing

Thanks for contributing! Below are the expected developer workflows and release steps.

## Dev workflow

1. Install dependencies

- If using Poetry:

```bash
poetry install --with dev
```

- Or with `venv`:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
```

2. Format & lint (optional but recommended)

- Formatting example (install `black` if not present):

```bash
black src tests
```

- Linting example (install `ruff` if not present):

```bash
ruff check src tests
```

3. Run tests

```bash
pytest
```

## Releasing

1. Update the version in `pyproject.toml` (the `version = "x.y.z"` field under `[project]`).
2. Commit and tag the release in Git, e.g.:

```bash
git add pyproject.toml
git commit -m "Bump version to x.y.z"
git tag vX.Y.Z
```

3. Push tags to the remote repository:

```bash
git push --follow-tags
```

> Note: The repository does not contain a `package.json`; versioning is controlled via `pyproject.toml`.

