# Contributing

Thanks for contributing to TaskForge!

## Getting Started

1. Fork and clone the repository
2. Install development dependencies:

```bash
pip install -e ".[dev]"
```

3. Initialize the database:

```bash
taskforge init-db
```

4. Run tests to verify setup:

```bash
pytest
```

## Development Workflow

### Running Tests

Run the test suite:

```bash
pytest
```

Run with verbose output:

```bash
pytest -v
```

### Code Quality

This project does not currently enforce automated formatting or linting. Please follow existing code style and conventions.

### Manual Testing

To test your changes manually:

1. Start the worker: `taskforge run-worker`
2. Start the API: `taskforge serve`
3. Submit a test job: `taskforge enqueue uppercase --payload '{"text":"test"}'`
4. Check job status via the API or database

## Pull Request Guidelines

- Keep changes focused and atomic
- Add tests for new functionality
- Ensure all tests pass before submitting
- Update documentation if adding features or changing behavior
- Do not modify code behavior in documentation-only PRs

## Releasing

1. Update version in `pyproject.toml`
2. Update CHANGELOG (if exists)
3. Create a git tag: `git tag v0.x.x`
4. Push the tag: `git push origin v0.x.x`
