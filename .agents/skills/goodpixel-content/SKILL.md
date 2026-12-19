---
name: goodpixel-content
description: Create, validate, curate and propose original Good Pixel .goodpixel puzzle batches for phillipfisher/GoodPixel.Content using the existing C# generator. Use when asked to generate puzzles, fill categories, run recurring content production, inspect the library, or prepare a content pull request.
---

# Good Pixel content workflow

Follow the repository root AGENTS.md. Read docs/CONTENT-STANDARDS.md, docs/DOT-WORKFLOW.md and docs/PUBLISHING.md. Use the pinned generator and the real commands, not guessed file formats.

1. Inspect the actual inventory and withdrawals, including pending batches where accessible. Choose underrepresented categories and actual difficulty tiers. Apply the U.S. seasonal and calendar editorial policy in CONTENT-STANDARDS.md before generating: check today's U.S. date and look ahead 21–28 days; allocate half today's images to timely holidays (including religious holidays), seasons or cheerful events and half to evergreen subjects. Avoid excluded themes; check existing and pending seasonal artwork. Default if owner provides no count: 25 candidates, but begin with five for an untested environment.
2. Generate original all-ages artwork with authorized tools or use owner-supplied rights-cleared source images. For Art only, source actual verified public-domain/CC0 historical artwork reproductions under the dedicated CONTENT-STANDARDS.md policy; record attribution and evidence, reject nudity and all excluded subjects, and choose a recognizable solution grid (normally Medium or above). Record source/provenance per job. If tools are unavailable, report blocker; do not invent artifacts.
3. Build a strict batch manifest. Run `goodpixel batch` with previews and machine-readable output. Validate packages, check exact/perceptual duplicates against all existing content, and inspect generation results and each actual rendered solution and numbered preview.
4. Fix or drop weak/invalid candidates. Resolve warnings, avoid repeats, review category/tag spelling and actual computed difficulty; do not force more colors to match a preset.
5. Stage dry-run then stage into a clean local checkout. Run full `check-content` and compare exact resulting paths. Keep source art/reports/receipts outside the publication path.
6. If owner authorizes a regular PR and authentication is available, use `goodpixel submit` dry-run then submit with real provenance in the PR body. Open as non-draft; if a legacy CLI creates a draft, mark it ready yourself. Verify the PR is open, non-draft and unmerged. Never merge. Otherwise return staged candidate files/review report and say no PR was opened.
7. Verify the `Publish inline review` workflow posted a complete clickable solution gallery in the PR conversation (or check the newer CLI native attachment gallery). The publisher is automatic for content-only same-repository PRs, uses only package-derived PNGs, and never alters main. Do not commit review images; if publish fails, give the workflow URL and report the blocker.
8. Report planned and accepted daily timely/evergreen counts, occasions and any shortfall, along with real counts, errors/warnings and PR URL/CI status only if verified. No claims of publication until approved merge.

The detailed workflow and one-time Dot prompt are in docs/DOT-WORKFLOW.md. This is a repository-local skill, not a hosted MCP service.
