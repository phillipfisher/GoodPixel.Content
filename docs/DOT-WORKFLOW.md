# Dot / ChatGPT content production

## One-time setup

1. Give Dot access to the authorized GitHub repository and a Codex cloud environment with .NET SDK, Git, and access to the generator source. Do not assume access merely because the files exist; verify it.
2. Point Dot at this repository and AGENTS.md. Codex can also use the repository-local skill `goodpixel-content` when repo-local skills are supported. For a ChatGPT/Dot surface where the skill is not automatically loaded, explicitly tell the agent to read these docs. No separate installed skill or MCP server is required.
3. Follow [PUBLISHING.md](PUBLISHING.md) to build the pinned real CLI. Verify `goodpixel --version` and run the content check. Test image-generation access and ability to materialize its output in the task's workspace. If image generation is unavailable, request rights-cleared source art or use an authorized separate task; never fake it.
4. First run: five candidates (one per difficulty) to prove end-to-end generation, visual review, staging, and optional regular PR. After successful review, an ongoing assignment can use a suggested 25 candidates per week. No recurring task is created just by this file.

## Repeatable workflow

Work in fresh scratch directories with current default branch and unique review branch. Read categories.json and withdrawals. Use the exact CLI described in PUBLISHING.md. Read current generator help/CLI reference if environment differs.

### Plan today's artwork first

Before generating images, read the [U.S. seasonal and calendar editorial policy](CONTENT-STANDARDS.md#us-seasonal-and-calendar-editorial-policy). Check the current U.S. date and upcoming 21–28 days, verifying moving holidays and event dates when needed. Plan approximately half today's images around relevant holidays (including customary religious holidays), seasons and positive cultural events; the other half are evergreen. Use the retail-style lead-in (Christmas focus starts after Thanksgiving). Avoid divisive issues and the excluded subjects listed in the policy. Inspect inventory and pending PRs, keep the target tier/category mix, and use seasonal tags to cross-reference subjects without changing categories.

Keep a short planning list in scratch of date, planned timely/evergreen counts, each timely subject's occasion and its relevant date or season, and verified calendar/event references as applicable. After art and package review, include the daily split, occasions, actual accepted counts, rejected/replaced subjects and any reason the 50/50 target differs in the PR description (or local report if not submitting). Example for a ten-puzzle batch in mid-December: five timely designs (a Nativity scene, Christmas ornaments, a snowy village, a winter animal and New Year's confetti) and five varied evergreen designs. Do not use the example as a fixed daily list.

### Classic Art sourcing

For `Art`, follow the dedicated [classic public-domain masterpieces policy](CONTENT-STANDARDS.md#art--classic-public-domain-masterpieces). Source real historical artworks from museum/collection open-access records, verify the work and digital reproduction rights, and reject unsuitable originals rather than cropping or censoring them. Document title, artist/life dates, artwork date, source page and image URL, rights evidence, actual difficulty and visual/suitability review. Use no Beginner unless the work stays unmistakable at that grid size. Prefer Medium, Hard and Expert; Easy only when proven recognizable. A special owner-requested Art batch may override seasonal and tier targets. Review every solution against the original. Keep rights-cleared source downloads in scratch and use the pinned CLI.

### Generate and validate

```bash
# Run from scratch parent directory with goodpixel function/tool ready.
goodpixel inventory content/puzzles --recursive --json > inventory.json

# Generate ORIGINAL source artwork separately (or verified public-domain Art reproductions), and write batch.json with source paths,
# name, category, tags, difficulty/custom dimensions, and notes for provenance.
# docs/batch.example.json is an illustrative template, NOT runnable inputs.
goodpixel batch batch.json --output-dir staged --preview-dir review --json --non-interactive > batch-report.json

goodpixel validate staged --recursive --against content/puzzles --json > validate-report.json
goodpixel duplicates staged --against content/puzzles --json > duplicates-report.json

# Visually inspect every actual solution and numbered preview; drop/fix failures and weak
# work, then revalidate. Do not stage until tools and visual review succeed.
goodpixel stage staged --repo-dir content --dry-run --json
goodpixel stage staged --repo-dir content --json
goodpixel check-content content --json
```

Record actual difficulty rather than requested tier. Review all duplicate findings against current library and between candidates; preserve intentional variants only with explanation. Work outside content checkout until stage; never commit source images or temporary reports. The batch tool's receipt file lets identical reruns use the same identity; preserve it in scratch for retry. Never blindly retry a failed submit — check branch/PR status first.

When explicitly authorized for a **regular, non-draft review PR**, use a unique branch name and a PR description with real source/rights notes for every package, actual tier and review findings. Example (replace N, date, and the body):

```bash
goodpixel submit --repo-dir content --branch content/2026-12-18-batch-01 \
  --title "Add N reviewed candidate puzzles" --body "Actual provenance and review notes..." --dry-run --json
goodpixel submit --repo-dir content --branch content/2026-12-18-batch-01 \
  --title "Add N reviewed candidate puzzles" --body "Actual provenance and review notes..." --json
```

Only do this when authenticated and authorized. The pinned authoring generator opens regular, non-draft PRs. If using the GitHub connector to submit, create the PR with draft=false. If a legacy CLI opens a draft, run `gh pr ready <PR-URL>` (or use the GitHub connector to mark it ready) after successful local validation and visual review. Verify the PR is open, non-draft and unmerged. Do not leave the owner a draft-to-ready step. Never auto-merge or push official packages directly to main.

**Inline image review (required):** after the PR opens, the read-only `Validate content` workflow builds the actual package previews, then `Publish inline review` renders a clickable solution gallery directly in a PR comment. It first tries GitHub's native attachment facility; if the Actions credential cannot attach files, it uses a commit-pinned, review-only Git ref (never `main`). The exact numbered images and legends remain in the validation artifact. Do not commit PNGs to the content PR or create a separate gallery yourself. Limit each PR to 50 puzzles (25 recommended); use the existing review branch naming convention `content/…`. Wait for the publisher and verify inline previews appear in the conversation before declaring the batch ready for review. If the publisher fails, report the workflow run link and retry via **Actions → Publish inline review → Run workflow** using the successful validator run ID. Never falsely report previews or approve/merge the batch. Connector-only submission is supported because the publisher runs in GitHub independently of Dot's local CLI.

If a newer generator with `submit --attach-previews` and a recent, authenticated GitHub CLI are available, the optional flag adds the gallery directly to the PR description. The automated publisher detects a complete native gallery and skips duplicate posting. Without attachment support, submit normally—the automatic comment is preferred. If auth fails, stop the remote action and return validated local candidate/report. If incomplete stage/check fails, fix or abandon candidate batch, not validator. Review CI results/artifacts if accessible; report actual status. Initial GitHub content check may be valid with zero packages.

## Copy/paste instruction for your Dot

> Take ongoing responsibility for the Good Pixel content library at https://github.com/phillipfisher/GoodPixel.Content. Read AGENTS.md, the goodpixel-content repository skill, docs/DOT-WORKFLOW.md, docs/CONTENT-STANDARDS.md, and docs/PUBLISHING.md before each batch. Use a Codex task/environment when tools or file processing require it.
>
> Start with an end-to-end trial of five original, family-friendly puzzles (one per difficulty). Use the pinned GoodPixel.Generator CLI to construct and validate genuine .goodpixel files. Inventory the official library, vary the subject and difficulty, check duplicates, visually review actual generated previews, and retain only work that meets the standards. Record source provenance. For a successful trial, propose a regular, non-draft pull request for my approval if I authorize GitHub write access. Never merge or publish directly.
>
> After I confirm the first trial is successful, aim to prepare 25 new high-quality candidates per week, with actual target mix approximately 20% Beginner, 25% Easy, 25% Medium, 20% Hard, 10% Expert, adjusted for gaps in the library. Prioritize quality rather than forcing the count. Avoid duplicating pending or published content. Bring the batch to me for review in a regular, non-draft PR, with the actual rendered solution gallery visible inline in the PR (verify the Publish inline review workflow or native attachments). For each production day, check the U.S. calendar and follow the seasonal and calendar editorial policy in CONTENT-STANDARDS.md: roughly half of the new images should anticipate or celebrate relevant holidays, seasons and family-friendly events over the next 21–28 days, with the other half evergreen. Include customary religious holidays; avoid divisive topics and prohibited subjects. Report planned and accepted timely/evergreen counts, relevant occasions, any quota exceptions, accepted/rejected counts, actual tiers/categories, warnings, CI status, and links only when verified.
>
> For Art, obey the dedicated public-domain masterpiece sourcing, suitability, and recognizability rules; never include nudity or an excluded theme merely because a work is famous. Do not generate copyrighted character art, upload private images, create another server, expose credentials, incur extra paid API costs, or claim success for missing tools/failed validation. If image generation, the generator, or GitHub write permission is unavailable, complete whatever safe work is possible and tell me the blocker.

The cadence, batch size and actual authorization are owner decisions. This prompt does not activate a schedule or grant permissions by itself.
