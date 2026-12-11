"""Azure 機械生成ページの共通部品（gen_rest.py / gen_az.py / gen_rbac.py / gen_index.py / make_license.py が import する）。

layout.md（v1.1）の書式: frontmatter `source:` → H1 → `## Signature / Usage` → `## Options / Props` → `## Notes` → `## Related`。
本文は原典の文を 1 行に畳んで verbatim。esc() は表示を崩す記号だけをエスケープし、`<placeholder>` は `\\<placeholder\\>` で残す
（AWS で HTML 変換時に消えた反省）。check_placeholders.py は esc() を使わずに別の方法で確かめる。
"""
import os
import re
import sys

RETRIEVED = "2026-12-02"
SPEC_SHA = "c3502379990ac2bf75ebc51f71327a817efa3f39"
CLI_DOCS_SHA = "e3f9c4ae51ac3f475479deb861b387b115ef43ae"
CLI_VERSION = "2.94.0"
CLI_TAG_SHA = "eb893a4d4bcc98cd156e451234bc7ffe3bf4bd84"
RBAC_DOCS_SHA = "4609470fe77f0ccb730b4f23af2aa6fb40fc9ea0"
CAP_LINES, CAP_BYTES = 1500, 100000          # 1 ページの上限（layout.md §8）
PR_LINES, PR_BYTES = 4350, 328000            # 1 PR の上限（部分版 SKILL.md の予約を引いた値）

_PUNCT = re.escape("!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~")


def one(s):
    """空白・改行を 1 空白に畳む（言い換えなし）。"""
    return re.sub(r"\s+", " ", str("" if s is None else s)).strip()


def _plain(part):
    # 相対リンク・サイト相対リンクはスキルの外を指して壊れるので、リンクをやめて「text (`target`)」にする（文字は残す）
    def rl(m):
        txt, tgt = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:)", tgt):
            return m.group(0)
        return f"{txt} (`{tgt}`)" if tgt else txt
    part = re.sub(r"\[([^\]\n]*)\]\(([^)\s]*)\)", rl, part)
    # バックスラッシュ: ASCII 記号の前のものは Markdown で消えるので二重にする（原文の文字を残す）
    part = re.sub(r"\\(?=[" + _PUNCT + r"])", r"\\\\", part)
    part = part.replace("<", "\\<").replace(">", "\\>").replace("*", "\\*")
    # `[a][b]` は参照リンクとして解釈される（MD052）。間の `][` をエスケープして文字のまま残す
    part = part.replace("][", "\\]\\[")
    # `_` は語の境界にあるものだけ（強調の区切りになり得る）。語中の `_`（snake_case）はそのまま
    part = re.sub(r"(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])", r"\\_", part)
    return part


def esc(s, collapse=True):
    """1 行の Markdown 断片にする。コードスパン内は `|` 以外を触らない。"""
    s = one(s) if collapse else str(s or "")
    # リンク文字列にコードスパンを含む相対リンク（[`X`](/rest/api/...)）は、下のコードスパス分割で `[` と `](` が別の断片に割れて
    # 平文化されない。分割前に「text (`target`)」へ畳む（GCP gen_machine.py の esc と同じ対処）
    s = re.sub(r"\[([^\[\]]*`[^\[\]]*)\]\(((?!https?:|mailto:)[^)\s]*)\)", lambda m: f"{m.group(1)} (`{m.group(2)}`)", s)
    lone = 0
    if s.count("`") % 2:
        k = s.rfind("`")
        s = s[:k] + "\x01" + s[k + 1:]
        lone = 1
    out = []
    for i, part in enumerate(re.split(r"(`[^`]*`)", s)):
        if i % 2:
            # 空のコードスパン（``）は Markdown では次の ` と対になるので文字として残す
            out.append(part.replace("|", "\\|") if part != "``" else "\\`\\`")
        else:
            out.append(_plain(part).replace("|", "\\|"))
    r = "".join(out)
    if lone:
        r = r.replace("\x01", "\\`")
    return r


def code(s):
    """インラインコード（中にバッククォートがあれば `` で囲む）。表のセル用に `|` をエスケープ。"""
    s = one(s)
    if "`" in s:
        return "`` " + s.replace("|", "\\|") + " ``"
    return "`" + s.replace("|", "\\|") + "`"


def gh_anchor(heading_text):
    """GitHub の見出しアンカー（描画後の文字列から）。重複時の -1 は呼び出し側で付ける。"""
    t = heading_text.replace("`", "").strip().lower()
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


class Anchors:
    def __init__(self):
        self.seen = {}

    def add(self, text):
        a = gh_anchor(text)
        n = self.seen.get(a)
        self.seen[a] = (n or 0) + 1
        return a if n is None else f"{a}-{n}"


def size(text):
    b = text.encode("utf-8")
    return text.count("\n"), len(b)


def page(source, h1, usage, options, notes, related):
    """各引数は行のリスト（空なら節を省く。notes / related は必須）。"""
    L = ["---", f"source: {source}", "---", "", f"# {h1}", ""]
    if usage:
        L += ["## Signature / Usage", ""] + usage + [""]
    if options:
        L += ["## Options / Props", ""] + options + [""]
    L += ["## Notes", ""] + notes + ["", "## Related", ""] + related
    t = "\n".join(L)
    t = re.sub(r"\n{3,}", "\n\n", t).rstrip("\n") + "\n"
    return t


def readme(h1, rows):
    """rows: (name, description, filename)。reference-template.md の書式（H1 + 表のみ）。"""
    L = [f"# {h1}", "", "| Name | Description | Path |", "| --- | --- | --- |"]
    for n, d, f in rows:
        L.append(f"| {n} | {d} | [{f}](./{f}) |")
    return "\n".join(L) + "\n"


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def require_empty(out):
    if os.path.exists(out) and os.listdir(out):
        sys.exit(f"refusing to write into a non-empty directory: {out}")
    os.makedirs(out, exist_ok=True)


def pack(items, cap_lines=CAP_LINES, cap_bytes=CAP_BYTES, frame=(60, 4000)):
    """items: (key, text) の列を順に詰めて上限内のページに分ける。単独で上限を超える item は 1 ページに 1 件。"""
    pages, cur, cl, cb = [], [], frame[0], frame[1]
    for k, t in items:
        l_, b_ = size(t)
        if cur and (cl + l_ > cap_lines or cb + b_ > cap_bytes):
            pages.append(cur)
            cur, cl, cb = [], frame[0], frame[1]
        cur.append((k, t))
        cl += l_
        cb += b_
    if cur:
        pages.append(cur)
    return pages
