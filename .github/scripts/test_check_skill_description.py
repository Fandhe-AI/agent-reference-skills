#!/usr/bin/env python3
"""check_skill_description.py の自己テスト（python3 -I で実行する）。"""

import contextlib
import importlib.util
import io
import json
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


KEYS = ["name", "description", "user-invocable"]
# 自己テストはリポジトリの設定を読まず、ここの値を使う（どのリポジトリでも結果が同じになる）
STRICT = {"error_over": 400, "warn_over": None, "required_keys": KEYS, "optional_keys": []}
LOOSE = {"error_over": 1024, "warn_over": 400, "required_keys": KEYS, "optional_keys": ["model", "tools"]}


def skill(description="description: >\n  説明", before="name: x", after="user-invocable: false"):
    parts = [part for part in ("---", before, description, after, "---") if part is not None]
    return "\n".join(parts) + "\n\n# x\n"


class CheckText(unittest.TestCase):
    def assert_ok(self, text, length=None):
        errors, actual = check.check_text(text, STRICT)
        self.assertEqual(errors, [])
        if length is not None:
            self.assertEqual(actual, length)

    def assert_ng(self, text, fragment):
        errors, _ = check.check_text(text, STRICT)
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
        self.assert_ok(skill('description: "a"\t# note'), 1)
        self.assert_ok(skill("description: 'a' \t# note"), 1)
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

    def test_non_string(self):
        for value in ("true", "False", "yes", "off", "123", "-1", "1.5", "1e3", "0x1f", ".inf", "1:30",
                      "2026-12-26", "2026-12-26T10:00:00Z"):
            self.assert_ng(skill(f"description: {value}"), "文字列にならない")
            self.assert_ok(skill(f'description: "{value}"'), len(value))
        for value in ("123 件", "true story", "1.5.2", "2026-12-26 版の説明"):
            self.assert_ok(skill(f"description: {value}"), len(value))

    def test_empty(self):
        for value in (">", ">\n", '""', "''", "~", "null", '"  "', ""):
            errors, _ = check.check_text(skill(f"description: {value}"), STRICT)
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
            "description: :a",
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
            errors, _ = check.check_text(skill(bad), STRICT)
            self.assertTrue(errors, bad)
        self.assert_ng(skill(before="name:\n  x"), "1 行で書く")


    def test_other_values(self):
        def errors(value):
            return check.check_text(skill(after=f"user-invocable: true\ntools: {value}"), LOOSE)[0]

        for value in ("sonnet", "[Bash, Read, Write]", "[]", '"<a> [--b \\"c\\"]"', "'a: b'", "a # note", "a:b"):
            self.assertEqual(errors(value), [], value)
        for value in ('"a\\n\\u3042\\x41\\/"', "[a, b,]", "[ a b ]"):
            self.assertEqual(errors(value), [], value)
        for value in ('"a\\q"', '"\\x4"', "[,]", "[a,,b]", "[- a]", "[*a]", ":a",
                      '"abc', "'abc", "[a", "[a] [b]", "a: b", "a:", "- a", "{a}", ">", "|", '"a" b'):
            self.assertTrue(errors(value), value)


def write_config(directory, config):
    path = os.path.join(directory, "config.json")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(config if isinstance(config, str) else json.dumps(config))
    return path


class Config(unittest.TestCase):
    def test_bad(self):
        def changed(**fields):
            return {**STRICT, **fields}

        bad = [
            "", "[]", "{", '{"error_over": 1, "error_over": 400}',
            json.dumps(STRICT)[:-1] + ', "error_over": 9}',
            {key: value for key, value in STRICT.items() if key != "warn_over"},
            changed(extra=1),
            changed(error_over=0), changed(error_over=-1), changed(error_over=True),
            changed(error_over=400.0), changed(error_over="400"), changed(error_over=None),
            changed(warn_over=0), changed(warn_over=400), changed(warn_over=True),
            changed(required_keys=[]), changed(required_keys=["name"]), changed(required_keys="name"),
            changed(required_keys=KEYS + ["name"]), changed(optional_keys=["name"]),
            changed(optional_keys=[1]), changed(optional_keys=None),
        ]
        with tempfile.TemporaryDirectory() as directory:
            for config in bad:
                with self.assertRaises(check.BadConfig, msg=config):
                    check.load_config(write_config(directory, config))
            with self.assertRaises(check.BadConfig):
                check.load_config(os.path.join(directory, "missing.json"))
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                code = check.main(["--root", directory, "--config", os.path.join(directory, "x")])
            self.assertEqual(code, 1)
            self.assertIn("::error::skill-description-config.json", output.getvalue())

    def test_good(self):
        with tempfile.TemporaryDirectory() as directory:
            for config in (STRICT, LOOSE):
                self.assertEqual(check.load_config(write_config(directory, config)), config)


class Main(unittest.TestCase):
    def run_main(self, files, *names, config=STRICT):
        with tempfile.TemporaryDirectory() as root:
            for name, data in files.items():
                os.makedirs(os.path.join(root, "skills", name))
                if data is not None:
                    with open(os.path.join(root, "skills", name, "SKILL.md"), "wb") as handle:
                        handle.write(data)
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                code = check.main(["--root", root, "--config", write_config(root, config), *names])
            return code, output.getvalue()

    def test_pass_and_fail(self):
        good = skill().encode()
        code, output = self.run_main({"a": good, "b": good})
        self.assertEqual(code, 0)
        self.assertIn("checked 2 skill(s), 0 failed, 0 warned", output)
        code, output = self.run_main({"a": good, "apple-app-services": PR_4682.encode()})
        self.assertEqual(code, 1)
        self.assertIn("::error file=skills/apple-app-services/SKILL.md::", output)

    def test_warning(self):
        def run(length):
            data = skill("description: >\n  " + "a" * length).encode()
            return self.run_main({"a": data}, config=LOOSE)

        for length, code, warned in ((400, 0, 0), (401, 0, 1), (1024, 0, 1), (1025, 1, 0)):
            actual, output = run(length)
            self.assertEqual(actual, code, length)
            self.assertIn(f"{warned} warned", output)
            self.assertEqual("::warning file=skills/a/SKILL.md::" in output, bool(warned), length)

    def test_no_targets(self):
        self.assertEqual(self.run_main({})[0], 1)
        self.assertEqual(self.run_main({"a": None})[0], 1)
        with tempfile.TemporaryDirectory() as root, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(check.main(["--root", root, "--config", write_config(root, STRICT)]), 1)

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

            config = write_config(root, STRICT)

            def show():
                output = io.StringIO()
                with contextlib.redirect_stdout(output):
                    self.assertEqual(check.main(["--root", root, "--config", config, "a"]), 0)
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
