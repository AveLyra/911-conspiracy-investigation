import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "lfs_policy.py"
spec = importlib.util.spec_from_file_location("lfs_policy", SCRIPT)
policy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(policy)
OID = "a" * 64


def ptr(size):
    return f"version https://git-lfs.github.com/spec/v1\noid sha256:{OID}\nsize {size}\n"


class PolicyTests(unittest.TestCase):
    def test_inclusive_decimal_boundary(self):
        self.assertIsNotNone(policy.violation("roryscot/example", 1_749_999_999))
        self.assertIsNotNone(policy.violation("roryscot/example", 1_750_000_000))
        self.assertIsNone(policy.violation("roryscot/example", 1_750_000_001))

    def test_wargames_routing(self):
        self.assertIsNotNone(policy.violation("roryscot/war-games", policy.LIMIT + 1))
        self.assertIsNone(policy.violation("humanifest-bot/war-games", policy.LIMIT + 1))
        self.assertIsNotNone(policy.violation("humanifest-bot/war-games", policy.LIMIT))

    def test_pointer_formats(self):
        self.assertEqual(policy.pointer(ptr(3)), (OID, 3))
        self.assertEqual(policy.pointer(ptr(3).replace("\n", "\r\n")), (OID, 3))
        self.assertEqual(policy.pointer(ptr(3).replace("git-lfs.github.com", "hawser.github.com")), (OID, 3))
        self.assertIsNone(policy.pointer("ordinary text\n"))
        self.assertIsNone(policy.pointer(None))

    def test_malformed_fails_closed(self):
        for text in (ptr(3).replace(OID, "bad"), ptr(3) + "size 4\n", ptr(3) + "unexpected\n"):
            with self.assertRaises(ValueError):
                policy.pointer(text)
            self.assertIn("malformed", policy.inspect("a/b", "file", text))

    def test_changed_regular_files_only(self):
        old = {"same": ("100644", "a", 5), "renamed": ("100644", "b", 8)}
        new = {"same": old["same"], "new": ("100644", "b", 8),
               "link": ("120000", "c", 8), "large": ("100644", "d", 1025),
               "executable": ("100755", "e", 1024)}
        self.assertEqual(set(policy.changed_candidates(old, new)), {("new", "b"), ("executable", "e")})

    def test_full_and_incremental(self):
        class Fake:
            def __init__(self, *_): pass
            def tree(self, ref):
                return {"old": ("100644", "a", 100)} if ref == "base" else {
                    "old": ("100644", "a", 100), "new": ("100644", "b", 100)}
            def blobs(self, shas): return {sha: ptr(1) for sha in shas}
            def default_tip(self): return "base"
            def compare_candidates(self, base, head): return None
        with patch.object(policy, "GitHub", Fake):
            issues, count = policy.github_check("a/b", "base", "head")
            self.assertEqual(count, 1)
            self.assertEqual(len(issues), 1)
            issues, count = policy.github_check("a/b", "base", "head", full=True)
            self.assertEqual(count, 2)
            self.assertEqual(len(issues), 2)
            issues, count = policy.github_check("a/b", "0" * 40, "head")
            self.assertEqual(count, 1)

    def test_compare_fast_path_and_fallback(self):
        api = policy.GitHub("a/b", "test")
        files = [{"filename": "new", "sha": "a", "status": "added"},
                 {"filename": "removed", "sha": "b", "status": "removed"},
                 {"filename": "large", "sha": "c", "status": "modified"}]
        with patch.object(api, "request", return_value={"status": "ahead", "files": files}), \
             patch.object(api, "objects", return_value={
                 "a": {"__typename": "Blob", "byteSize": 100},
                 "c": {"__typename": "Blob", "byteSize": 2000}}):
            self.assertEqual(api.compare_candidates("base", "head"), [("new", "a")])
        with patch.object(api, "request", return_value={"status": "diverged", "files": []}):
            self.assertIsNone(api.compare_candidates("base", "head"))
        with patch.object(api, "request", return_value={"status": "ahead", "files": files * 100}):
            self.assertIsNone(api.compare_candidates("base", "head"))


if __name__ == "__main__":
    unittest.main()
