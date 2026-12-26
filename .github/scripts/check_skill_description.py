#!/usr/bin/env python3
"""skills/*/SKILL.md の frontmatter と description の長さを検査する。

使い方:
  python3 -I .github/scripts/check_skill_description.py          # 全スキル
  python3 -I .github/scripts/check_skill_description.py zod ...  # 指定スキルの文字数とバイト数を表示

指定スキルの表示は 1 行にパス・測った状態・数字を並べる。PR 本文に写すのは「commit <SHA> の内容」の行だけ。

検査:
  - frontmatter のキーは name / description / user-invocable の 3 つちょうど（重複なし）
  - description は空でなく、改行・連続空白を 1 空白に畳んで 400 字以内
    （規約は .claude/rules/description-style.md）
  - 1 行形式（クォートなし）の description を途中で切る ' #' や、description を壊す ': '

PyYAML を使わず、YAML の一部だけを読む。下の形に当てはまらない書き方は、推測せず失敗にする。
  - description: ブロックスカラー（> | と +/-）か、1 行のスカラー（クォートなし・'...'・"..."）
  - "..." の中のエスケープは \\\\ と \\" だけ
  - name / user-invocable は 1 行。frontmatter の中のコメント行は置けない
ブロックスカラーの中の '#' は YAML では本文なので、検出の対象にしない。
SKILL.md のバイト数は表示だけで、合否に使わない。

終了コード: 0 = 合格、1 = 違反・読めない・解釈できない・対象 0 件
"""

import argparse
import os
import re
import subprocess
import sys

LIMIT = 400
KEYS = ("name", "description", "user-invocable")
KEY_RE = re.compile(r"([A-Za-z0-9_-]+):(?: (.*))?")
BLOCK_RE = re.compile(r"[>|][+-]?")


class Unreadable(Exception):
    """解釈できない frontmatter。"""


def parse_one_line(value):
    """1 行形式の値を読む。"""
    if value[:1] in ("'", '"'):
        if value[0] == "'":
            match = re.fullmatch(r"'((?:[^']|'')*)'(?: +#.*)?", value)
        else:
            match = re.fullmatch(r'"((?:[^"\\]|\\["\\])*)"(?: +#.*)?', value)
        if not match:
            raise Unreadable("description のクォートを解釈できない（1 行で閉じる。エスケープは \\\\ と \\\" だけ）")
        body = match.group(1)
        if value[0] == "'":
            return body.replace("''", "'")
        return re.sub(r'\\(["\\])', r"\1", body)
    if value.startswith("#") or re.search(r"[ \t]#", value):
        raise Unreadable("description の '#' 以降が YAML のコメントになり消える（ブロックスカラー > を使う）")
    if re.search(r":(?:[ \t]|$)", value):
        raise Unreadable("description のクォートなしの値に ': ' がある（ブロックスカラー > を使う）")
    if value[:1] in tuple("[]{}&*!|>%@`,") or re.match(r"[-?](?:[ \t]|$)", value):
        raise Unreadable("description の先頭の記号を解釈できない（ブロックスカラー > を使う）")
    if value in ("~", "null", "Null", "NULL"):
        return ""
    return value


def read_block(lines, start):
    """ブロックスカラーの本文を読み、(本文, 次の行番号) を返す。"""
    body = []
    indent = 0
    index = start
    while index < len(lines):
        line = lines[index]
        stripped = line.lstrip(" ")
        if stripped.startswith("\t") and (not indent or len(line) - len(stripped) < indent):
            raise Unreadable("description の字下げにタブがある")
        if not stripped:
            index += 1
            continue
        width = len(line) - len(stripped)
        if width == 0:
            break
        if not indent:
            indent = width
        if width < indent:
            raise Unreadable(f"description の字下げが浅い行がある: {stripped[:30]!r}")
        body.append(line[indent:])
        index += 1
    return "\n".join(body), index


def parse_frontmatter(text):
    """frontmatter を読み、(キーの出現順の一覧, description) を返す。"""
    text = text.replace("\r\n", "\n")
    if re.search(r"[\x00-\x08\x0b-\x1f\x7f\x85\u2028\u2029]", text):
        raise Unreadable("制御文字か特殊な改行がある")
    lines = text.split("\n")
    if lines[0] != "---":
        raise Unreadable("frontmatter が '---' で始まっていない")
    for end in range(1, len(lines)):
        if re.fullmatch(r"---[ \t]*", lines[end]):
            break
    else:
        raise Unreadable("frontmatter が '---' で閉じていない")
    lines = lines[1:end]

    keys = []
    description = None
    index = 0
    while index < len(lines):
        line = lines[index]
        index += 1
        if not line.strip(" "):
            continue
        match = KEY_RE.fullmatch(line)
        if not match:
            raise Unreadable(f"frontmatter の行を解釈できない（コメント行・複数行の値は不可）: {line[:40]!r}")
        key, value = match.group(1), (match.group(2) or "").strip(" \t")
        keys.append(key)
        if key != "description":
            if not value or value[0] in ">|":
                raise Unreadable(f"'{key}' の値は 1 行で書く")
            continue
        if BLOCK_RE.fullmatch(value):
            description, index = read_block(lines, index)
        elif value:
            description = parse_one_line(value)
        else:
            raise Unreadable("description の値が空か、次の行から始まっている")
    return keys, description


def folded_length(description):
    """改行・連続空白を 1 空白に畳んだ文字数。全角空白は 1 字として数える。"""
    return len(re.sub(r"[ \t\n]+", " ", description).strip(" "))


def check_text(text):
    """(違反の一覧, 畳んだ後の文字数 or None) を返す。"""
    try:
        keys, description = parse_frontmatter(text)
    except Unreadable as error:
        return [str(error)], None
    errors = []
    for key in KEYS:
        count = keys.count(key)
        if count == 0:
            errors.append(f"frontmatter に '{key}' が無い")
        elif count > 1:
            errors.append(f"frontmatter の '{key}' が重複している")
    extra = sorted(set(keys) - set(KEYS))
    if extra:
        errors.append(f"frontmatter に余分なキーがある: {', '.join(extra)}")
    if description is None or keys.count("description") != 1:
        return errors, None
    length = folded_length(description)
    if length == 0:
        errors.append("description が空")
    elif length > LIMIT:
        errors.append(f"description が {length} 字（上限 {LIMIT} 字）")
    return errors, length


def git_output(root, *args):
    """git の出力を返す。実行できないときは None。"""
    try:
        done = subprocess.run(["git", "-C", root, *args], capture_output=True, check=False)
    except OSError:
        return None
    return done.stdout if done.returncode == 0 else None


def measured_state(root, path, data):
    """測った内容が HEAD の commit のものか、作業ツリーだけのものかを返す。"""
    head = git_output(root, "rev-parse", "--short=8", "HEAD")
    if head is None:
        return "作業ツリー（commit と照合できない）"
    sha = head.decode("ascii").strip()
    if git_output(root, "cat-file", "blob", f"HEAD:./{path}") == data:
        return f"commit {sha} の内容"
    return f"作業ツリー（未 commit。commit {sha} と異なる）"


def main(argv=None):
    parser = argparse.ArgumentParser(description="SKILL.md の description を検査する")
    parser.add_argument("names", nargs="*", help="スキル名（省略時は全スキル）")
    default_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    parser.add_argument("--root", default=default_root, help="リポジトリのルート")
    args = parser.parse_args(argv)
    skills = os.path.join(args.root, "skills")

    failed = 0
    if args.names:
        names = args.names
    else:
        try:
            names = sorted(
                name
                for name in os.listdir(skills)
                if os.path.lexists(os.path.join(skills, name, "SKILL.md"))
            )
        except OSError as error:
            print(f"::error::skills/ を読めない: {error.strerror}")
            return 1
    if not names:
        print("::error::skills/*/SKILL.md が 1 つも無い")
        return 1

    for name in names:
        path = f"skills/{name}/SKILL.md"
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            print(f"::error::スキル名が不正: {name!r}")
            failed += 1
            continue
        try:
            with open(os.path.join(skills, name, "SKILL.md"), "rb") as handle:
                data = handle.read()
            text = data.decode("utf-8")
        except (OSError, UnicodeDecodeError) as error:
            print(f"::error file={path}::読めない（{type(error).__name__}）")
            failed += 1
            continue
        errors, length = check_text(text)
        for message in errors:
            message = message.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
            print(f"::error file={path}::{message}")
        failed += bool(errors)
        if args.names and length is not None:
            state = measured_state(args.root, path, data)
            print(f"{path} [{state}]: description {length} 字（上限 {LIMIT}）、{len(data)} バイト")

    print(f"checked {len(names)} skill(s), {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
