"""Offline release policy checks. Run with python3 .github/scripts/docs/test_docs_release.py."""

from copy import deepcopy
from pathlib import Path
import subprocess
import tempfile
import unittest

import yaml

from docs_release import REGISTRY, affected, read_config, targets, version_only
from docs_modules import UniqueLoader, read_registry, validate

EVENT_SHA = "1" * 40


def published(tag, **extra):
    return dict({"tag_name": tag, "published_at": "2026-01-01", "draft": False, "prerelease": False}, **extra)


class RepositoryPolicy(unittest.TestCase):
    def test_main_selects_configured_trunk_components(self):
        config = read_config()
        branch = config["trunk"]["github"]["branch"]
        event = {"ref": f"refs/heads/{branch}"}
        names, ref, version = targets(config, "push", event, EVENT_SHA)
        expected = {name for name, rule in config["components"].items() if rule["source"] == "trunk"}
        self.assertEqual(set(names), expected)
        self.assertEqual((ref, version), (EVENT_SHA, ""))

    def test_main_before_assembler_move(self):
        # The workflow takes build-docs.sh from main and the assembler from the event commit.
        script = Path(__file__).with_name("build-docs.sh").resolve()
        with tempfile.TemporaryDirectory() as tmp:
            tools = Path(tmp) / "yt/docs/tools"
            tools.mkdir(parents=True)
            (tools / "docs-modules.yaml").write_text("modules: []\n")
            (tools / "assemble-modular-docs.py").write_text(
                "import sys\n"
                "assert '--public-head-preview' in sys.argv\n"
                "assert sys.argv[sys.argv.index('--registry') + 1] == 'yt/docs/tools/docs-modules.yaml'\n"
                "sys.exit(42)\n"
            )
            # Stop at the assembler, before jq, Node.js or any publication steps.
            result = subprocess.run(["bash", script, "core", EVENT_SHA, ""], cwd=tmp, capture_output=True, text=True)
            self.assertEqual(result.returncode, 42, result.stderr)


class Releases(unittest.TestCase):
    def setUp(self):
        # Keep release scenarios independent of the currently deployed policy.
        self.rules = {
            "core": {
                "source": "release_branch",
                "arcadia": {"branch": "releases/yt/stable/{version}"},
                "github": {
                    "repository": "self",
                    "branch": "stable/{version}",
                    "release_tag": "docker/ytsaurus/{version}.{patch}",
                },
            },
            "chyt": {
                "source": "release_branch",
                "arcadia": {"branch": "releases/yt/chyt/{version}"},
                "github": {
                    "repository": "self",
                    "branch": "chyt/{version}",
                    "release_tag": "chyt/{version}.{patch}",
                },
            },
            "spyt": {
                "source": "release_branch",
                "arcadia": {"branch": "releases/yt-spyt/release-{version}"},
                "github": {
                    "repository": "ytsaurus/ytsaurus-spyt",
                    "branch": "release-{version}",
                    "release_tag": "spyt/{version}.{patch}",
                    "publish_enabled": False,
                },
            },
            "yql": {"source": "trunk"},
            "flow": {"source": "trunk"},
            "flyt": {"source": "trunk"},
            "landing": {"source": "trunk"},
        }
        self.config = {
            "schema_version": 2,
            "trunk": {"arcadia": {"branch": "trunk"}, "github": {"branch": "main"}},
            "components": self.rules,
        }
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
        return targets(self.config, "push", event, EVENT_SHA, lambda: self.releases)[0]

    def release(self, tag, sha=EVENT_SHA, **extra):
        event = {"action": "published", "release": published(tag, target_commitish="main", **extra)}
        return targets(self.config, "release", event, sha)

    def test_validate_registry(self):
        validate(self.config, list(self.rules))
        with self.assertRaises(ValueError):
            validate(self.config, [*self.rules, "unknown"])
        with self.assertRaises(ValueError):
            yaml.load("yql: {}\nyql: {}", Loader=UniqueLoader)

    def test_validate_policy(self):
        with self.assertRaises(ValueError):
            validate(dict(self.config, schema_version=1), list(self.rules))
        invalid = deepcopy(self.config)
        for source in ("unknown", "branch", "release"):
            invalid["components"]["chyt"]["source"] = source
            with self.subTest(source=source), self.assertRaises(ValueError):
                validate(invalid, list(self.rules))
        for key, value in (("branch", "main"), ("release_tag", "{version}"), ("publish_enabled", "false")):
            config = deepcopy(self.config)
            config["components"]["chyt"]["github"][key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate(config, list(self.rules))

    def test_trunk(self):
        self.assertEqual(set(self.push("main")), {"yql", "flow", "flyt", "landing"})
        self.assertFalse(self.push("test"))

    def test_all_components_from_trunk(self):
        for name in self.rules:
            self.rules[name] = {"source": "trunk"}
        validate(self.config, list(self.rules))
        self.assertEqual(set(self.push("main")), set(self.rules))
        for branch, tag in (
            ("chyt/2.20", "chyt/2.20.0"),
            ("stable/25.4", "docker/ytsaurus/25.4.2"),
            ("release-2.9", "spyt/2.9.3"),
        ):
            with self.subTest(branch=branch):
                self.assertFalse(self.push(branch))
                self.assertFalse(self.release(tag)[0])

    def test_new_and_deleted_branches(self):
        self.assertFalse(self.push("chyt/2.20", created=True))
        self.assertFalse(self.push("stable/25.4", deleted=True))

    def test_unreleased(self):
        for ref in ("chyt/2.21", "chyt/2.22", "chyt/2.23", "chyt/2.24", "stable/2.20", "chyt/2.20-rc"):
            self.assertFalse(self.push(ref), ref)

    def test_stable_release_uses_branch_for_tag(self):
        self.assertEqual(self.release("chyt/2.20.0"), (["chyt"], "refs/heads/chyt/2.20", "2.20"))
        self.assertEqual(self.release("docker/ytsaurus/25.4.2"), (["core"], "refs/heads/stable/25.4", "25.4"))

    def test_one_branch_can_have_one_or_many_doc_versions(self):
        rule = self.rules["spyt"]
        # Simulate receiving these events in the product repository.
        rule["github"].update(repository="self", publish_enabled=True)
        self.releases = [published(f"spyt/2.9.{patch}") for patch in range(4)]
        for source in ("release_branch", "release_tag"):
            rule["source"] = source
            validate(self.config, list(self.rules))
            for patch in range(4):
                version = f"2.9.{patch}"
                sha = str(patch + 1) * 40
                with self.subTest(source=source, version=version):
                    expected = ("refs/heads/release-2.9", "2.9") if source == "release_branch" else (sha, version)
                    self.assertEqual(self.release(f"spyt/{version}", sha), (["spyt"], *expected))
            self.assertEqual(self.push("release-2.9"), ["spyt"] if source == "release_branch" else [])

    def test_release_tag_source_requires_the_exact_stable_patch(self):
        rule = self.rules["chyt"]
        rule["source"] = "release_tag"
        tags = [published("chyt/2.9.9"), published("chyt/2.9.10"), published("chyt/2.9.11", prerelease=True)]
        self.assertIs(version_only(rule, "2.9.9", tags), True)
        self.assertIs(version_only(rule, "2.9.10", tags), False)
        for version in ("2.9", "2.9.8", "2.9.11"):
            self.assertIsNone(version_only(rule, version, tags))
        self.assertFalse(self.release("chyt/2.9.11", prerelease=True)[0])
        self.assertFalse(self.release("chyt/2.9.11", draft=True)[0])

    def test_release_tag_source_does_not_enable_an_external_repository(self):
        rule = self.rules["spyt"]
        rule["source"] = "release_tag"
        self.assertFalse(self.release("spyt/2.9.3")[0])
        rule["github"]["publish_enabled"] = True
        with self.assertRaises(ValueError):
            validate(self.config, list(self.rules))

    def test_unrelated_or_unpublished_release(self):
        self.assertFalse(self.release("chyt/2.21.0", prerelease=True)[0])
        self.assertFalse(self.release("chyt/2.21.0", draft=True)[0])
        for tag in ("yt/chyt/controller/v0.0.18", "chyt/2.19.2-rc", "spyt/2.12.1", "flow/1.0.0"):
            self.assertFalse(self.release(tag)[0], tag)
        self.assertFalse(self.push("release-2.12"))

    def test_updates_after_release(self):
        self.assertEqual(self.push("chyt/2.19"), ["chyt"])
        self.assertEqual(self.push("stable/25.4"), ["core"])

    def test_push_is_pinned_to_the_event_commit(self):
        for branch, version in (("chyt/2.19", "2.19"), ("main", "")):
            event = {"ref": f"refs/heads/{branch}"}
            names, ref, selected_version = targets(self.config, "push", event, EVENT_SHA, lambda: self.releases)
            self.assertTrue(names)
            self.assertEqual((ref, selected_version), (EVENT_SHA, version))

    def test_late_patch_and_latest_fix(self):
        self.assertIs(version_only(self.rules["chyt"], "2.19", self.releases), True)
        self.assertIs(version_only(self.rules["chyt"], "2.20", self.releases), False)
        self.assertIsNone(version_only(self.rules["chyt"], "2.21", self.releases))
        self.assertIs(version_only(self.rules["core"], "25.4", self.releases), False)

    def test_numeric_version_order(self):
        tags = [published("chyt/2.10.0"), published("chyt/2.9.9")]
        self.assertIs(version_only(self.rules["chyt"], "2.10", tags), False)

    def test_module_and_shared_inputs(self):
        registry = read_registry(REGISTRY)

        def selected(*paths):
            return {name for name in self.push("main") if affected(name, set(paths), registry)}

        self.assertEqual(selected("yt/docs/public/yql/ru/index.md"), {"yql"})
        self.assertEqual(selected("yt/docs/public/chyt/en/index.md"), set())
        self.assertEqual(
            selected("yt/docs/public/landing/en/index.yaml", "yt/docs/common/flow/ru/a.md"), {"flow", "landing"}
        )
        self.assertEqual(selected("yt/docs/public/navigation/_assets/logo.svg"), set(self.push("main")))
        self.assertEqual(selected("yt/docs/common/presets.yaml"), set(self.push("main")))
        self.assertEqual(selected("yt/docs/public/presets.yaml"), set(self.push("main")))
        self.assertEqual(selected("yt/docs/public/config/docs-modules.yaml"), set(self.push("main")))
        self.assertEqual(selected("yt/docs/tools/build/assemble-modular-docs.py"), set(self.push("main")))
        self.assertFalse(selected("yt/docs/tools/preview/github.sh"))
        self.assertFalse(affected("chyt", {"yt/docs/public/core/ru/index.md"}, registry))

    def test_explicit_code_dependencies(self):
        registry = read_registry(REGISTRY)
        for module in registry["modules"]:
            for group in module.get("dependencies", []):
                path = group["prefix"] + "/" + group["paths"][0]
                self.assertEqual(affected(module["name"], {path}, registry), group["repository"] == "self")
                self.assertFalse(affected(module["name"], {path + ".bak"}, registry))


if __name__ == "__main__":
    unittest.main()
