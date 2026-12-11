#!/usr/bin/env python3 -I
"""docs.aws.amazon.com の .md twin（<page>.html → <page>.md）と full.md から、本文以外の混入物を除く前処理。

aws-* スキルの取得パイプライン（main が curl で scratchpad に共有 DL → 本スクリプトで除去 → reference-researcher が
Read の行範囲指定で verbatim 転記）の中段を担う。researcher は WebFetch を使わないため、ここで落とさなかった混入物は
そのまま references に転記されうる。逆に、本文（表・コードブロック・タブ見出し・Note/Important）は一切変えない。

twin には HTML 版にあるナビ・パンくず・"Did this page help"・JSON-LD・フッターが元々含まれない（Phase 0-2 で 22 ページを
実測）。除去対象は twin 固有の混入物のみ:
  1. 先頭の空行
  2. アンカータグ <a name="..."></a>（単独行は行ごと、行内は直前の空白ごと削除）
  3. IAM ポリシー例の "Version":"2012-10-17", 直後に twin だけに入る空白列（\t\t \t \t 。HTML 版には無い）
  4. ゼロ幅文字 U+200B / U+FEFF（長いパスの折り返し用。コピー時にパスを壊す）
  5. 連続する空行（2 行以上 → 1 行。コードフェンス内は触らない）
  6. "Constraints (AI generated)" 節（既定で削除。--keep-ai-constraints で残す。扱いは Phase 0-3 の提案を参照）
  7. （--full 指定時）full.md 冒頭の著作権・商標ブロックと Contents 目次
任意の変換:
  --base-url URL  相対リンク (foo.md / foo.md#x) を絶対 URL（.html）に直す。転記先のスキル内で相対リンクが壊れるのを防ぐ
  --drop-see-also API Reference の "See Also"（各言語 SDK への goto リンク一覧）節を削除する
入力が HTML（サイトは存在しないパスにも 200 + text/html を返す）や "(moved)" スタブの場合は検出して知らせる。

Usage: python3 -I clean_twin.py <in.md> <out.md> [--base-url URL] [--full] [--keep-ai-constraints] [--drop-see-also]
入力と出力が同じパスなら中止する（in-place 編集はしない）。統計は stderr に 1 行で出す。
終了コード: 0 成功 / 2 入力が HTML / 1 引数エラー
"""
import os
import re
import sys
from urllib.parse import urljoin

ANCHOR_LINE = re.compile(r'^\s*<a name="[^"]*"></a>\s*$')
ANCHOR_INLINE = re.compile(r'\s*<a name="[^"]*"></a>')
# twin 固有の空白列: 日付の直後（カンマの有無を問わず）に、タブを 1 つ以上含む空白の並びが続く
POLICY_WS = re.compile(r'(\b20(?:12|08)-10-17"?,?)[ \t\u00a0]*\t[ \t\u00a0]*')
ZW = re.compile("[\u200b\ufeff]")
HEADING = re.compile(r"^(#{1,6})\s")
AI_HEAD = re.compile(r"^(#{1,6})\s+Constraints \(AI generated\)\s*$")
SEE_ALSO = re.compile(r"^(#{1,6})\s+See Also\s*$")
REL_LINK = re.compile(r"\]\((?!https?://|#|mailto:|/)([^)\s]+?)\.md(#[^)\s]*)?\)")


def main(argv):
    args, skip = [], False
    for a in argv:
        if skip:
            skip = False
            continue
        if a == "--base-url":
            skip = True  # 次の要素は URL 値であり位置引数ではない
            continue
        if not a.startswith("--"):
            args.append(a)
    if len(args) < 2:
        print(__doc__, file=sys.stderr)
        return 1
    src, dst = args[0], args[1]
    if os.path.realpath(src) == os.path.realpath(dst):
        print("refuse: in-place edit (input and output are the same path)", file=sys.stderr)
        return 1
    base = None
    if "--base-url" in argv:
        base = argv[argv.index("--base-url") + 1]
    full = "--full" in argv
    keep_ai = "--keep-ai-constraints" in argv
    drop_see = "--drop-see-also" in argv

    text = open(src, encoding="utf-8", errors="replace").read()
    head = text.lstrip()[:200].lower()
    if head.startswith("<!doctype") or head.startswith("<html"):
        print(f"ERROR html-not-markdown: {src}", file=sys.stderr)
        return 2
    lines = text.split("\n")
    st = {"in_lines": len(lines), "anchors": 0, "policy_ws": 0, "zero_width": 0, "ai_sections": 0,
          "see_also": 0, "rel_links": 0, "full_header_lines": 0, "moved_stub": 0}

    # 7. full.md の冒頭（H1 直後の "-----" から Contents 目次を閉じる "-----" まで）
    if full:
        i = 0
        while i < len(lines) and not lines[i].startswith("# "):
            i += 1
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j < len(lines) and lines[j].strip() == "-----":
            k, seen_contents = j, False
            while k < len(lines):
                if lines[k].startswith("## Contents"):
                    seen_contents = True
                elif seen_contents and lines[k].strip() == "-----":
                    break
                k += 1
            if seen_contents and k < len(lines):
                st["full_header_lines"] = k - j + 1
                lines = lines[:j] + lines[k + 1:]

    out, in_fence, skip_level = [], False, 0
    for ln in lines:
        if ln.lstrip().startswith("```"):
            in_fence = not in_fence
        if not in_fence:
            m = HEADING.match(ln)
            if skip_level and m and len(m.group(1)) <= skip_level:
                skip_level = 0
            if not skip_level:
                ma = AI_HEAD.match(ln)
                ms = SEE_ALSO.match(ln)
                if ma and not keep_ai:
                    st["ai_sections"] += 1
                    skip_level = len(ma.group(1))
                elif ms and drop_see:
                    st["see_also"] += 1
                    skip_level = len(ms.group(1))
        if skip_level:
            continue
        if not in_fence and ANCHOR_LINE.match(ln):
            st["anchors"] += 1
            continue
        n = len(ANCHOR_INLINE.findall(ln))
        if n and not in_fence:
            st["anchors"] += n
            ln = ANCHOR_INLINE.sub("", ln)
        ln, n = POLICY_WS.subn(r"\1", ln)
        st["policy_ws"] += n
        n = len(ZW.findall(ln))
        if n:
            st["zero_width"] += n
            ln = ZW.sub("", ln)
        if base and not in_fence:
            def _abs(m):
                st["rel_links"] += 1
                return "](" + urljoin(base, m.group(1) + ".html") + (m.group(2) or "") + ")"
            ln = REL_LINK.sub(_abs, ln)
        if re.match(r"^# .*\(moved\)\s*$", ln):
            st["moved_stub"] = 1
        out.append(ln)

    # 1. 先頭の空行 / 5. 2 行以上の連続空行（フェンス外）
    while out and not out[0].strip():
        out.pop(0)
    res, blank, in_fence = [], 0, False
    for ln in out:
        if ln.lstrip().startswith("```"):
            in_fence = not in_fence
        if not in_fence and not ln.strip():
            blank += 1
            if blank > 1:
                continue
        else:
            blank = 0
        res.append(ln)
    while res and not res[-1].strip():
        res.pop()
    with open(dst, "w", encoding="utf-8") as f:
        f.write("\n".join(res) + "\n")
    st["out_lines"] = len(res) + 1
    print(" ".join(f"{k}={v}" for k, v in st.items()) + f" file={os.path.basename(src)}", file=sys.stderr)
    if st["moved_stub"]:
        print(f"WARN moved-stub: {src}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
