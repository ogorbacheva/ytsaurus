"""Offline checks for the GitHub version updater."""

from contextlib import redirect_stdout
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from docs_release import list_releases
from update_docs_versions import navigation, replace_versions, sync, version_updates


def release(tag, **extra):
    return dict({"tag_name": tag, "published_at": "2026-01-01", "draft": False, "prerelease": False}, **extra)


def tracked(name, version, prefix, repository="org/project"):
    return {
        "name": name,
        "docs_version": version,
        "docs_version_source": {"repository": repository, "tag_prefix": prefix},
    }


class HeaderVersions(unittest.TestCase):
    def test_published_releases_only_and_numeric_comparison(self):
        releases = [
            release("chyt/2.9.9"),
            release("chyt/2.10.1"),
            release("chyt/2.11.0", draft=True),
            release("chyt/2.12.0", prerelease=True),
            release("chyt/2.13.0", published_at=None),
            release("chyt/2.14.0-rc1"),
            release("chyt-test/3.0.0"),
            release("chyt/2.10"),
            release("other/chyt/3.0.0"),
        ]
        self.assertEqual(version_updates([tracked("chyt", "2.9", "chyt")], lambda _: releases), {"chyt": "2.10"})

    def test_never_downgrade_or_bump_for_a_patch(self):
        for current in ("2.10", "2.11"):
            self.assertEqual(version_updates([tracked("spyt", current, "spyt")], lambda _: [release("spyt/2.10.9")]), {})

    def test_flow_tracks_patch_releases(self):
        flow = dict(tracked("flow", "0.3.0", "flow"), docs_version_format="X.Y.Z")
        self.assertEqual(version_updates([flow], lambda _: [release("flow/0.3.1")]), {"flow": "0.3.1"})
        flow["docs_version"] = "0.3.9"
        releases = [release("flow/0.3.9"), release("flow/0.3.10"), release("flow/0.4.0", prerelease=True)]
        self.assertEqual(version_updates([flow], lambda _: releases), {"flow": "0.3.10"})
        flow["docs_version"] = "0.3.10"
        self.assertEqual(version_updates([flow], lambda _: releases), {})
        self.assertEqual(version_updates([flow], lambda _: [release("flow/0.3.9")]), {})

    def test_version_must_match_configured_format(self):
        for fmt, version in (("X.Y.Z", "0.3"), ("X.Y.Z", "0.3.rc1"), ("X.Y.Z.W", "0.3.0")):
            with self.subTest(fmt=fmt, version=version), self.assertRaisesRegex(ValueError, "docs_version"):
                version_updates([dict(tracked("flow", version, "flow"), docs_version_format=fmt)], Mock())

    def test_manual_and_hidden_versions_are_untouched(self):
        hidden = tracked("spyt", "2.10", "spyt")
        del hidden["docs_version"]
        get = Mock()
        self.assertEqual(version_updates([hidden, {"name": "yql"}, {"name": "core", "docs_version": "25.4"}], get), {})
        get.assert_not_called()

    def test_repository_and_prefix_must_both_match(self):
        modules = [
            tracked("core", "25.3", "docker/ytsaurus", "ytsaurus/ytsaurus"),
            dict(tracked("flow", "0.2.0", "flow", "ytsaurus/ytsaurus"), docs_version_format="X.Y.Z"),
            tracked("chyt", "2.18", "chyt", "ytsaurus/ytsaurus"),
            tracked("spyt", "2.11", "spyt", "ytsaurus/ytsaurus-spyt"),
        ]
        releases = {
            "ytsaurus/ytsaurus": [
                release("docker/ytsaurus/25.4.2"), release("flow/0.3.0"), release("chyt/2.19.0"), release("spyt/9.9.0"),
            ],
            "ytsaurus/ytsaurus-spyt": [release("spyt/2.12.1"), release("flow/8.0.0")],
        }
        get = Mock(side_effect=releases.__getitem__)
        self.assertEqual(
            version_updates(modules, get), {"core": "25.4", "chyt": "2.19", "flow": "0.3.0", "spyt": "2.12"}
        )
        self.assertEqual(get.call_count, 2)

    def test_read_all_release_pages(self):
        with patch("docs_release.subprocess.check_output", return_value=b'[[1,2],[3]]') as command:
            self.assertEqual(list_releases("org/project"), [1, 2, 3])
            self.assertIn("--paginate", command.call_args.args[0])
            self.assertIn("repos/org/project/releases?per_page=100", command.call_args.args[0])

    def test_keep_comments_and_identical_values_outside_the_target_module(self):
        original = "modules:\n- name: first\n  docs_version: '2.9'  # ручная\n- name: second\n  docs_version: '2.9'\n"
        expected = original.replace("second\n  docs_version: '2.9'", "second\n  docs_version: '2.10'")
        self.assertEqual(replace_versions(original, {"second": "2.10"}), expected)

    def test_sync_regenerates_both_languages_once_and_rejects_stale_headers(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            docs = Path(tmp)
            registry = docs / "docs-modules.yaml"
            registry.write_text(
                "schema_version: 1\nmodules:\n  - name: spyt\n    languages: [ru, en]\n"
                '    docs_version: "2.9"\n    docs_version_source: {repository: org/project, tag_prefix: spyt}\n'
            )
            nav = docs / "public/navigation"
            nav.mkdir(parents=True)
            for path in ("navigation-assets.md", "_assets/navigation/github.svg", "_assets/navigation/logo-dark.svg",
                         "_assets/navigation/logo-light.svg", "_assets/style/feedback-position.css"):
                (nav / path).parent.mkdir(parents=True, exist_ok=True)
                (nav / path).write_text("unchanged")
            tocs = []
            for lang in ("ru", "en"):
                (nav / f"{lang}.yaml").write_text("navigation:\n      # MODULE PICKER\n")
                folder = docs / "public/spyt" / lang
                folder.mkdir(parents=True)
                (folder / "index.md").write_text("# SPYT\n")
                toc = folder / "toc.yaml"
                toc.write_text("title: SPYT\nhref: index.md\nitems: []\n")
                tocs.append(toc)
            navigation.build(navigation.collect_updates(docs, registry), docs)

            def snapshot():
                return {p: p.read_bytes() for p in docs.rglob("*") if p.is_file()}

            get = Mock(return_value=[release("spyt/2.10.0")])
            before = snapshot()
            sync(docs, registry, get, dry_run=True)
            self.assertEqual(snapshot(), before)
            with self.assertRaises(ValueError):
                sync(docs, registry, lambda _: [])
            self.assertEqual(snapshot(), before)
            sync(docs, registry, get)
            after = snapshot()
            self.assertEqual({p for p in before if before[p] != after[p]}, {registry, *tocs})
            for toc in tocs:
                self.assertIn('data-yt-docs-version: "v2.10"', toc.read_text())
            sync(docs, registry, get)
            self.assertEqual(snapshot(), after)
            tocs[0].write_text(tocs[0].read_text().replace("v2.10", "v2.8"))
            with self.assertRaises(ValueError):
                sync(docs, registry, lambda _: [release("spyt/2.11.0")])
            self.assertEqual(registry.read_bytes(), after[registry])


if __name__ == "__main__":
    unittest.main()
