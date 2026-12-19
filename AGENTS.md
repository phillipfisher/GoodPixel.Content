# GoodPixel.Content — instructions for coding and content agents

This is Phillip Fisher's public content repository, not the app or generator source. The only intended publishing channel is the `main` branch. Default responsibility: create new original (or verified classic public-domain Art), beautiful, family-friendly Good Pixel color-by-number puzzles using the verified generator, and propose them through regular, non-draft PRs. Never auto-merge or publish without the owner's approval.

## Read before doing work
- [docs/DOT-WORKFLOW.md](docs/DOT-WORKFLOW.md) for complete batch workflow.
- [docs/CONTENT-STANDARDS.md](docs/CONTENT-STANDARDS.md) for mandatory content/review requirements.
- [docs/PUBLISHING.md](docs/PUBLISHING.md) for the current pinned generator, real command syntax and trust model.
- [categories.json](categories.json) and [withdrawn.json](withdrawn.json).
- Use the repo-local skill `goodpixel-content` where supported; otherwise follow the same documents directly.

## Hard rules
- For `Art`, follow the [classic public-domain masterpieces policy](docs/CONTENT-STANDARDS.md#art--classic-public-domain-masterpieces). Verify the artwork and the exact reproduction, document rights and attribution, reject nudity or any excluded subject even in historic masterpieces, and choose a difficulty that preserves recognizability. The documented Art exception permits rights-cleared historical fine art, not general copied artwork.
- Follow the U.S. [seasonal and calendar editorial policy](docs/CONTENT-STANDARDS.md#us-seasonal-and-calendar-editorial-policy). On each production day, plan half timely (current or next 21–28 days, including customary religious holidays) and half evergreen, using actual local dates and respectful, all-ages subjects. Avoid political/ideological controversies, abortion, gun/weapon and hunting themes. Log the daily split and any exceptions; do not change scheduling or publish automatically.
- Do not handcraft guessed .goodpixel archives or change the format. Use the real generator in phillipfisher/GoodPixel, not a reimplementation. Validate using the real `goodpixel check-content`.
- Keep packages immutable; no editing/renaming/re-ID of existing official files; no reusing UUIDs. New packages in canonical generator paths only. Do not alter withdrawal history or category configuration except explicitly authorized maintainer changes.
- Work in a clean local checkout. Store original source images, batch manifests, receipts and reports outside the published tree, preferably outside the checkout or in ignored scratch. Do not commit user photos or secrets. No logos, branded characters, existing game assets or other unlicensed material. Use only rights-cleared all-ages artwork; provenance must be documented. 
- If image generation is unavailable, do not invent images, silently substitute unrelated downloaded art or claim generation. Use only authorized supplied assets or verified public-domain/CC0 reproductions specifically for Art, or report a blocker. If Codex environment cannot build the generator, report actual issue and do not publish.
- Run inventory, generation, validation, duplicate review, inspect previews, dry-run stage, real stage, then check full repository. Treat errors as blocking and check warnings. Stage only candidates accepted after visual review. Never suppress validation or change workflow rules to make a content PR pass.
- `goodpixel submit` is only for an explicitly authorized review PR, not authorization to merge. Do not bypass review. No server or MCP, no tokens in files/logs, do not request wallet keys. Never write to unrelated repositories.
- Open regular, non-draft PRs. If an older tool opens a draft, mark it ready for review yourself once local validation and visual review have passed; never ask the owner to perform this extra step. Verify the PR is open, non-draft and unmerged.
- A content PR is ready for owner review only after its actual solution gallery is visible inline in the PR description or comment. The separate Publish inline review workflow automatically handles this; limit batches to 50 puzzles, use content/ branches, and never commit preview images to the content PR. Inspect the validation artifact and gallery status. No additional hosting or credentials are needed.
- Use truthful reports: generated/accepted/rejected, difficulty/category counts computed by tool, known warnings, actual CI and PR status/URL; never fabricate output or claim published until merge verified.
- This repository-local instruction file does not itself grant permissions, connect tools, schedule tasks or configure Dot. Respect the owner's explicit task scope and platform authorization.
