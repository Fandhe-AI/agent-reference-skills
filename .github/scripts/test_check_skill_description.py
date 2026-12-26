#!/usr/bin/env python3
"""check_skill_description.py の自己テスト（python3 -I で実行する）。"""

import contextlib
import importlib.util
import io
import os
import subprocess
import tempfile
import unittest

_HERE = os.path.dirname(os.path.abspath(__file__))
_SPEC = importlib.util.spec_from_file_location(
    "check_skill_description", os.path.join(_HERE, "check_skill_description.py")
)
check = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(check)

# #4682 がマージした apple-app-services の frontmatter（description 449 字）の原文
PR_4682 = """---
name: apple-app-services
description: >
  Apple アプリサービス。StoreKit 2/CloudKit/WidgetKit/ActivityKit/User Notifications/
  Core Location/MapKit/HealthKit/Sign in with Apple/Declared Age Range/PermissionKit (年齢確認,Significant Change)。
  AgeRangeService,AskCenter,Product,Transaction,RequestReviewAction,CKRecord,CKUserIdentity,
  Widget,TimelineProvider,UNUserNotificationCenter,CLLocationManager,CLServiceSession,Map,
  MKGeocodingRequest,HKHealthStore,ASAuthorizationController,AuthorizationController。
user-invocable: false
---
"""


def skill(description="description: >\n  説明", before="name: x", after="user-invocable: false"):
    parts = [part for part in ("---", before, description, after, "---") if part is not None]
    return "\n".join(parts) + "\n\n# x\n"


class CheckText(unittest.TestCase):
    def assert_ok(self, text, length=None):
        errors, actual = check.check_text(text)
        self.assertEqual(errors, [])
        if length is not None:
            self.assertEqual(actual, length)

    def assert_ng(self, text, fragment):
        errors, _ = check.check_text(text)
        self.assertTrue(any(fragment in error for error in errors), errors)

    def test_limit(self):
        self.assert_ok(skill("description: >\n  " + "あ" * 400), 400)
        self.assert_ng(skill("description: >\n  " + "a" * 401), "401 字")
        self.assert_ng(PR_4682, "449 字")

    def test_folding(self):
        lines = "description: >\n  " + "a" * 199 + "  \n\n    " + "b" * 200
        self.assert_ok(skill(lines), 400)
        self.assert_ng(skill(lines + "\n  c"), "402 字")
        self.assert_ok(skill("description: >\n  a \t  b\n  c"), 5)
        self.assert_ok(skill("description: >\n  a\u3000\u3000b"), 4)

    def test_forms(self):
        for header in (">", ">-", ">+", "|", "|-", "|+"):
            self.assert_ok(skill(f"description: {header}\n  a b\n  c"), 5)
            self.assert_ng(skill(f"description: {header}\n  " + "a" * 401), "401 字")
        for value in ("a b c", '"a b c"', "'a b c'"):
            self.assert_ok(skill(f"description: {value}"), 5)
        self.assert_ok(skill("description: 'it''s'"), 4)
        self.assert_ok(skill('description: "a \\"b\\" #c" # note'), 8)
        self.assert_ok(skill("description: C#"), 2)
        self.assert_ng(skill("description: " + "a" * 401), "401 字")
        self.assert_ok(skill().replace("\n", "\r\n"), 2)

    def test_hash_and_colon(self):
        self.assert_ok(skill("description: >\n  C#/.NET # 見出し風\n  # 行頭"), 19)
        self.assert_ng(skill("description: React の検証 # 途中で消える"), "コメント")
        self.assert_ng(skill("description: # 全部消える"), "コメント")
        self.assert_ng(skill("description: 対応: zod"), "': '")
        self.assert_ng(skill("description: > # c\n  a"), "コメント")
        self.assert_ng(skill("description: >\n  a\n# b\n"), "コメント行")
        self.assert_ng(skill("description: >\n  a\n # b"), "字下げが浅い")
        self.assert_ng(skill("description: >\n  a\n# b\n  c"), "コメント行")

    def test_empty(self):
        for value in (">", ">\n", '""', "''", "~", "null", '"  "', ""):
            errors, _ = check.check_text(skill(f"description: {value}"))
            self.assertTrue(errors, value)

    def test_keys(self):
        self.assert_ng(skill(before=None), "'name' が無い")
        self.assert_ng(skill(None), "'description' が無い")
        self.assert_ng(skill(after=None), "'user-invocable' が無い")
        self.assert_ng(skill(after="user-invocable: false\nmodel: sonnet"), "余分なキー")
        self.assert_ng(skill(after="user-invocable: false\nname: y"), "'name' が重複")
        self.assert_ng(skill(after="user-invocable: false\ndescription: y"), "'description' が重複")

    def test_broken(self):
        self.assert_ng("name: x\n", "始まっていない")
        self.assert_ng("\ufeff" + skill(), "始まっていない")
        self.assert_ng("---\nname: x\n", "閉じていない")
        self.assert_ng("", "始まっていない")
        for bad in (
            "description: a\n  続き",
            'description: "a\n  b"',
            'description: "a\\nb"',
            'description: "a" b',
            "description: [a]",
            "description: -\ta",
            "description: ?\ta",
            "description: &x a",
            "description: >2\n   a",
            "description:\n  a",
            "description:a",
            "description: >\n\ta",
            "description: >\n    a\n  b",
            "description: a\x0bb",
            "description: a\rb",
        ):
            errors, _ = check.check_text(skill(bad))
            self.assertTrue(errors, bad)
        self.assert_ng(skill(before="name:\n  x"), "1 行で書く")


class Main(unittest.TestCase):
    def run_main(self, files, *names):
        with tempfile.TemporaryDirectory() as root:
            for name, data in files.items():
                os.makedirs(os.path.join(root, "skills", name))
                if data is not None:
                    with open(os.path.join(root, "skills", name, "SKILL.md"), "wb") as handle:
                        handle.write(data)
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                code = check.main(["--root", root, *names])
            return code, output.getvalue()

    def test_pass_and_fail(self):
        good = skill().encode()
        code, output = self.run_main({"a": good, "b": good})
        self.assertEqual(code, 0)
        self.assertIn("checked 2 skill(s), 0 failed", output)
        code, output = self.run_main({"a": good, "apple-app-services": PR_4682.encode()})
        self.assertEqual(code, 1)
        self.assertIn("::error file=skills/apple-app-services/SKILL.md::", output)

    def test_no_targets(self):
        self.assertEqual(self.run_main({})[0], 1)
        self.assertEqual(self.run_main({"a": None})[0], 1)
        with tempfile.TemporaryDirectory() as root, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(check.main(["--root", root]), 1)

    def test_unreadable(self):
        self.assertEqual(self.run_main({"a": b"\xff\xfe"})[0], 1)
        self.assertEqual(self.run_main({"a": skill().encode()}, "missing")[0], 1)
        self.assertEqual(self.run_main({"a": skill().encode()}, "../a")[0], 1)

    def test_show_by_name(self):
        data = skill("description: >\n  " + "a" * 400).encode()
        code, output = self.run_main({"a": data}, "a")
        self.assertEqual(code, 0)
        expected = f"description 400 字（上限 400）、{len(data)} バイト"
        self.assertIn(f"skills/a/SKILL.md [作業ツリー（commit と照合できない）]: {expected}", output)

    def test_show_state(self):
        data = skill().encode()
        with tempfile.TemporaryDirectory() as root:
            path = os.path.join(root, "skills", "a", "SKILL.md")
            os.makedirs(os.path.dirname(path))
            with open(path, "wb") as handle:
                handle.write(data)

            def git(*args):
                config = ["user.name=t", "user.email=t@example.com", "commit.gpgsign=false",
                          "core.autocrlf=false", f"core.hooksPath={os.devnull}"]
                command = ["git", "-C", root]
                for item in config:
                    command += ["-c", item]
                subprocess.run([*command, *args], check=True, capture_output=True)

            def show():
                output = io.StringIO()
                with contextlib.redirect_stdout(output):
                    self.assertEqual(check.main(["--root", root, "a"]), 0)
                return output.getvalue()

            git("init", "-q")
            git("add", "skills")
            git("commit", "-q", "-m", "t")
            self.assertRegex(show(), r"skills/a/SKILL\.md \[commit [0-9a-f]{8,} の内容\]")
            with open(path, "ab") as handle:
                handle.write(b"x\n")
            self.assertRegex(show(), r"\[作業ツリー（未 commit。commit [0-9a-f]{8,} と異なる）\]")


if __name__ == "__main__":
    unittest.main()
