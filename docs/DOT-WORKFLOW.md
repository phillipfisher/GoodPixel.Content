# Dot / ChatGPT content production

## One-time setup

1. Give Dot access to the authorized GitHub repository and a Codex cloud environment with .NET SDK, Git, and access to the generator source. Do not assume access merely because the files exist; verify it.
2. Point Dot at this repository and AGENTS.md. Codex can also use the repository-local skill `goodpixel-content` when repo-local skills are supported. For a ChatGPT/Dot surface where the skill is not automatically loaded, explicitly tell the agent to read these docs. No separate installed skill or MCP server is required.
3. Follow [PUBLISHING.md](PUBLISHING.md) to build the pinned real CLI. Verify `goodpixel --version` and run the content check. Test image-generation access and ability to materialize its output in the task's workspace. If image generation is unavailable, request rights-cleared source art or use an authorized separate task; never fake it.
4. First run: five candidates (one per difficulty) to prove end-to-end generation, visual review, staging, and optional draft PR. After successful review, an ongoing assignment can use a suggested 25 candidates per week. No recurring task is created just by this file.

## Repeatable workflow

Work in fresh scratch directories with current default branch and unique review branch. Read categories.json and withdrawals. Use the exact CLI described in PUBLISHING.md. Read current generator help/CLI reference if environment differs.

```bash
# Run from scratch parent directory with goodpixel function/tool ready.
goodpixel inventory content/puzzles --recursive --json > inventory.json

# Generate ORIGINAL source artwork separately, and write batch.json with source paths,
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

When explicitly authorized for a **draft review PR**, use a unique branch name and a PR description with real source/rights notes for every package, actual tier and review findings. Example (replace N, date, and the body):

```bash
goodpixel submit --repo-dir content --branch content/2026-12-18-batch-01 \
  --title "Add N reviewed candidate puzzles" --body "Actual provenance and review notes..." --dry-run --json
goodpixel submit --repo-dir content --branch content/2026-12-18-batch-01 \
  --title "Add N reviewed candidate puzzles" --body "Actual provenance and review notes..." --json
```

Only do this when authenticated and authorized. The generator opens draft PRs; do not auto-merge or push official packages directly to main. If auth fails, stop the remote action and return validated local candidate/report. If incomplete stage/check fails, fix or abandon candidate batch, not validator. Review CI results/artifacts if accessible; report actual status. Initial GitHub content check may be valid with zero packages.

## Copy/paste instruction for your Dot

> Take ongoing responsibility for the Good Pixel content library at https://github.com/phillipfisher/GoodPixel.Content. Read AGENTS.md, the goodpixel-content repository skill, docs/DOT-WORKFLOW.md, docs/CONTENT-STANDARDS.md, and docs/PUBLISHING.md before each batch. Use a Codex task/environment when tools or file processing require it.
>
> Start with an end-to-end trial of five original, family-friendly puzzles (one per difficulty). Use the pinned GoodPixel.Generator CLI to construct and validate genuine .goodpixel files. Inventory the official library, vary the subject and difficulty, check duplicates, visually review actual generated previews, and retain only work that meets the standards. Record source provenance. For a successful trial, propose a draft pull request for my approval if I authorize GitHub write access. Never merge or publish directly.
>
> After I confirm the first trial is successful, aim to prepare 25 new high-quality candidates per week, with actual target mix approximately 20% Beginner, 25% Easy, 25% Medium, 20% Hard, 10% Expert, adjusted for gaps in the library. Prioritize quality rather than forcing the count. Avoid duplicating pending or published content. Bring the batch to me for review in a draft PR. Report accepted/rejected counts, actual tiers/categories, warnings, CI status, and links only when verified.
>
> Do not generate copyrighted character art, upload private images, create another server, expose credentials, incur extra paid API costs, or claim success for missing tools/failed validation. If image generation, the generator, or GitHub write permission is unavailable, complete whatever safe work is possible and tell me the blocker.

The cadence, batch size and actual authorization are owner decisions. This prompt does not activate a schedule or grant permissions by itself.
