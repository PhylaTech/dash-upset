# Contributing

## Environment

This project uses [pixi](https://pixi.sh). Dependencies come from conda-forge.

```bash
pixi install          # create/update the environment
pixi run test         # pytest
pixi run lint         # ruff check
pixi run format       # ruff format
```

The package installs editable into the environment, so `import dash_upset`
resolves to your working tree.

## Docs site and previews

The documentation site is a static site in `docs/`, served at
https://dash-upset.phylatech.com by the `dash-upset-docs` Cloudflare Worker in
the Phyla Tech account (`wrangler.jsonc`: static assets only, free plan).
Cloudflare Workers Builds deploys `main` with `npx wrangler deploy`, so
production updates on every merge. Nothing is started by hand. The example
datasets and demo figures are generated from Python (the source of truth) and
committed; regenerate them after changing the figure factory:

```bash
pixi run python scripts/build_docs_data.py   # docs/data/examples.js
pixi run python scripts/build_docs_demo.py   # docs/assets/demo.js
```

### Previews

Every other branch gets a preview build with `npx wrangler preview`, and
Cloudflare posts the preview link as a check on the commit, so reviewers see
the rendered docs before merging.

### Old GitHub Pages addresses

`https://phylatech.github.io/dash-upset/` now only redirects. The `gh-pages`
branch holds small redirect pages built by `scripts/build_pages_redirects.py`
(`.github/workflows/docs.yml`), so old links, including old PR previews,
forward to the same page on the new site.

## Commit messages: Conventional Commits

Releases are automated with
[release-please](https://github.com/googleapis/release-please), which reads the
git history. Commit messages **must** follow
[Conventional Commits](https://www.conventionalcommits.org):

| Type | Effect on version (pre-1.0) | Example |
|---|---|---|
| `feat:` | minor bump | `feat: add intersection-size bar sorting` |
| `fix:` | patch bump | `fix: correct empty-set handling` |
| `docs:`, `chore:`, `test:`, `refactor:`, `ci:` | no release | `docs: expand quick start` |
| `feat!:` / `BREAKING CHANGE:` | minor bump while pre-1.0 | `feat!: rename memberships prop` |

Scopes are encouraged, e.g. `feat(matrix): ...`, `fix(callbacks): ...`.

## Release flow

1. Merge Conventional-Commit PRs into `main`.
2. `release-please` opens/updates a "release PR" that bumps the version and the
   changelog.
3. Merging that PR tags the release and publishes a GitHub Release, which
   triggers publishing to PyPI.

Do not hand-edit `CHANGELOG.md` or the version in `pyproject.toml` /
`dash_upset/__init__.py`; release-please owns them.
