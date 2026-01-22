# Contributing

Thanks for contributing!

## Dev workflow

Install development dependencies:

```bash
pip install -e .[dev]
```

Format code (install black separately if needed):

```bash
black src tests
```

Lint (install ruff separately if needed):

```bash
ruff check src tests
```

Run tests:

```bash
pytest
```

## Releasing

1. Update version in `pyproject.toml`
2. Tag a release
