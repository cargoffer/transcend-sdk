# Installation

This guide covers all installation methods.

## Requirements

- Python 3.10+
- pip (comes with Python)

## Method 1: pip (Recommended)

```bash
pip install transcend-sdk
```

## Method 2: Specific Version

```bash
pip install transcend-sdk==0.1.0
```

## Method 3: Latest from GitHub

```bash
pip install git+https://github.com/cargoffer/transcend-sdk.git
```

## Method 4: Development Install

Clone and install locally:

```bash
git clone https://github.com/cargoffer/transcend-sdk.git
cd transcend-sdk
pip install -e ".[dev]"
```

This includes:
- pytest (testing)
- ruff (linting)

## Verify Installation

```python
from transcend_sdk import TranscendClient
print("Installed!")
```

## Uninstall

```bash
pip uninstall transcend-sdk
```