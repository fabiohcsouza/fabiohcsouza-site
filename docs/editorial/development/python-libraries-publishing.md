# Developing and publishing Python libraries

[Back to the backlog](../README.md)

Tags: python, packaging, pypi, uv, ci

## Reader and outcome

A developer with a script worth sharing: after reading, they can structure a library, version it, test it, build a wheel and publish to PyPI from CI.

## Angle: questions for Fabio

- Question: Which of your libraries (sipx, icmpx, tuitela, simple-phone, pyardor) taught you the most about publishing?
- Question: What did you get wrong in a release (a missing licence, a wheel with the wrong files, a yanked version)?
- Question: What is your release routine?

## Outline

1. Layout: `src/` or flat, `pyproject.toml` with `[project]`, the build backend (hatchling, setuptools), `py.typed`, zero dependencies as a choice.
1. Versioning and a CHANGELOG; Python version policy and what a 3.14-only library costs you.
1. Quality gates: ruff, a type checker, tests, coverage as a signal only.
1. Building and checking: `uv build`, `twine check`, installing the wheel in a clean environment.
1. Publishing: TestPyPI first, then PyPI; trusted publishing from GitHub Actions (OIDC) instead of tokens.
1. Native wheels: when you need cibuildwheel (simple-phone ships PJSIP inside).
1. A licence is part of the release.

## Material to collect

- A release you did from scratch for a throwaway package, with the CI log lines.
- Your real `pyproject.toml` excerpt for one project.

## References to check

- Python Packaging User Guide: https://packaging.python.org/
- uv: https://docs.astral.sh/uv/
- PyPI trusted publishers: https://docs.pypi.org/trusted-publishers/

## Risks: what not to publish

- API tokens in logs or screenshots; private package indexes.
