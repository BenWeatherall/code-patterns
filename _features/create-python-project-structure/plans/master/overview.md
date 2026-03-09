# Overview: Create Python Project Structure

## Purpose

Establish a Python project scaffold with pyproject.toml, uv, ruff, and cross-platform install scripts that clean the environment, create a venv, install in editable mode, and run pytest.

## Objectives

- pyproject.toml with PEP 621 metadata, ruff config, pytest config
- install.sh (Linux/Mac) and install.bat (Windows) with identical behaviour
- Basic passing test in tests/ to validate setup

## Success Criteria

- Running install script produces working venv and passes pytest
- Ruff runs without errors on project files

## Constraints

- Python 3.12 (per environment rule)
- uv for package management
- ruff for linting
