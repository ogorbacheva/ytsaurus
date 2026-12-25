"""Offline release policy checks. Run with python3 -m unittest discover -s .github/scripts -p test_docs_release.py."""
from copy import deepcopy
from pathlib import Path
import tempfile
import unittest

import yaml

from docs_release import ROOT, UniqueLoader, affected, read_config, targets, validate, version_only


def published(tag, **extra):
    return dict({"tag_name": tag, "published_at": "2026-01-01", "draft": False, "prerelease": False}, **extra)


class Releases(unittest.TestCase):
    def setUp(self):
        self.config = read_config()
        self.rules = self.config["components"]
        self.releases = [
            published("chyt/2.20.0"),
            published("chyt/2.19.3"),
            published("chyt/2.21.0", prerelease=True),
            published("chyt/2.22.0", draft=True),
            published("chyt/2.23.0", published_at=None),
            published("chyt/2.24.0-rc1"),
            published("docker/ytsaurus/25.4.2"),
        ]

    def push(self, branch, **flags):
        event = dict(flags, ref=f"refs/heads/{branch}")
        return targets(self.config, "push", event, lambda: self.releases)[0]

    def release(self, tag, **extra):
        event = {"action": "published", "release": published(tag, target_commitish="main", **extra)}
        return targets(self.config, "release", event)

    def test_validate_registry(self):
        with self.assertRaises(ValueError):
            validate(self.config, [*self.rules, "unknown"])
        with self.assertRaises(ValueError):
            yaml.load("yql: {}\nyql: {}", Loader=UniqueLoader)

    def test_validate_policy(self):
        for key, value in (("branch", "main"), ("release_tag", "{version}"), ("publish_enabled", "false")):
            config = deepcopy(self.config)
            config["components"]["chyt"]["github"][key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate(config, list(self.rules))

    def test_trunk(self):
        self.assertTrue({"yql", "flow", "flyt", "landing"} <= set(self.push("main")))
        self.assertFalse(self.push("test"))

    def test_new_and_deleted_branches(self):
        self.assertFalse(self.push("chyt/2.20", created=True))
        self.assertFalse(self.push("stable/25.4", deleted=True))

    def test_unreleased(self):
        for ref in ("chyt/2.21", "chyt/2.22", "chyt/2.23", "chyt/2.24", "stable/2.20", "chyt/2.20-rc"):
            self.assertFalse(self.push(ref), ref)

    def test_stable_release_uses_branch_for_tag(self):
        self.assertEqual(self.release("chyt/2.20.0"), (["chyt"], "chyt/2.20", "2.20"))
        self.assertEqual(self.release("docker/ytsaurus/25.4.2"), (["core"], "stable/25.4", "25.4"))

    def test_unrelated_or_unpublished_release(self):
        self.assertFalse(self.release("chyt/2.21.0", prerelease=True)[0])
        self.assertFalse(self.release("chyt/2.21.0", draft=True)[0])
        for tag in ("yt/chyt/controller/v0.0.18", "chyt/2.19.2-rc", "spyt/2.12.1", "flow/1.0.0"):
            self.assertFalse(self.release(tag)[0], tag)
        self.assertFalse(self.push("release-2.12"))

    def test_updates_after_release(self):
        self.assertEqual(self.push("chyt/2.19"), ["chyt"])
        self.assertEqual(self.push("stable/25.4"), ["core"])

    def test_late_patch_and_latest_fix(self):
        self.assertIs(version_only(self.rules["chyt"], "2.19", self.releases), True)
        self.assertIs(version_only(self.rules["chyt"], "2.20", self.releases), False)
        self.assertIsNone(version_only(self.rules["chyt"], "2.21", self.releases))
        self.assertIs(version_only(self.rules["core"], "25.4", self.releases), False)

    def test_numeric_version_order(self):
        tags = [published("chyt/2.10.0"), published("chyt/2.9.9")]
        self.assertIs(version_only(self.rules["chyt"], "2.10", tags), False)

    def test_module_and_shared_inputs(self):
        def selected(*paths):
            return {name for name in self.push("main") if affected(name, set(paths), ROOT)}

        self.assertEqual(selected("yt/docs/public/yql/ru/index.md"), {"yql"})
        self.assertEqual(selected("yt/docs/public/chyt/en/index.md"), set())
        self.assertEqual(selected("yt/docs/public/landing/en/index.yaml", "yt/docs/common/flow/ru/a.md"),
                         {"flow", "landing"})
        self.assertEqual(selected("yt/docs/public/navigation/_assets/logo.svg"), set(self.push("main")))
        self.assertEqual(selected("yt/docs/public/config/presets.yaml"), set(self.push("main")))
        self.assertEqual(selected("yt/docs/public/config/releases.yaml"), set())
        self.assertFalse(affected("chyt", {"yt/docs/public/core/ru/index.md"}, ROOT))

    def test_embedded_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            module = root / "yt/docs/public/flow/ru"
            module.mkdir(parents=True)
            (module / "guide.md").write_text("{% code '/yt/yt/flow/examples/foo.go' lang='go' %}\n")
            self.assertTrue(affected("flow", {"yt/yt/flow/examples/foo.go"}, root))
            self.assertFalse(affected("flow", {"yt/yt/flow/examples/unrelated.go"}, root))


if __name__ == "__main__":
    unittest.main()
