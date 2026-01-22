# Contributing

Thanks for contributing!

## Dev workflow

- Format code:

```bash
black src tests
```

- Lint:

```bash
ruff check src tests
```

- Run tests:

```bash
pytest
```

## Releasing

1. Update version in `package.json`
2. Tag a release
