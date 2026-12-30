# GoodPixel.Content

Official, immutable puzzle packages for **Good Pixel**, the free all-ages pixel color-by-number game.

This public repository is the intended GitHub distribution channel. Only approved packages on `main` are published. The mobile app's GitHub downloader is a separate integration in [phillipfisher/GoodPixel](https://github.com/phillipfisher/GoodPixel); this repository alone does not change the existing app.

## Repository layout

```text
puzzles/
  <category-key>/
    <title-slug>--<uuid>.goodpixel
categories.json
withdrawn.json
AGENTS.md
.agents/skills/goodpixel-content/SKILL.md
.github/workflows/validate-content.yml
docs/
  DOT-WORKFLOW.md
  CONTENT-STANDARDS.md
  PUBLISHING.md
  batch.example.json
LICENSE
```

Each .goodpixel file is a ZIP containing exactly `manifest.json`, `puzzle.json` and `images/original.png`. Metadata, title, one category, ordered RGB palette and tags live in the package; the folder is only organization. The generator creates the canonical path and validates compatibility. No signatures inside packages, remote catalog, wallet, accounts, database, or custom hosting. Do not store source artwork, preview PNGs, receipts, credentials or player data in `puzzles/`.

## Get started

- [Publishing and setup](docs/PUBLISHING.md): install/build the exact generator, check the content repository, manage withdrawals and review a PR.
- [Content standards](docs/CONTENT-STANDARDS.md): artwork quality, family suitability, original geometric Patterns and classic Art, U.S. seasonal/calendar planning (50% timely, 50% evergreen), approval and provenance.
- [Dot / ChatGPT workflow](docs/DOT-WORKFLOW.md): one-time setup, recurring prompt, commands, and honest handling of limitations.
- [Repository agent instructions](AGENTS.md) and [repo-local skill](.agents/skills/goodpixel-content/SKILL.md).
- [Generator CLI reference](https://github.com/phillipfisher/GoodPixel/blob/a53354c98f1ea81f9cd6faf3101c8a032c6ee227/docs/generator/README.md).

## Publishing rules

1. Generate candidates with GoodPixel.Generator, using original or rights-cleared source artwork.
2. Validate, compare duplicates, review each actual solution and numbered preview.
3. Stage with the generator and open a regular, non-draft PR. **Do not auto-merge.**
4. Review the GitHub Actions `content-review` artifact and provenance, then merge only with the owner's explicit approval.
5. Never modify, rename or replace a published package. Corrections have a new UUID; use `withdrawn.json` to retire/revoke/reinstate old content. Deletion is not a notice.

Automation builds the actual validator from a pinned generator commit, checks package naming, format, immutable history and withdrawals, and produces review artifacts. The existing LICENSE is preserved. Only submit artwork for which redistribution under this repository's applicable license is authorized; when rights are uncertain, skip it and ask the owner.

## Initial state

The infrastructure starts with **zero published puzzle packages**. The empty `puzzles/.gitkeep` is recognized by the generator. Add the first content batch through a reviewed PR.

**Visual review:** successful content PR validation automatically posts a clickable solution gallery in the PR conversation. Full numbered previews and legends remain in the workflow artifact. Images are hosted as attachments when possible, with a review-only Git ref fallback, never on main.
