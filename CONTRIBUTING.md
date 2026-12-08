# Working conventions

This is a solo repo run like a team repo, on purpose.

## Setup
```bash
uv sync                     # create .venv with every tool at the locked version
uv run pre-commit install   # run checks automatically on every commit
```

## Daily loop
1. Branch from `main`: `git switch -c feat/01-unicode-detector`
2. Commit small, with [Conventional Commits](https://www.conventionalcommits.org/):
   `feat(scanner): detect zero-width characters`, `fix:`, `docs:`, `test:`, `chore:`, `ci:`
3. Push and open a pull request, even when working alone. CI must be green before merging.
4. Squash-merge, delete the branch.

## Branch names
`feat/…`, `fix/…`, `docs/…`, `chore/…`, prefixed with the project number where it applies.

## Secrets
Only in `.env` (git-ignored). `.env.example` lists the names with empty values. Gitleaks runs on
every commit and in CI to catch mistakes.
