# Contributing

Thanks for contributing!

## Dev workflow

### Install development tools

The dev dependencies include testing tools. Install them with:

```bash
pip install -e ".[dev]"
```

### Run tests

```bash
pytest
```

Tests use temporary databases and do not require external services.

### Code style guidelines

While there are no strict formatters or linters enforced in CI, we recommend following PEP 8 conventions:

- Use 4-space indentation
- Keep line length reasonable (~88 characters)
- Write docstrings for public functions and classes

See [PEP 8](https://www.python.org/dev/peps/pep-0008/) for details.

## Releasing

1. Update the version in [pyproject.toml](pyproject.toml) (currently `0.4.0`)
2. Update the version in [src/taskforge/__init__.py](src/taskforge/__init__.py)
3. Create a git tag for the release: `git tag v0.X.Y`
4. Push the tag: `git push origin v0.X.Y`
