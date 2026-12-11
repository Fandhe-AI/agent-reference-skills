"""Terraform AzureRM provider のドキュメントの機械転記（decisions.md 2026-12-02: azure-terraform、MPL-2.0 表示、例は verbatim）。
hashicorp/terraform-provider-azurerm のタグ v5.15.0（commit 78bd7e69）の `website/docs/**` 1,672 ファイルを、1 ファイル 1 ページで
`azure-terraform/references/azurerm/<kind>/<name>.md` に写す。

変えるのは次だけ（各ページの `## Notes` の `- Changes:` 行に同じことを書く。MPL-2.0 は改変版にも同じライセンスと原本の所在の表示を求める）:
- YAML frontmatter（subcategory / layout / page_title / description）を外し、`source:` に原本の URL（タグ固定）を置く
- 原本の H2 以下の見出しを 1 段下げ、テンプレートの `## Signature / Usage` の下に入れる（H1 は原本のまま）。fence の中は触らない
- リンク: 写したページを指すもの（`x.html`、`../r/x.html`、`/docs/providers/azurerm/r/x.html`）はこのスキル内の相対リンクに、
  それ以外のサイト相対パス・空のリンクは文字（`text (`target`)` / `text`）にする（スキル外を指して壊れるため）
- 行頭のハードタブはスペース 4 個に（markdownlint MD010。fence の中は触らない）

Usage: python3 -I gen_azurerm.py DOCS_DIR OUT_DIR [--allow-existing]
"""
import argparse
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_common import RETRIEVED, code, esc, page, readme, require_empty, write  # noqa: E402

TAG, SHA = "v5.15.0", "78bd7e69c273b4017d85e135a61445218ea1935c"
BLOB = f"https://github.com/hashicorp/terraform-provider-azurerm/blob/{TAG}/website/docs/"
SK = "azure-terraform"
KIND = {"r": "resources", "d": "data-sources", "list-resources": "list-resources", "ephemeral-resources": "ephemeral-resources",
        "actions": "actions", "functions": "functions", "guides": "guides", "": "provider"}


# 原本にコードの無いページ → (借りる関連ページ, fence の開始行, 終了行)。行番号は pin した v5.15.0 の原本で確かめ、生成時にも fence か検査する
BORROW = {
    "d/nat_gateway.html.markdown": ("r/nat_gateway.html.markdown", 14, 28),   # データソースと同名のリソースの例（azurerm_nat_gateway）
}


def target_of(rel):
    """原本の相対パス（website/docs 基準、.html.markdown）→ 転記先（references/azurerm 基準）"""
    d, f = os.path.split(rel)
    name = f[:-len(".html.markdown")]
    return f"{KIND.get(d, d)}/{name}.md"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("docs")
    ap.add_argument("out")
    ap.add_argument("--allow-existing", action="store_true")
    a = ap.parse_args()
    if not a.allow_existing:
        require_empty(a.out)
    files = sorted(os.path.relpath(os.path.join(dp, f), a.docs) for dp, _, fs in os.walk(a.docs) for f in fs
                   if f.endswith(".html.markdown"))
    known = {f[:-len(".html.markdown")]: f for f in files}           # "r/storage_account" -> 原本
    base = os.path.join(a.out, SK, "references", "azurerm")
    rows = collections.defaultdict(list)
    tot = collections.Counter()
    for rel in files:
        txt = open(os.path.join(a.docs, rel), encoding="utf-8").read()
        fm = {}
        m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
        if m:
            for k, v in re.findall(r"^([a-z_]+):\s*(.*(?:\n  .*)*)", m.group(1), re.M):
                fm[k] = re.sub(r"^[|>]-?\s*", "", v.strip()).strip().strip('"')
            txt = txt[m.end():]
        tgt = target_of(rel)
        here = os.path.dirname(tgt)
        changed = collections.Counter()

        def fix_link(mm):
            label, href = mm.group(1), mm.group(2)
            if not href:
                changed["empty links shown as text"] += 1
                return label
            if re.match(r"^(https?:|mailto:|#)", href):
                return mm.group(0)
            h, _, frag = href.partition("#")
            cand = None
            p = re.sub(r"^/docs/providers/azurerm/", "", h)
            p = os.path.normpath(os.path.join(os.path.dirname(rel), p)) if not h.startswith("/") else p
            p = re.sub(r"\.html$", "", p)
            if p in known or (p == "index" and "index" in known):
                cand = os.path.relpath(target_of(known[p]), here)
            if cand and target_of(known[p]) <= tgt:
                changed["links to copied pages made relative"] += 1
                return f"[{label}]({cand}{'#' + frag if frag else ''})"
            if cand:
                # 後ろ（パスの並びで後）のページへのリンクは文字にする。互いに指し合うページ（linux_web_app ⇔ *_slot 等 10 ページ・
                # 7,664 行）が 1 PR の上限を超える強連結成分になるのを避けるため（plan_units.py はリンク先を先の PR に置く）
                changed["links to later copied pages shown as text"] += 1
                return f"{label} (see `azurerm/{target_of(known[p])}`)"
            changed["other site-relative links shown as text"] += 1
            return f"{label} (`{href}`)"
        out, fence = [], None
        lst = {"in": False, "ol": False, "stack": []}
        lines = txt.split("\n")
        for ln in lines:
            st = ln.lstrip()
            fm_ = re.match(r"^(`{3,}|~{3,})", st)
            if fence:
                out.append(ln)
                if fm_ and st.startswith(fence):
                    fence = None
                continue
            if fm_ and fm_.group(1) not in st[len(fm_.group(1)):]:
                # 同じ行で閉じる ```...```（cdn_frontdoor_secret 等）は fence ではなくインラインのコード
                fence = fm_.group(1)
                out.append(ln)
                continue
            h = re.match(r"^(#{2,5}) (.*)$", ln)
            if h:
                ln = "#" + h.group(1) + " " + h.group(2)
                changed["headings demoted"] += 1
            if ln.startswith("\t"):
                ln = re.sub(r"^\t+", lambda t: "    " * len(t.group(0)), ln)
                changed["leading tabs"] += 1
            # 以下は Markdown の書式だけの正規化（markdownlint の MD004 / MD007 / MD012 / MD030 / MD035 / MD003 / MD037。
            # 文言・コードは変えない。変えた種類と件数は Changes 行に出る）
            if st == "":
                if ln != "":
                    changed["whitespace-only lines emptied"] += 1
                ln = ""
                if out and out[-1] == "":
                    changed["repeated blank lines collapsed"] += 1
                    continue
                out.append(ln)
                continue
            if re.match(r"^\s*\d+[.)] ", ln):
                lst["ol"] = True
                lst["in"] = True
            if re.match(r"^\s*[*+]\s*$", ln):
                changed["empty list items `*` changed to `-`"] += 1
                ln = ln.split("*")[0].split("+")[0] + "-"
            li = re.match(r"^(\s*)([-*+])( +)(\S.*)$", ln)
            if li and not re.match(r"^\s*([-*_])( *\1){2,}\s*$", ln):
                ind, mk, sp, rest = li.groups()
                n = len(ind.expandtabs(4))
                if not lst["in"]:
                    lst["stack"] = []
                    lst["ol"] = False
                lst["in"] = True
                if not lst["ol"]:
                    stk = lst["stack"]
                    while stk and stk[-1] > n:
                        stk.pop()
                    if not stk or stk[-1] != n:
                        stk.append(n)
                    want = " " * (2 * (len(stk) - 1))
                    if want != ind:
                        changed["list items re-indented"] += 1
                        ind = want
                if mk != "-":
                    changed[f"list markers `{mk}` changed to `-`"] += 1
                if sp != " ":
                    changed["extra spaces after list markers removed"] += 1
                ln = ind + "- " + rest
            elif not ln.startswith((" ", "\t")) and not re.match(r"^\d+[.)] ", ln):
                lst["in"] = False
                lst["ol"] = False
            hr = re.match(r"^\s*([-*_])( *\1){2,}\s*$", ln)
            if hr:
                if ln != "---":
                    changed["horizontal rules written as `---`"] += 1
                ln = "---"
                if out and out[-1] != "":
                    changed["blank lines inserted before a `---` rule that followed text"] += 1
                    out.append("")
            else:
                segs = re.split(r"(`+[^`]*`+)", ln)
                new = "".join(sg if i % 2 else re.sub(r"(?<=\s)\*(?=\s)", r"\\*", sg) for i, sg in enumerate(segs))
                if new != ln:
                    changed["lone asterisks escaped"] += 1
                    ln = new
            ln = re.sub(r"(?<!!)\[([^\]\n]*)\]\(([^)\s]*)\)", fix_link, ln)
            out.append(ln)
        body = "\n".join(out).strip("\n")
        h1 = re.search(r"^# (.*)$", body, re.M)   # re.match は本文先頭しか見ず、先頭がコメント等のページで H1 が残った
        title = h1.group(1).strip() if h1 else (fm.get("page_title") or rel)
        if h1:
            pre, post = body[:h1.start()].rstrip("\n"), body[h1.end():].lstrip("\n")
            body = (pre + "\n\n" + post if pre else post).strip("\n")
        has_code = bool(re.search(r"^\s*(```|~~~)", body, re.M))
        src = BLOB + rel
        notes = [f"- Source: {src} (hashicorp/terraform-provider-azurerm tag {TAG}, commit {SHA}, retrieved {RETRIEVED})",
                 "- License: MPL-2.0. This page is a modified copy of the file above, distributed under the Mozilla Public License 2.0; "
                 "the license text is in [LICENSE.md](../../../LICENSE.md).",
                 "- Changes: the YAML frontmatter was removed" + (f" (subcategory: {esc(fm['subcategory'])})" if fm.get("subcategory") else "") +
                 "; headings below the title were moved one level down under Signature / Usage" +
                 ("; " + "; ".join(f"{k} ({v})" for k, v in sorted(changed.items()) if k != "headings demoted") if any(
                     k != "headings demoted" for k in changed) else "") + "."]
        if not has_code and rel in BORROW:
            # 原本にコードの無いページは、担当範囲内（azure-terraform）の関連ページの例を verbatim で借りる（skill-update-pitfalls.md の
            # 通常規則。AGENTS.md の azure-* の例外で fence を省けるのは rbac・azure-services-index・Learn のガイドだけ）
            brel, la, lb = BORROW[rel]
            bl = open(os.path.join(a.docs, brel), encoding="utf-8").read().split("\n")
            assert bl[la - 1].startswith("```") and bl[lb - 1] == "```", (brel, la, lb)
            snip = (f"Snippet taken from {BLOB}{brel}#L{la}-L{lb} (the example of the related page `{brel}`, "
                     f"lines {la}-{lb}, verbatim; the source of this page has no example):" + "\n\n" + "\n".join(bl[la - 1:lb]))
            k = body.find("\n### ")   # 導入文の後・最初の小見出しの前に置く
            body = body + "\n\n" + snip if k < 0 else body[:k] + "\n\n" + snip + "\n" + body[k:]
            notes.append(f"- Example borrowed: the source page has no code block, so the example above is taken verbatim from the related "
                         f"page {BLOB}{brel} (lines {la}-{lb}).")
            tot["pages with a borrowed example"] += 1
        elif not has_code:
            raise SystemExit(f"no code and no related page to borrow from: {rel} (add it to BORROW or merge it into a related page)")
        t = page(src, title, [body], [], notes, ["- [README](./README.md)"])
        write(os.path.join(base, tgt), t)
        d = os.path.dirname(tgt)
        rows[d].append((code(title) if title.startswith("azurerm_") else esc(title),
                        esc(fm.get("description") or fm.get("page_title") or ""), os.path.basename(tgt)))
        tot["pages"] += 1
        tot["without_code"] += 0 if has_code else 1
        for k, v in changed.items():
            tot[k] += v
    for d, rr in rows.items():
        write(os.path.join(base, d, "README.md"), readme(d, sorted(rr, key=lambda x: x[2])))
    write(os.path.join(base, "README.md"), readme("azurerm", [(code(d), f"{len(rr)} pages", f"{d}/README.md") for d, rr in sorted(rows.items())]))
    print(f"azurerm: {dict(tot)}")


if __name__ == "__main__":
    main()
