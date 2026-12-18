#!/usr/bin/env python3
"""Publish inline, package-derived previews from a successful read-only validation run.

Only trusted main-branch code runs here. The downloaded artifact is data, never code.
Normal path: GitHub's native image attachments. Fallback: a review-only orphan
branch, with immutable commit-pinned PNG links; never write images to main.
"""
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
from urllib.parse import quote

REPO = os.environ["GITHUB_REPOSITORY"]
OWNER = REPO.split("/")[0]
MAX_IMAGES = 50
MAX_BYTES = 10 * 1024 * 1024
PACKAGE = re.compile(r"puzzles/[a-z0-9-]+/[a-z0-9-]+--[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\.goodpixel")
SHA = re.compile(r"[0-9a-f]{40}")
TIERS = ("beginner", "easy", "medium", "hard", "expert")


def gh(args, data=None, cwd=None, check=True):
    proc = subprocess.run(
        ["gh", *args], input=json.dumps(data) if data is not None else None,
        capture_output=True, text=True, cwd=cwd, timeout=180, check=False,
    )
    if check and proc.returncode:
        # Do not emit token-bearing debug output, raw metadata, or arbitrary artifact paths.
        raise RuntimeError(f"GitHub CLI failed ({proc.returncode}): {' '.join(args[:2])}")
    return proc


def api(path, data=None, optional=False):
    args = ["api", path]
    if data is not None:
        args += ["--method", "POST", "--input", "-"]
    p = gh(args, data=data, check=not optional)
    if p.returncode:
        return None
    return json.loads(p.stdout)


def pages(path):
    return [item for page in json.loads(gh(["api", path, "--paginate", "--slurp"]).stdout)
            for item in page]


def locate(run):
    if not (run.get("event") == "pull_request" and run.get("conclusion") == "success"
            and run.get("status") == "completed" and run.get("path") == ".github/workflows/validate-content.yml"
            and (run.get("head_repository") or {}).get("full_name", "").lower() == REPO.lower()
            and SHA.fullmatch(run.get("head_sha", ""))
            and run.get("head_branch", "").startswith("content/")):
        return None
    head = quote(f"{OWNER}:{run['head_branch']}", safe="")
    matches = pages(f"repos/{REPO}/pulls?state=all&head={head}&per_page=100")
    for pr in matches:
        if (pr["head"]["sha"] == run["head_sha"] and pr["base"]["ref"] == "main"
                and (pr["head"].get("repo") or {}).get("full_name", "").lower() == REPO.lower()
                and (pr["state"] == "open" or pr.get("merged_at"))):
            files = pages(f"repos/{REPO}/pulls/{pr['number']}/files?per_page=100")
            # This privileged publisher handles content-only PRs, not workflow/code changes.
            added = []
            for f in files:
                if f["status"] == "added" and PACKAGE.fullmatch(f["filename"]):
                    added.append(f["filename"])
                elif not (f["filename"] == "withdrawn.json" and f["status"] == "modified"):
                    return None
            if not added:
                return None
            if len(added) > MAX_IMAGES:
                raise RuntimeError("Split content PRs into batches of at most 50 puzzles.")
            return pr, set(added)
    return None


def review_data(directory, expected):
    report_file = directory / "report.json"
    if report_file.is_symlink() or report_file.stat().st_size > 10 * 1024 * 1024:
        raise RuntimeError("Invalid report file.")
    report = json.loads(report_file.read_text())
    if report.get("success") is not True:
        raise RuntimeError("Validation report did not pass.")
    result = report["result"]
    rows = result["added"]
    if len(rows) != len(expected) or {r["path"] for r in rows} != expected:
        raise RuntimeError("Artifact does not match the pull request's added packages.")
    previews = directory / "previews"
    if previews.is_symlink() or not previews.is_dir():
        raise RuntimeError("Missing or invalid preview folder.")
    images = []
    for row in rows:
        if row.get("valid") is not True or row.get("difficulty") not in TIERS:
            raise RuntimeError("Invalid puzzle metadata in report.")
        for field in ("width", "height", "colors"):
            if type(row.get(field)) is not int or not 1 <= row[field] <= 4096:
                raise RuntimeError("Invalid image metadata.")
        name = Path(row["path"]).stem + ".solution.png"
        path = previews / name
        if path.is_symlink() or not path.is_file() or not 24 <= path.stat().st_size <= MAX_BYTES:
            raise RuntimeError("Missing or invalid PNG preview.")
        with path.open("rb") as f:
            header = f.read(24)
        if header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
            raise RuntimeError("Preview is not a PNG.")
        w, h = struct.unpack(">II", header[16:24])
        if not (1 <= w <= 4096 and 1 <= h <= 4096):
            raise RuntimeError("Preview dimensions are out of bounds.")
        images.append((row, name, path))
    return sorted(images, key=lambda r: (TIERS.index(r[0]["difficulty"]), r[0]["path"]))


def escape(text):
    # Encode all punctuation, preventing Markdown/HTML or mention injection from package titles.
    return "".join(c if c.isalnum() or c == " " else f"&#{ord(c)};" for c in str(text)[:80])


def marker(head):
    return f"<!-- goodpixel-review:{head} -->"


def markdown(images, head, run, link, fallback=False):
    body = [marker(head), "## Puzzle previews", "",
            f"**Validation passed** · {len(images)} new puzzles · "
            f"[Validation report, numbered grids and legends]({run['html_url']})", "",
            "Click any completed image to view it at full resolution.", ""]
    for tier in TIERS:
        group = [item for item in images if item[0]["difficulty"] == tier]
        if not group:
            continue
        body += [f"### {tier.title()}", "", "| Puzzle | Puzzle |", "| --- | --- |"]
        for i in range(0, len(group), 2):
            cells = []
            for row, name, _ in group[i:i + 2]:
                cells.append(f"**{escape(row['name'])}** — {row['width']}×{row['height']}, "
                             f"{row['colors']} colors<br>![Solution]({link(name)})")
            body.append("| " + " | ".join(cells + [""] * (2 - len(cells))) + " |")
        body.append("")
    if fallback:
        body += ["Preview images are hosted on a separate, review-only Git ref. "
                 "They never enter the published content branch.", ""]
    return "\n".join(body)


def complete_gallery(pr, expected, head):
    body = pr.get("body") or ""
    if "<!-- goodpixel-inline-gallery -->" in body and body.count("https://github.com/user-attachments/assets/") >= expected:
        return True
    for comment in pages(f"repos/{REPO}/issues/{pr['number']}/comments?per_page=100"):
        b = comment.get("body") or ""
        if marker(head) in b and (b.count("https://github.com/user-attachments/assets/") +
                                  b.count(f"https://raw.githubusercontent.com/{REPO}/")) >= expected:
            return True
    return False


def blob_sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data, usedforsecurity=False).hexdigest()


def fallback_ref(images, number, head):
    # Standalone ref; no ancestry or merge into main. Reuse on reruns; verify exact blobs.
    branch = f"review-previews/pr-{number}-{head}"
    ref_path = f"repos/{REPO}/git/ref/heads/{branch}"
    expected = {name: blob_sha(path.read_bytes()) for _, name, path in images}
    existing = api(ref_path, optional=True)
    if existing is None:
        entries = []
        for _, name, path in images:
            data = path.read_bytes()
            blob = api(f"repos/{REPO}/git/blobs", {"encoding": "base64", "content": base64.b64encode(data).decode()})
            if blob["sha"] != expected[name]:
                raise RuntimeError("Uploaded preview hash mismatch.")
            entries.append({"path": name, "mode": "100644", "type": "blob", "sha": blob["sha"]})
        tree = api(f"repos/{REPO}/git/trees", {"tree": entries})
        commit = api(f"repos/{REPO}/git/commits", {"message": f"Review-only previews for PR #{number} ({head[:12]})",
                                               "tree": tree["sha"], "parents": []})
        try:
            api(f"repos/{REPO}/git/refs", {"ref": f"refs/heads/{branch}", "sha": commit["sha"]})
        except RuntimeError:
            # A concurrent run may have created the deterministic ref already.
            if api(ref_path, optional=True) is None:
                raise
        existing = api(ref_path)
    sha = existing["object"]["sha"]
    if not SHA.fullmatch(sha):
        raise RuntimeError("Invalid fallback commit SHA.")
    commit = api(f"repos/{REPO}/git/commits/{sha}")
    tree = api(f"repos/{REPO}/git/trees/{commit['tree']['sha']}")
    actual = {item["path"]: item["sha"] for item in tree["tree"] if item["type"] == "blob"}
    if actual != expected or len(tree["tree"]) != len(expected) or commit["parents"]:
        raise RuntimeError("Existing review-only ref does not contain the expected exact previews.")
    return sha


def publish(run, pr, expected):
    head = run["head_sha"]
    number = pr["number"]
    if complete_gallery(pr, len(expected), head):
        print(f"PR #{number}: gallery already present.")
        return
    artifacts = api(f"repos/{REPO}/actions/runs/{run['id']}/artifacts?name=content-review")["artifacts"]
    candidates = [a for a in artifacts if a["name"] == "content-review" and not a["expired"]]
    if len(candidates) != 1 or candidates[0]["size_in_bytes"] > 100 * 1024 * 1024:
        raise RuntimeError("Expected a single non-expired content-review artifact within size budget.")
    with tempfile.TemporaryDirectory(prefix="goodpixel-review-") as temp:
        directory = Path(temp)
        gh(["run", "download", str(run["id"]), "--repo", REPO, "--name", "content-review", "--dir", temp])
        images = review_data(directory, expected)
        current = api(f"repos/{REPO}/pulls/{number}")
        if current["head"]["sha"] != head or (current["state"] != "open" and not current.get("merged_at")):
            print(f"PR #{number}: head changed or closed without merge; skipping stale preview.")
            return
        if complete_gallery(current, len(expected), head):
            return
        body_file = directory / "gallery.md"
        body_file.write_text(markdown(images, head, run, lambda n: f"./previews/{n}"))
        args = ["pr", "comment", str(number), "--repo", REPO, "--body-file", "gallery.md"]
        for _, name, _ in images:
            args += ["--attach", f"previews/{name}"]
        native = gh(args, cwd=temp, check=False)
        if complete_gallery(current, len(expected), head):
            print(f"PR #{number}: native GitHub attachment gallery posted.")
            return
        print(f"PR #{number}: native attachment did not produce a complete gallery (exit {native.returncode}); using GitHub-hosted review-only ref.")
        sha = fallback_ref(images, number, head)
        current = api(f"repos/{REPO}/pulls/{number}")
        if current["head"]["sha"] != head or (current["state"] != "open" and not current.get("merged_at")):
            print(f"PR #{number}: head changed; skipping stale gallery.")
            return
        if not complete_gallery(current, len(expected), head):
            comment = markdown(images, head, run,
                               lambda n: f"https://raw.githubusercontent.com/{REPO}/{sha}/{n}", fallback=True)
            api(f"repos/{REPO}/issues/{number}/comments", {"body": comment})
        if not complete_gallery(current, len(expected), head):
            raise RuntimeError("Inline gallery comment could not be verified.")
        print(f"PR #{number}: review-only gallery posted and verified.")


def main():
    run_id = os.environ.get("REVIEW_RUN_ID", "")
    if run_id:
        if not run_id.isdecimal():
            raise RuntimeError("Invalid run ID.")
        runs = [api(f"repos/{REPO}/actions/runs/{run_id}")]
    else:
        # On an infrastructure change, catch up the most recent content PR; manual backfill can select any run.
        runs = api(f"repos/{REPO}/actions/workflows/validate-content.yml/runs?event=pull_request&status=success&per_page=30")["workflow_runs"]
    for run in runs:
        found = locate(run)
        if found:
            publish(run, *found)
            return
    print("No eligible successful same-repository content-only pull request found.")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, OSError, ValueError, KeyError, subprocess.TimeoutExpired) as exc:
        print(f"::error::{exc}", file=sys.stderr)
        sys.exit(1)
