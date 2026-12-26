#!/usr/bin/env python3
"""skills/*/SKILL.md の frontmatter と description の長さを検査する。

Fandhe-AI のスキルリポジトリ共通の統一版。このファイルと test_check_skill_description.py は
各リポジトリで同一に保ち、違いは同じディレクトリの skill-description-config.json にだけ書く。

使い方:
  python3 -I .github/scripts/check_skill_description.py          # 全スキル
  python3 -I .github/scripts/check_skill_description.py zod ...  # 指定スキルの文字数とバイト数を表示

指定スキルの表示は 1 行にパス・測った状態・数字を並べる。PR 本文に写すのは「commit <SHA> の内容」の行だけ。

設定（4 項目をすべて書く。未知の項目・重複・型の違いは失敗）:
  error_over    description がこの字数を超えたら不合格（正の整数）
  warn_over     この字数を超えたら ::warning（正の整数で error_over 未満。警告しないなら null）
  required_keys frontmatter に必須のキー（name と description を含む）
  optional_keys frontmatter に書いてよいキー

検査:
  - frontmatter のキーは設定の必須キーと任意キーだけで、重複なし
  - description は空でなく、改行・連続空白を 1 空白に畳んで error_over 字以内
    （規約は .claude/rules/description-style.md）
  - 1 行形式（クォートなし）の description を途中で切る ' #' や、description を壊す ': '

PyYAML を使わず、YAML の一部だけを読む。下の形に当てはまらない書き方は、推測せず失敗にする。
  - description: ブロックスカラー（> | と +/-）か、1 行のスカラー（クォートなし・'...'・"..."）
  - description の "..." の中のエスケープは \\ と \" だけ
  - ほかのキー: 1 行の値。閉じたクォート、入れ子の無い [a, b]、': ' を含まないクォートなし
  - frontmatter の中のコメント行は置けない
ブロックスカラーの中の '#' は YAML では本文なので、検出の対象にしない。
ほかのキーの値の意味（真偽値かどうか、name とディレクトリ名の一致）は検査しない。
SKILL.md のバイト数は表示だけで、合否に使わない。

終了コード: 0 = 合格（警告を含む）、1 = 違反・読めない・解釈できない・設定の不備・対象 0 件
"""

import argparse
import json
import os
import re
import subprocess
import sys

CONFIG_NAME = "skill-description-config.json"
CONFIG_FIELDS = ("error_over", "warn_over", "required_keys", "optional_keys")
KEY_RE = re.compile(r"([A-Za-z0-9_-]+):(?: (.*))?")
BLOCK_RE = re.compile(r"[>|][+-]?")
# クォートなしだと YAML が文字列以外（真偽値・数値・日時）に読み得る値
NON_STRING_RE = re.compile(
    r"(?i:true|false|yes|no|on|off)"
    r"|[-+]?(?:0x[0-9a-fA-F_]+|0b[01_]+|0o[0-7_]+|\.(?i:inf|nan))"
    r"|[-+]?(?:\d[\d_]*(?:\.[\d_]*)?|\.\d[\d_]*)(?:[eE][-+]?\d+)?"
    r"|[-+]?\d[\d_]*(?::[0-5]?\d)+(?:\.[\d_]*)?"
    r"|\d{4}-\d\d?-\d\d?(?:(?:[Tt]|[ \t]+)\d.*)?"
)


# YAML の "..." で使えるエスケープ
ESCAPE = r"""\\(?:[0abt\tnvfre "/\\N_LP]|x[0-9a-fA-F]{2}|u[0-9a-fA-F]{4}|U000[0-9a-fA-F]{5})"""
# 入れ子・クォート・':' の無い [a, b]。空の要素と記号で始まる要素は不可
FLOW_ITEM = r"""[^\[\]{}"'#:, \t\-?&*!|>%@`][^\[\]{}"'#:,]*"""
FLOW_LIST = rf"\[[ \t]*(?:{FLOW_ITEM}(?:,[ \t]*{FLOW_ITEM})*(?:,[ \t]*)?)?\]"


class Unreadable(Exception):
    """解釈できない frontmatter。"""


class BadConfig(Exception):
    """使えない設定。"""


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise BadConfig("項目が重複している")
    return fields


def load_config(path):
    """設定を読んで検証する。"""
    try:
        with open(path, encoding="utf-8") as handle:
            config = json.load(handle, object_pairs_hook=unique_fields)
    except OSError as error:
        raise BadConfig(f"読めない: {error.strerror}") from error
    except ValueError as error:
        raise BadConfig(f"JSON として読めない: {error}") from error
    if not isinstance(config, dict) or set(config) != set(CONFIG_FIELDS):
        raise BadConfig(f"項目は {', '.join(CONFIG_FIELDS)} の 4 つちょうどにする")
    limit, warn = config["error_over"], config["warn_over"]
    if type(limit) is not int or limit <= 0:
        raise BadConfig("error_over は正の整数にする")
    if warn is not None and (type(warn) is not int or not 0 < warn < limit):
        raise BadConfig("warn_over は error_over 未満の正の整数か null にする")
    keys = []
    for field in ("required_keys", "optional_keys"):
        value = config[field]
        if not isinstance(value, list) or not all(isinstance(key, str) and key for key in value):
            raise BadConfig(f"{field} は文字列の一覧にする")
        keys += value
    if len(keys) != len(set(keys)):
        raise BadConfig("キーが重複している")
    if not {"name", "description"} <= set(config["required_keys"]):
        raise BadConfig("required_keys には name と description を入れる")
    return config


def check_other_value(key, value):
    """description 以外のキーの値が、1 行で YAML として壊れていないことを確かめる。"""
    if not value or value[0] in ">|":
        raise Unreadable(f"'{key}' の値は 1 行で書く")
    comment = r"(?:[ \t]+#.*)?"
    if value[0] == '"':
        ok = re.fullmatch(f'"(?:[^"\\\\]|{ESCAPE})*"' + comment, value)
    elif value[0] == "'":
        ok = re.fullmatch(r"'(?:[^']|'')*'" + comment, value)
    elif value[0] == "[":
        ok = re.fullmatch(FLOW_LIST + comment, value)
    else:
        plain = re.split(r"[ \t]#", value, maxsplit=1)[0]
        ok = not (
            re.search(r":(?:[ \t]|$)", plain)
            or plain[:1] in tuple("#]{}&*!%@`,:")
            or re.match(r"[-?](?:[ \t]|$)", plain)
        )
    if not ok:
        raise Unreadable(f"'{key}' の値を解釈できない")


def parse_one_line(value):
    """1 行形式の値を読む。"""
    if value[:1] in ("'", '"'):
        if value[0] == "'":
            match = re.fullmatch(r"'((?:[^']|'')*)'(?:[ \t]+#.*)?", value)
        else:
            match = re.fullmatch(r'"((?:[^"\\]|\\["\\])*)"(?:[ \t]+#.*)?', value)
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
    if value[:1] in tuple("[]{}&*!|>%@`,:") or re.match(r"[-?](?:[ \t]|$)", value):
        raise Unreadable("description の先頭の記号を解釈できない（ブロックスカラー > を使う）")
    if value in ("~", "null", "Null", "NULL"):
        return ""
    if NON_STRING_RE.fullmatch(value):
        raise Unreadable("description が YAML で文字列にならない（クォートするか > を使う）")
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
            check_other_value(key, value)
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


def check_text(text, config):
    """(違反の一覧, 畳んだ後の文字数 or None) を返す。"""
    try:
        keys, description = parse_frontmatter(text)
    except Unreadable as error:
        return [str(error)], None
    errors = []
    for key in config["required_keys"]:
        if key not in keys:
            errors.append(f"frontmatter に '{key}' が無い")
    for key in sorted(set(keys)):
        if keys.count(key) > 1:
            errors.append(f"frontmatter の '{key}' が重複している")
    extra = sorted(set(keys) - set(config["required_keys"]) - set(config["optional_keys"]))
    if extra:
        errors.append(f"frontmatter に余分なキーがある: {', '.join(extra)}")
    if description is None or keys.count("description") != 1:
        return errors, None
    length = folded_length(description)
    if length == 0:
        errors.append("description が空")
    elif length > config["error_over"]:
        errors.append(f"description が {length} 字（上限 {config['error_over']} 字）")
    return errors, length


def escape(message):
    return message.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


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
    default_config = os.path.join(os.path.dirname(os.path.abspath(__file__)), CONFIG_NAME)
    parser.add_argument("--config", default=default_config, help="設定ファイル")
    args = parser.parse_args(argv)
    try:
        config = load_config(args.config)
    except BadConfig as error:
        print(f"::error::{escape(f'{CONFIG_NAME}: {error}')}")
        return 1
    limit, warn = config["error_over"], config["warn_over"]
    skills = os.path.join(args.root, "skills")

    failed = warned = 0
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
        errors, length = check_text(text, config)
        for message in errors:
            print(f"::error file={path}::{escape(message)}")
        if not errors and warn is not None and length > warn:
            print(f"::warning file={path}::description が {length} 字（推奨 {warn} 字以内）")
            warned += 1
        failed += bool(errors)
        if args.names and length is not None:
            state = measured_state(args.root, path, data)
            print(f"{path} [{state}]: description {length} 字（上限 {limit}）、{len(data)} バイト")

    print(f"checked {len(names)} skill(s), {failed} failed, {warned} warned")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
