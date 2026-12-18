import importlib.util
import json
import os
from pathlib import Path
import struct
import tempfile
import unittest
from unittest.mock import patch

os.environ.setdefault("GITHUB_REPOSITORY", "phillipfisher/GoodPixel.Content")
spec = importlib.util.spec_from_file_location("review", Path(__file__).with_name("publish-review.py"))
review = importlib.util.module_from_spec(spec)
spec.loader.exec_module(review)

PATH = "puzzles/animals/fox--12345678-1234-1234-1234-123456789abc.goodpixel"
HEAD = "a" * 40
ROW = {"path": PATH, "valid": True, "difficulty": "beginner", "name": "Fox | @user <img>",
       "width": 16, "height": 16, "colors": 5}
# Only a syntactically valid header is needed for the bounded-header test.
HEADER = b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR" + struct.pack(">II", 512, 512)


class ReviewTests(unittest.TestCase):
    def test_report_exactly_matches_expected_packages(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "previews").mkdir()
            (root / "report.json").write_text(json.dumps({"success": True, "result": {"added": [ROW]}}))
            png = root / "previews" / (Path(PATH).stem + ".solution.png")
            png.write_bytes(HEADER)
            images = review.review_data(root, {PATH})
            body = review.markdown(images, HEAD, {"html_url": "https://github.com/example/actions/runs/1"}, lambda n: "./" + n)
            self.assertIn("16×16, 5 colors", body)
            self.assertIn("![Solution](./", body)
            self.assertNotIn("@user", body)
            self.assertNotIn("<img>", body)
            with self.assertRaises(RuntimeError):
                review.review_data(root, {"other.goodpixel"})
            png.write_bytes(b"x" * 24)
            with self.assertRaises(RuntimeError):
                review.review_data(root, {PATH})

    def test_reject_forks_and_workflow_changes(self):
        run = {"event": "pull_request", "status": "completed", "conclusion": "success",
               "path": ".github/workflows/validate-content.yml", "head_repository": {"full_name": review.REPO},
               "head_sha": HEAD, "head_branch": "content/test"}
        pr = {"number": 1, "state": "open", "head": {"sha": HEAD, "repo": {"full_name": review.REPO}},
              "base": {"ref": "main"}}
        with patch.object(review, "pages", side_effect=[[pr], [{"status": "added", "filename": PATH}]]):
            self.assertEqual(review.locate(run), (pr, {PATH}))
        with patch.object(review, "pages", side_effect=[[pr], [{"status": "modified", "filename": ".github/workflows/validate-content.yml"}]]):
            self.assertIsNone(review.locate(run))
        self.assertIsNone(review.locate(dict(run, head_repository={"full_name": "other/fork"})))
        with patch.object(review, "pages", return_value=[dict(pr, head={"sha": "b" * 40})]):
            self.assertIsNone(review.locate(run))

    def test_fallback_bare_commit_and_exact_blob_verification(self):
        with tempfile.TemporaryDirectory() as temp:
            png = Path(temp) / "fox.png"
            png.write_bytes(HEADER)
            sha = review.blob_sha(HEADER)
            tree = "b" * 40
            commit = "c" * 40
            responses = [None, {"sha": sha}, {"sha": tree}, {"sha": commit}, {},
                         {"object": {"sha": commit}}, {"tree": {"sha": tree}, "parents": []},
                         {"tree": [{"path": "fox.png", "sha": sha, "type": "blob"}]}]
            with patch.object(review, "api", side_effect=responses) as api:
                self.assertEqual(review.fallback_ref([(ROW, "fox.png", png)], 1, HEAD), commit)
                self.assertEqual(api.call_args_list[3].args[1]["parents"], [])
                self.assertTrue(api.call_args_list[4].args[1]["ref"].startswith("refs/heads/review-previews/pr-1-"))

    def test_existing_gallery_detection(self):
        pr = {"number": 1, "body": "<!-- goodpixel-inline-gallery -->\n![Solution](https://github.com/user-attachments/assets/123)"}
        self.assertTrue(review.complete_gallery(pr, 1, HEAD))
        with patch.object(review, "pages", return_value=[]):
            self.assertFalse(review.complete_gallery(pr, 2, HEAD))
        with patch.object(review, "pages", return_value=[{"body": review.marker(HEAD) + f"\n![Solution](https://raw.githubusercontent.com/{review.REPO}/abc/fox.png)"}]):
            self.assertTrue(review.complete_gallery({"number": 1}, 1, HEAD))


if __name__ == "__main__":
    unittest.main()
