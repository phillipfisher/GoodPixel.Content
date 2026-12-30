# Publishing and setup

## Build the actual generator

For authoring, including `submit`, use [GoodPixel source `a53354c98f1ea81f9cd6faf3101c8a032c6ee227`](https://github.com/phillipfisher/GoodPixel/commit/a53354c98f1ea81f9cd6faf3101c8a032c6ee227). It opens regular, non-draft PRs and never merges. SDK requirements come from that source's global.json (.NET 11.0.101 with roll-forward). See its [CLI reference](https://github.com/phillipfisher/GoodPixel/blob/a53354c98f1ea81f9cd6faf3101c8a032c6ee227/docs/generator/README.md) and [batch schema](https://github.com/phillipfisher/GoodPixel/blob/a53354c98f1ea81f9cd6faf3101c8a032c6ee227/docs/generator/schemas/batch-manifest.schema.json).

The independent read-only CI validator remains pinned at [GoodPixel source `2cc5b0839a493dd1440952bd6bc9000785233b72`](https://github.com/phillipfisher/GoodPixel/commit/2cc5b0839a493dd1440952bd6bc9000785233b72). The authoring pin is separate so changes to PR submission do not alter the trusted validation workflow. Update the CI pin deliberately through a reviewed infrastructure PR, after compatibility tests.

On a machine or Codex environment with Git and .NET SDK installed, from a **scratch parent directory**:

```bash
git clone https://github.com/phillipfisher/GoodPixel.git generator
git -C generator checkout --detach a53354c98f1ea81f9cd6faf3101c8a032c6ee227
git clone https://github.com/phillipfisher/GoodPixel.Content.git content
dotnet build generator/src/GoodPixel.Generator.Cli -c Release -o "$PWD/goodpixel-bin"
# Bash convenience for the current session (otherwise invoke dotnet with the DLL path).
goodpixel() { dotnet "$PWD/goodpixel-bin/goodpixel.dll" "$@"; }
goodpixel --version
goodpixel check-content content --json --non-interactive
```

Run the function from the scratch parent directory; in PowerShell use `dotnet <absolute-path-to-goodpixel.dll> <command...>`. You may instead use a trusted installed `goodpixel` tool from the same verified authoring version. No MAUI workloads are needed. Install or authorize GitHub CLI `gh` only when needed to submit a regular PR; use your existing secure Git credentials. Do not paste credentials into chat or source files.

## Content contract

`puzzles/<category-key>/<title-slug>--<uuid>.goodpixel` (lowercase slug and UUID). Use `goodpixel stage` to determine names. Actual package paths: `manifest.json`, `puzzle.json`, `images/original.png`. Source data stays outside packages. No remote master catalog. Game integration should read Git Trees/withdrawn.json at one immutable commit and download exact package bytes from that commit. The repository identity is `phillipfisher/GoodPixel.Content`, branch `main`. The app must independently validate bytes, enforce immutable ID and quota behavior and never send player data. See the app's [content delivery documentation](https://github.com/phillipfisher/GoodPixel/blob/main/docs/04-content.md).

## Patterns source processing

`Patterns` is an allowed category; use the exact name and let `goodpixel stage` derive the canonical `puzzles/patterns/` path. The app discovers categories from published package metadata, so new categories do not require a mobile app schema change. See [original geometric designs](CONTENT-STANDARDS.md#patterns--original-geometric-designs) and the [procedural workflow](DOT-WORKFLOW.md#original-geometric-patterns).

Create an original, native-resolution geometric PNG in scratch before packaging. In a batch job use `mode: "pixel-art"`, `fit: "contain"`, `dither: "none"` with either a matching difficulty preset or all of `width`, `height` and `colors`. The latter should match the intended grid and cover the distinct source colors. Use the pinned generator unchanged; its actual computed difficulty and package preview are authoritative. Never handcraft packages, bypass the review PR or commit source PNGs.

## Validation and PRs

```bash
goodpixel validate staged --recursive --against content/puzzles --json
goodpixel duplicates staged --against content/puzzles --json
goodpixel stage staged --repo-dir content --dry-run --json
goodpixel stage staged --repo-dir content --json
goodpixel check-content content --json
```

Once authorized to submit a review PR, use the commands in DOT-WORKFLOW.md. The PR must be non-draft; when a legacy submission creates a draft, mark it ready yourself and verify the status. CI executes on PRs and pushes to main, plus manual checks. It uses the exact pinned generator commit, read-only permissions and no secrets, compares publication against the event base commit, and includes a `content-review` artifact for validation JSON and actual added-puzzle previews. Check the artifact and visual/provenance review; do not override errors. A first or manual full scan has no historical base. No CI action merges PRs.

## Inline PR gallery

`Publish inline review` is a separate default-branch workflow that receives successful read-only PR validation runs. It checks same-repository `content/` branches, exact current head SHA, content-only file changes, a successful report matching the new packages, and bounded PNG previews. It treats artifacts as data and never executes PR code. It posts a two-column, per-difficulty clickable solution gallery with actual dimensions and used palette counts. Native GitHub attachments are preferred; GitHub's attachment endpoint may reject an Actions app token. In that case the publisher creates an orphan `review-previews/pr-<number>-<head-sha>` branch containing only solution PNGs and links the immutable commit from the comment. This fallback uses repository storage but none of its images enter a main/content PR or game discovery. Keep review refs for historical PRs. Gallery posting is idempotent by PR head, and stale or non-content PRs are skipped. It uses the built-in, narrowly scoped Actions token (actions read, pull requests write, contents write for attachments or that review-only ref), never a PAT or user secret.

For an existing successful run or a retry, use Actions → Publish inline review → Run workflow (main), optionally enter the Validate content run ID. Infrastructure changes to the publisher also catch up the latest successful eligible PR. If the image publisher is blocked, retain the read-only content-review artifact and report its URL; no manual merge or publication follows.

The exact package PNGs, not source art, are used. Native attachment capability can also be used by the authoring generator via `goodpixel submit --attach-previews` with a recent authenticated gh CLI; the pinned validation version does not need this option. The publisher skips a complete existing gallery.

## Withdrawals

`withdrawn.json` is append-only. Preserve every historical entry and use a new strictly increasing positive integer sequence for each action. Example entry (illustrative UUID, not an actual withdrawal):

```json
{
  "sequence": 1,
  "puzzleId": "5a0d6b8e-6f1c-4b52-9c1e-0b7a1d2e3f01",
  "action": "retire",
  "date": "2026-12-18",
  "reason": "Replaced by a revised puzzle"
}
```

- retire: stop new discovery; already-started artwork can remain available under game policy.
- revoke: remove from public app library and disable use on affected devices when they reconnect, per client policy; not a guarantee of erasing old downloads, Git history or forks.
- reinstate: latest higher sequence restores eligibility.
- Never edit old entries; deleting a file alone is not a withdrawal. Corrected art requires new UUID/package. Only the owner authorizes withdrawals or reinstatement; do not automate this.
   
## Repository settings to configure manually

After the initial workflow runs, protect main through GitHub rulesets/branch protection: require PRs, required successful `Validate content / validate` status (select exact observed check name), disallow force-push and branch deletion, require review where possible. For a solo maintainer, don't require an impossible self-approval: manually review each PR and choose settings matching available reviewers. Review any changes to workflows, pin, categories, withdrawal policy and agent instructions especially carefully. Keep Actions default permissions read-only; the dedicated review publisher declares its explicit required permissions; do not add secrets for validation or review publishing. Use two-factor authentication. These settings are recommended, not automatically enabled by this repository's files. GitHub's free public hosting is subject to its service limits and terms.
