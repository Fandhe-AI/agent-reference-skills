#!/usr/bin/env python3 -I
"""[guide 版] clean_page.py（part A、共有）の写し。手書きガイドの試行（2026-12-02）で見つかった 2 つの欠陥を直した:
  (1) <br> の直後がリンク（`<br><a ...>`）のセルを戻せず「元から区切られていた」と数えていた → `[` を記法の隙間に許し、
      「両断片が本文のどこかにある」だけの緩い判定をやめた（戻せなければ unrestored に数える）
  (2) コードブロックの改行が落ちて行が結合される（JSON・Go 等）→ --html があれば、空白を除いて一致する HTML の <pre> のほうが
      非空行が多いブロックを HTML の本文で置き換える（code_restored）
共有の clean_page.py は変更していない。以下は元の説明。

learn.microsoft.com（en-us）の Markdown 本文（`Accept: text/markdown` で取得）から非本文要素を除き、
reference-researcher が行範囲指定で verbatim 転記できる形にする（Azure Phase 0 part A, item 2）。

入力は scratchpad に保存した 1 ページ、出力は別パス（同じパスは拒否 = 上書き編集しない）。ファイルの削除はしない。
コードフェンスの中は一切変えない（`# PREREQUISITES` のようなコード内の行を見出しと誤認しない）。

処理（既定）:
  - フロントマターを本文から外し、出典の pin（git_commit_id / updated_at / original_content_git_url / source_path /
    canonicalUrl / monikers 等）を sidecar の <out>.meta.json に保存する（Notes の `- Source:` 行に使う）
  - H1 末尾の " | Microsoft Learn" を除く（learn の Markdown の H1 は HTML の <title> であり、記事の <h1> と 18/28 ページで異なる。
    --html を渡すと HTML の <h1> で置き換える）
  - タブ見出し `# [Portal](#tab/azure-portal)` を太字ラベル `**Portal**` にし、タブ群を閉じる `---` 行を `<!-- tabs-end -->` に置き換える
  - `::: zone pivot="..."` / `::: zone-end`、`::: moniker range="..."` / `::: moniker-end`:
      --pivot / --moniker を渡すと該当ブロックだけ残し、他を落とす。渡さない場合は全ブロックを残して
      マーカー行を `<!-- pivot: x -->` / `<!-- moniker: x -->` に置き換え、警告を出す（Document Intelligence 等は
      ?view= を変えても Markdown に全版のブロックが入って返るため、--moniker の指定が必須）
  - 単独行の Note / Tip / Important / Warning / Caution（learn がコールアウトのラベルを平文化したもの）を `**Note**` 等にする。
    --drop-notes で Note / Tip のラベルと直後の段落を落とす（Important / Warning / Caution は常に残す）。
    注意: learn の Markdown にはコールアウトの終わりの印が無い。HTML 側で 2 段落以上・リスト・コードを含むコールアウトは
    標本 80 件中 8 件あり、--drop-notes はその 2 段落目以降を本文として残す（範囲は HTML 版で確認する）
  - az リファレンスの "## Other Supported Versions"（版切り替えリンク）節を落とす。" Global Parameters " ラベルを太字にする。
    --dedupe-global-params で 2 つ目以降のコマンドの Global Parameters 節を落とす（全コマンドで同一のため）
  - 相対リンク・`/en-us/...` リンクを絶対 URL にし、リンク中の `accept=text/markdown` クエリを除く
  - ゼロ幅文字を除く
  - --html <page.html>: 同じページの HTML 版から、表のセル内 `<br>` を復元する（learn の Markdown はセル内の <br> を
    区切り無しで連結する: 計測で 28 ページ中 6 ページ・70 セル。例 `minLength: 3maxLength: 24`）
残すもの: 表・`\\_` エスケープ・`^1^` 上付き・HTML 実体参照（いずれもコード外にのみ現れ、Markdown として正しく描画される）。

不変条件（標準エラーに出し、崩れたら終了コード 4）: フェンス数・表区切り行数・Important/Warning/Caution 数が
入力と一致すること（--moniker / --pivot で落としたブロックの分は差し引いて比較する）。

Usage: python3 -I clean_page.py <in.md> <out.md> [--base-url URL] [--moniker NAME] [--pivot NAME]
                                [--drop-notes] [--dedupe-global-params] [--html page.html]
終了コード: 0 正常 / 1 引数・同一パス / 2 入力が Markdown でない・en-us でない / 4 不変条件違反
"""
import argparse
import html as H
import json
import os
import re
import sys
import urllib.parse

LABELS = ("Note", "Tip", "Important", "Warning", "Caution")
KEEP_LABELS = ("Important", "Warning", "Caution")
FENCE = re.compile(r"^\s*(```|~~~)")
TAB = re.compile(r"^(#{1,6}) \[([^\]]+)\]\(#tab/([^)]+)\)\s*$")
ZONE_OPEN = re.compile(r"^\s*::: ?zone (pivot|target)=\"([^\"]*)\"\s*$")
ZONE_END = re.compile(r"^\s*::: ?zone-end\s*$")
MON_OPEN = re.compile(r"^\s*::: ?moniker range=\"([^\"]*)\"\s*$")
MON_END = re.compile(r"^\s*::: ?moniker-end\s*$")
# `](url)` の URL 部分だけを見る（`[![alt](img)](media/x.png)` のような入れ子のリンクも外側・内側の両方を拾う）
LINK = re.compile(r"(\]\()([^)\s]+)(\))")
SEP = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$")


def split_front(t):
    fm, raw = {}, ""
    if t.startswith("---\n"):
        e = t.find("\n---\n", 4)
        raw = t[4:e]
        key = None
        for ln in raw.split("\n"):
            m = re.match(r"^([A-Za-z0-9_.-]+): ?(.*)$", ln)
            if m:
                key = m.group(1)
                fm[key] = m.group(2).strip()
            elif key and ln.startswith("- "):
                fm[key] = (fm[key] + "\n" if fm[key] else "") + ln[2:].strip()
        t = t[e + 5:]
    return fm, t


def range_match(rng, name):
    """moniker / pivot の範囲式が name を含むか。`a || b`・`a,b` の列挙だけ解釈し、比較演算子は None（判定不能）を返す。"""
    if re.search(r"[<>=]", rng):
        return None
    items = [x.strip() for x in re.split(r"\|\||,|\s+", rng) if x.strip()]
    return name in items


def counts(lines):
    f = sep = 0
    lab = {k: 0 for k in LABELS}
    in_f = False
    for ln in lines:
        if FENCE.match(ln):
            if not in_f:
                f += 1
            in_f = not in_f
            continue
        if in_f:
            continue
        if SEP.match(ln):
            sep += 1
        s = ln.strip().strip("*")
        if s in LABELS:
            lab[s] += 1
    return f, sep, lab


def fix_link(url, base):
    if url.startswith("#") or url.startswith("mailto:"):
        return url
    if url.startswith("/"):
        url = "https://learn.microsoft.com" + url
    elif not url.startswith("http"):
        url = urllib.parse.urljoin(base, url)
    p = urllib.parse.urlsplit(url)
    if "accept=text/markdown" in p.query:
        q = "&".join(x for x in p.query.split("&") if x != "accept=text/markdown")
        url = urllib.parse.urlunsplit((p.scheme, p.netloc, p.path, q, p.fragment))
    return url


def _md_plain(fragment):
    """HTML 断片を learn の Markdown 本文に近い平文へ寄せる（<sup>x</sup> → ^x^、<code> → `、他のタグは除去）。"""
    t = re.sub(r"<sup>\s*(.*?)\s*</sup>", r"^\1^", fragment, flags=re.S)
    t = re.sub(r"</?code[^>]*>", "`", t)
    t = re.sub(r"<[^>]+>", "", t)
    return H.unescape(t)


# <br> の前後の断片のあいだに Markdown 側で挟まりうる記法（閉じ括弧・リンク URL・強調・上付き・コード）
_GAP = r"(?:\]\([^)]*\)|\[|\*\*|\*|`|\^[^^\s]{1,4}\^|\\)*"


def restore_br(lines, html_text):
    """HTML 版の <td> 内 <br> を手がかりに、Markdown の表行で区切り無しに連結された箇所へ <br> を戻す。

    戻せた数・戻せなかった数・元から区切られていた数（restored, unrestored, already_separated）を返す。照合は <br> の直前の断片の末尾 12 字と直後の断片の先頭 8 字で行い、
    間に Markdown の記法（リンクの `](url)`・`**`・`^2^` 等）が挟まってもよい。`_` は `\\_` にエスケープされている形でも探す。
    戻せなかった <br> は呼び出し側が件数を報告する（欠陥は残る）。
    """
    m = re.search(r"<main[^>]*>(.*)</main>", html_text, re.S)
    b = m.group(1) if m else html_text
    fixed = missed = kept = 0
    for td in re.findall(r"<td[^>]*>(.*?)</td>", b, re.S):
        if not re.search(r"<br\s*/?>", td):
            continue
        parts = [_md_plain(x).strip() for x in re.split(r"<br\s*/?>", td)]
        parts = [x for x in parts if x]
        # セル内の <p> 等で前後に別の段落が付くため、<br> の直前は最後の行、直後は最初の行だけを照合に使う
        parts = [re.split(r"\s*\n\s*", x) for x in parts]
        for x, y in zip(parts, parts[1:]):
            a, c = x[-1][-12:], y[0][:8]
            if not a or not c:
                missed += 1
                continue
            done = False
            # 1) 区切り無しで連結された箇所が残っていれば、最初の 1 か所に <br> を戻す（同じ値の表が複数あるため 1 セル 1 か所）
            for aa, cc in ((a, c), (a.replace("_", "\\_"), c.replace("_", "\\_"))):
                # 直前の断片がリンクの直後の句読点で終わる形（`Azure](url).Not`）も拾うため、末尾の句読点の前にも記法を許す
                if aa[-1:] in ".,;:)":
                    pat = re.escape(aa[:-1]) + _GAP + re.escape(aa[-1]) + "(" + _GAP + ")" + re.escape(cc)
                else:
                    pat = re.escape(aa) + "(" + _GAP + ")" + re.escape(cc)
                rx = re.compile(pat)
                for i, ln in enumerate(lines):
                    if not ln.lstrip().startswith("|"):
                        continue
                    mm = rx.search(ln)
                    if mm:
                        cut = mm.end(0) - len(cc)
                        lines[i] = ln[:cut] + "<br>" + ln[cut:]
                        fixed += 1
                        done = True
                        break
                if done:
                    break
            if done:
                continue
            # 2) 連結箇所が無く、区切られた形（<br> / 空白 / 別の行）で両方の断片があれば、元から失われていない
            sep_rx = [re.compile(re.escape(aa) + r"(\s|<br\s*/?>)+" + _GAP + re.escape(cc))
                      for aa, cc in ((a, c), (a.replace("_", "\\_"), c.replace("_", "\\_")))]
            text = "\n".join(lines)
            if any(r.search(text) for r in sep_rx):
                kept += 1
            else:
                missed += 1
    return fixed, missed, kept


def restore_code(lines, html_text):
    """--html のとき、Markdown のフェンスの中身で非空行が HTML の <pre> より少ない（行が結合された）ブロックを HTML の本文で
    置き換える。対応は空白を除いたテキストの一致で取る（a_code_parity.py と同じ）。置き換えた数を返す。"""
    m = re.search(r"<main[^>]*>(.*)</main>", html_text, re.S)
    b = m.group(1) if m else html_text
    hb = [H.unescape(re.sub(r"<[^>]+>", "", x.group(1))).strip("\n") for x in re.finditer(r"<pre[^>]*>(.*?)</pre>", b, re.S)]
    hs = [re.sub(r"\s+", "", x) for x in hb]
    used = set()
    n = 0
    i = 0
    while i < len(lines):
        mo = FENCE.match(lines[i])
        if not mo:
            i += 1
            continue
        ind = lines[i][: len(lines[i]) - len(lines[i].lstrip())]
        j = i + 1
        while j < len(lines) and not FENCE.match(lines[j]):
            j += 1
        body = lines[i + 1:j]
        sq = re.sub(r"\s+", "", "\n".join(body))
        k = next((x for x, h in enumerate(hs) if x not in used and h == sq), None)
        if k is not None:
            used.add(k)
            mn = sum(1 for x in body if x.strip())
            hl = hb[k].split("\n")
            if mn < sum(1 for x in hl if x.strip()):
                lines[i + 1:j] = [(ind + x) if x.strip() else x for x in hl]
                n += 1
                j = i + 1 + len(hl)
        i = j + 1
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("out")
    ap.add_argument("--base-url")
    ap.add_argument("--moniker")
    ap.add_argument("--pivot")
    ap.add_argument("--drop-notes", action="store_true")
    ap.add_argument("--dedupe-global-params", action="store_true")
    ap.add_argument("--html")
    a = ap.parse_args()
    if os.path.abspath(a.inp) == os.path.abspath(a.out):
        print("refuse: in-place edit", file=sys.stderr)
        return 1
    text = open(a.inp, encoding="utf-8").read()
    if re.match(r"\s*<(!DOCTYPE|html)", text, re.I):
        print("ERROR html-not-markdown", file=sys.stderr)
        return 2
    fm, body = split_front(text)
    if fm.get("locale") and fm["locale"] != "en-us":
        print(f"ERROR locale {fm['locale']} (en-us only)", file=sys.stderr)
        return 2
    base = a.base_url or fm.get("canonicalUrl") or ""
    # 記事 URL（canonicalUrl、拡張子なし）は urljoin で親ディレクトリ基準になり、Hub / Landing は末尾 / で来る
    lines = body.split("\n")
    f0, sep0, lab0 = counts(lines)
    st = {k: 0 for k in ["tabs", "tab_ends", "pivot_blocks_dropped", "moniker_blocks_dropped", "markers_labelled",
                         "labels", "notes_dropped", "other_versions", "global_params_dropped", "links", "zero_width",
                         "h1", "br_restored", "br_unrestored", "br_already_separated", "dropped_fences", "dropped_seps", "dropped_keep_labels"]}
    warns = []
    out = []
    in_f = False
    tab_open = False
    stack = []  # 現在のブロック（zone / moniker）の keep フラグ
    skip_section = False
    global_seen = 0
    skip_global = False
    drop_para = False
    i = 0
    while i < len(lines):
        ln = lines[i]
        keep = all(stack)
        if FENCE.match(ln):
            in_f = not in_f
            if keep and not skip_section and not skip_global and not drop_para:
                out.append(ln)
            elif not in_f:
                pass
            else:
                st["dropped_fences"] += 1
            i += 1
            continue
        if in_f:
            if keep and not skip_section and not skip_global and not drop_para:
                out.append(ln)
            i += 1
            continue
        s = ln.strip()
        # --- 節単位の除去（az の版切り替え節 / 重複する Global Parameters） ---
        if ln.startswith("## "):
            skip_section = ln.strip() == "## Other Supported Versions"
            if skip_section:
                st["other_versions"] += 1
            skip_global = False
        if s == "Global Parameters":
            global_seen += 1
            if a.dedupe_global_params and global_seen > 1:
                skip_global = True
                st["global_params_dropped"] += 1
            else:
                ln = ln.replace("Global Parameters", "**Global Parameters**")
        if skip_section or skip_global:
            # 落とした節の表区切り・重要ラベルも不変条件の差し引きに入れる
            if SEP.match(ln):
                st["dropped_seps"] += 1
            if s in KEEP_LABELS:
                st["dropped_keep_labels"] += 1
            i += 1
            continue
        # --- zone / moniker ---
        mz, mm = ZONE_OPEN.match(ln), MON_OPEN.match(ln)
        if mz or mm:
            kind = "pivot" if mz else "moniker"
            rng = mz.group(2) if mz else mm.group(1)
            want = a.pivot if mz and mz.group(1) == "pivot" else (a.moniker if mm else None)
            if mz and mz.group(1) == "target":
                ok = rng == "docs"  # target="chromeless" は Learn の別体裁向け
            elif want:
                r = range_match(rng, want)
                if r is None:
                    warns.append(f"{kind} range not evaluable, kept: {rng}")
                    ok = True
                else:
                    ok = r
            else:
                ok = True
                warns.append(f"{kind} block kept without selection: {rng}")
                if keep:
                    out.append(f"<!-- {kind}: {rng} -->")
                    st["markers_labelled"] += 1
            if not ok:
                st["pivot_blocks_dropped" if mz else "moniker_blocks_dropped"] += 1
            stack.append(ok)
            i += 1
            continue
        if ZONE_END.match(ln) or MON_END.match(ln):
            if stack:
                stack.pop()
            if keep and not (a.pivot or a.moniker):
                out.append("<!-- end -->")
            i += 1
            continue
        if not keep:
            if SEP.match(ln):
                st["dropped_seps"] += 1
            if s in KEEP_LABELS:
                st["dropped_keep_labels"] += 1
            i += 1
            continue
        # --- 段落単位の除去（--drop-notes） ---
        if drop_para:
            if s == "":
                drop_para = False
            i += 1
            continue
        # --- H1 ---
        if ln.startswith("# ") and st["h1"] == 0 and not TAB.match(ln):
            new = re.sub(r"\s*\|\s*Microsoft Learn\s*$", "", ln)
            if a.html:
                hm = re.search(r"<h1[^>]*>(.*?)</h1>", open(a.html, encoding="utf-8").read(), re.S)
                if hm:
                    new = "# " + H.unescape(re.sub(r"<[^>]+>", "", hm.group(1))).strip()
            ln = new
            st["h1"] = 1
        # --- タブ ---
        mt = TAB.match(ln)
        if mt:
            ln = f"**{mt.group(2)}**"
            tab_open = True
            st["tabs"] += 1
        elif s == "---" and tab_open:
            # タブ群の境界を失わないよう、閉じの `---`（水平線と紛らわしい）を目印のコメントに置き換える
            tab_open = False
            st["tab_ends"] += 1
            out.append("<!-- tabs-end -->")
            i += 1
            continue
        # --- コールアウトのラベル ---
        if s in LABELS:
            indent = ln[: len(ln) - len(ln.lstrip())]
            if a.drop_notes and s in ("Note", "Tip"):
                # ラベル行・続く空行・次の段落（空行まで）を落とす
                st["notes_dropped"] += 1
                j = i + 1
                while j < len(lines) and lines[j].strip() == "":
                    j += 1
                i = j
                drop_para = True
                continue
            ln = f"{indent}**{s}**"
            st["labels"] += 1
        # --- リンク / ゼロ幅 ---
        if base:
            def rep(m):
                st["links"] += 1
                return m.group(1) + fix_link(m.group(2), base) + m.group(3)
            ln = LINK.sub(rep, ln)
        z = len(re.findall("[​‌‍﻿]", ln))
        if z:
            st["zero_width"] += z
            ln = re.sub("[​‌‍﻿]", "", ln)
        out.append(ln)
        i += 1
    if a.html:
        _h = open(a.html, encoding="utf-8").read()
        st["br_restored"], st["br_unrestored"], st["br_already_separated"] = restore_br(out, _h)
        st["code_restored"] = restore_code(out, _h)
    # 先頭の空行を除く
    while out and out[0].strip() == "":
        out.pop(0)
    f1, sep1, lab1 = counts(out)
    bad = []
    if f1 + st["dropped_fences"] != f0:
        bad.append(f"fences {f0}->{f1} (dropped by selection {st['dropped_fences']})")
    if sep1 + st["dropped_seps"] != sep0:
        bad.append(f"table_separators {sep0}->{sep1} (dropped {st['dropped_seps']})")
    kept_before = sum(lab0[k] for k in KEEP_LABELS)
    kept_after = sum(lab1[k] for k in KEEP_LABELS)
    if kept_after + st["dropped_keep_labels"] != kept_before:
        bad.append(f"Important/Warning/Caution {kept_before}->{kept_after} (dropped by selection {st['dropped_keep_labels']})")
    open(a.out, "w", encoding="utf-8").write("\n".join(out).rstrip("\n") + "\n")
    meta = {k: fm.get(k, "") for k in ["title", "canonicalUrl", "locale", "updated_at", "git_commit_id", "gitcommit",
                                        "original_content_git_url", "source_path", "ms.service", "ms.date", "monikers",
                                        "defaultMoniker", "page_type", "toc_rel"]}
    meta["cleaned_from"] = os.path.abspath(a.inp)
    meta["options"] = {"moniker": a.moniker, "pivot": a.pivot, "drop_notes": a.drop_notes,
                       "dedupe_global_params": a.dedupe_global_params, "html": bool(a.html)}
    json.dump(meta, open(a.out + ".meta.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{os.path.basename(a.inp)}\tlines {len(text.splitlines())}->{len(out)}\tfences {f0}->{f1}\tseps {sep0}->{sep1}\t"
          + " ".join(f"{k}={v}" for k, v in st.items() if v), file=sys.stderr)
    for w in sorted(set(warns)):
        print("WARN " + w, file=sys.stderr)
    if bad:
        print("INVARIANT " + "; ".join(bad), file=sys.stderr)
        return 4
    return 0


if __name__ == "__main__":
    sys.exit(main())
