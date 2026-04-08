# credential-manager

Windows-first CLI tool for secure credential management — vault, rotate, and audit service account credentials across Active Directory, Azure, and local systems.

## Purpose

Atlas Roofing IT manages thousands of service accounts, API keys, and shared credentials across 30+ plant sites. This tool provides a single CLI interface to:

- **Vault** — Store and retrieve credentials securely using Windows Credential Manager (via `keyring`)
- **Rotate** — Automate password rotation for AD service accounts and Azure service principals
- **Audit** — Report on credential age, expiration, and compliance posture

## Quick Start

```bash
# Install in development mode
pip install -e ".[dev]"

# Run the CLI
credmgr --help

# Run tests
pytest

# Lint
ruff check src/ tests/
```

## Project Structure

```
credential-manager/
├── src/
│   └── credential_manager/
│       ├── __init__.py          # Package metadata
│       ├── cli.py               # Click CLI entry point
│       ├── config.py            # Configuration loading
│       ├── vault.py             # Credential storage backend
│       ├── commands/
│       │   ├── __init__.py
│       │   ├── store.py         # credmgr store
│       │   ├── get.py           # credmgr get
│       │   └── list_creds.py    # credmgr list
│       └── models.py            # Pydantic data models
├── tests/
│   ├── __init__.py
│   ├── conftest.py              # Shared fixtures
│   └── test_models.py           # Model validation tests
├── pyproject.toml               # Build config, deps, tool settings
└── README.md
```

## Standards

- **Python 3.11+** — type hints on all signatures, `pathlib.Path` for file paths
- **Logging** — `logging.getLogger(__name__)` in every module
- **Docstrings** — Google-style on all public APIs
- **Error handling** — specific exceptions, `logger.exception()` for stack traces
- **Testing** — pytest, run before committing

## License

MIT
