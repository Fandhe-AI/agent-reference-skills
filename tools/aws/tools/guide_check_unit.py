#!/usr/bin/env python3 -I
"""AWS 波 1 の手書きガイド 1 unit の出力を、その unit の入力（整形済み docs twin）と機械照合する（brief-guides.md task 6）。

Azure の guide_check_unit.py（_/tools/azure/tools/、読み取り専用の先例）に倣い、AWS の規則に合わせた版:
  - AWS のガイドには fence の例外が無い（AGENTS.md。例外は aws-* の機械生成ページだけ）。コードの無いページは、同じスキルの
    関連ページから verbatim で借りた fence（直前の非空行が `Snippet taken from <URL>`）を置く。借用元 URL は
    data/guides/pages/_index.tsv に同じスキルの取得済みページとして載っていること、fence が借用元の入力に一字一句含まれること
    を照合する（AGENTS.md / skill-update-pitfalls.md「無関係な借用は不可」は機械判定できないため、同じカテゴリ以外からの借用は
    WARN を出す）。
  - Azure の C# / Java / Go の削除・"No official example" の行は AWS には適用しない（"- No official example:" があれば NG）。
  - pin は取得日 + Document history の日付（ガイド単位、_doc_history.tsv）。`- Source:` 行に html_url・取得日が要る。

Usage: python3 -I guide_check_unit.py <unit.tsv> <worktree_root> [--strict-prose] [--check-skills] [--twin-cache <dir>]
       [--rows <_rows.tsv>]
  --rows（波 2 以降、2026-12-11）: 行の索引（data/guides/w2/<skill>/_rows.tsv）を明示する。このときは編集者の
  `- Caution:` 行も NG にする（現行規則: 新たに書かない）
検査（違反は NG 行、終了コード 1）:
  - unit の各 target_path が存在する（分割は <name>-*.md でもよい。統合は unit 内の別ページの Notes にその URL があればよい）
  - frontmatter の `source:` が行の html_url（docs.aws.amazon.com の .html。boto3 は rst ではなく docs の html_url）
  - `## Notes` の `- Source:` 行がその URL と取得日（YYYY-MM-DD）を含む
  - 出力ページの各 fence が、(a) そのページの入力の fence に一字一句含まれる、(b) 直前が `Snippet taken from <URL>` で、
    その URL の入力に含まれる、(c) 直前が `Adapted (not in the official docs):` のいずれか
  - 1 ページ 1,500 行・100,000 バイト以下、`- No official example:` の行が無い
  - カテゴリ README に各ページの行（`](./<file>.md)`）がある
  - 散文の照合（--strict-prose で NG、既定は WARN）: Signature / Usage と Options / Props の各行が unit の入力（と借用元）に
    部分文字列として含まれること。行全体が入力に無い表の行は、セル（と `<br>` で分けた各行）ごとに同じ規則で照合する
    （ユーザー決定 2026-12-06、PR #1915: 原文の定義リストを Options / Props の表にしたもの。_table_row_ok）
  - --check-skills: $A/tools/check_skills.py を --expect-prefix 'AWS (Amazon Web Services) の' と --license-draft で実行
  - 同じガイドの別ページの twin（ユーザー決定 2026-12-05、PR #1872）: ページの Notes の `- Corrected from the official docs:`
    行または `- Source:` 行に明記された URL のうち、そのページの html_url と同じガイドの配下（同じディレクトリの
    https://docs.aws.amazon.com/.../*.html）にあるものに限り、その twin も散文の照合先に加える。twin は
    --twin-cache <dir>（scratchpad に clean_twin.py で整形して保存。<dir>/<URL のパス>.md）を優先し、無ければ
    取得済みの入力（行の索引の input_path）を使う。どちらも無い URL は WARN を出して照合先に加えない
"""
import csv
import glob
import os
import re
import subprocess
import sys

DROP_FENCE = {"java", "javav2", "csharp", "cs", "c#", "go", "golang", "kotlin", "php", "ruby", "swift", "cpp", "c++",
              "sap-abap", "scala", "perl", "vb", "vbnet", "objectivec", "objective-c", "objc"}
DROP_TAB = re.compile(r"^(\.NET|SDK for \.NET.*|C\\?#|Java|SDK for Java.*|Java .*|Go|SDK for Go.*|Kotlin|SDK for Kotlin.*|PHP|"
                      r"SDK for PHP.*|Ruby|SDK for Ruby.*|Swift|SDK for Swift.*|C\\?\+\\?\+|SDK for C\\?\+\\?\+.*|SAP ABAP|"
                      r"PowerShell|AWS Tools for PowerShell.*|Tools for PowerShell.*|Scala|Perl|"
                      # 2026-12-11（波 2 aws-cognito）: モバイル SDK のタブ（決定 4 の範囲外の言語）
                      r"Android|iOS.*|Objective-C|Unity|Xamarin.*)$", re.I)
FENCE_OPEN = re.compile(r"^(\s*)(```+|~~~+)\s*([A-Za-z0-9_+.#-]*)")
PAGE_LINES, PAGE_BYTES = 1500, 100000
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# 2026-12-08 ユーザー判断: AWS Managed Policy Reference のポリシー定義ページだけは、スキルの取得済みページ外でも借用元にできる。
# 照合先はそのページの Markdown twin を保存したローカルの写し（<dir>/<PolicyName>.md）で、fence が写しの fence と完全一致する場合だけ OK
MANAGED_POLICY_REF = re.compile(r"^https://docs\.aws\.amazon\.com/aws-managed-policy/latest/reference/([A-Za-z0-9_+=,.@-]+)\.html$")
MANAGED_POLICY_DIR = os.environ.get(
    "GCU_MANAGED_POLICY_DIR",
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "managed-policy-ref"))
# 2026-12-08 ユーザー判断（PR #2023）: AWS CLI User Guide のコード例ページ（cli_<service>_code_examples.html）も、
# スキルの取得済みページ外の借用元にできる。照合先は Markdown twin を保存したローカルの写し（<dir>/<service>.md）で、
# fence が写しの fence と完全一致する場合だけ OK（Managed Policy Reference と同じ仕組み）
CLI_CODE_EXAMPLES = re.compile(r"^https://docs\.aws\.amazon\.com/cli/latest/userguide/cli_([a-z0-9-]+)_code_examples\.html$")
CLI_CODE_EXAMPLES_DIR = os.environ.get(
    "GCU_CLI_CODE_EXAMPLES_DIR",
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "cli-code-examples"))
# 2026-12-11 ユーザー判断（leftovers-20261211 issue 2b）: aws-dynamodb の RedshiftforDynamoDB-copy-data がリンクする Amazon Redshift
# Database Developer Guide のページも借用元にできる（同じ仕組み）。照合先は data/guides/pages/_borrow/redshift-dg/<page>.md
# （clean_twin.py で整形した twin、_sources.tsv に取得日と sha256）で、fence が写しの fence と完全一致する場合だけ OK
REDSHIFT_DG = re.compile(r"^https://docs\.aws\.amazon\.com/redshift/latest/dg/([A-Za-z0-9_.-]+)\.html$")
REDSHIFT_DG_DIR = os.environ.get(
    "GCU_REDSHIFT_DG_DIR",
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "guides", "pages", "_borrow", "redshift-dg"))


def fences(text):
    out = []
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        m = FENCE_OPEN.match(lines[i])
        if m:
            ind, tick, lang = m.groups()
            j = i + 1
            body = []
            while j < len(lines) and not re.match(r"^\s*" + re.escape(tick[0]) * 3, lines[j]):
                body.append(lines[j][len(ind):] if lines[j].startswith(ind) else lines[j].lstrip())
                j += 1
            k = i - 1
            while k >= 0 and not lines[k].strip():
                k -= 1
            prev = lines[k].strip() if k >= 0 else ""
            out.append((lang.lower(), "\n".join(x.rstrip() for x in body).strip("\n"), prev, i + 1))
            i = j + 1
            continue
        i += 1
    return out


def norm(s):
    return "\n".join(x.rstrip() for x in s.split("\n")).strip("\n")


def rst_blocks(text):
    """boto3 の rst の literal block（`.. code-block::` と `::` の後の字下げブロック）を fence 相当として返す。"""
    out = []
    ls = text.split("\n")
    i = 0
    while i < len(ls):
        if re.match(r"^\s*\.\. code-block::", ls[i]) or (ls[i].rstrip().endswith("::") and not ls[i].lstrip().startswith("..")):
            base = len(ls[i]) - len(ls[i].lstrip())
            j = i + 1
            while j < len(ls) and (not ls[j].strip() or ls[j].lstrip().startswith(":")):
                j += 1
            body = []
            ind = None
            while j < len(ls) and (not ls[j].strip() or len(ls[j]) - len(ls[j].lstrip()) > base):
                if ls[j].strip() and ind is None:
                    ind = len(ls[j]) - len(ls[j].lstrip())
                body.append(ls[j][ind or 0:] if ls[j].strip() else "")
                j += 1
            out.append(norm("\n".join(body)))
            i = j
            continue
        i += 1
    return out


def input_fences(path):
    if not path or not os.path.exists(path):
        return []
    t = open(path, encoding="utf-8").read()
    fs = [norm(f[1]) for f in fences(t)]
    if path.endswith(".rst.txt"):
        fs += rst_blocks(t)
    return fs


# 2026-12-11（leftovers-20261211 の issue 5・6a・6b）: 従来の照合（_norm）で見つからない行だけ、twin の変換で生じた表記の
# 違いを同一視してもう一度照合する（_canon。従来どおり通る行・NG の行は変わらない追加の緩和）。同一視するのは 2 点だけ:
# (1) `\_` `\*` `\+` のバックスラッシュ（twin はコードスパンの中にも入れる。HTML 版には無い）、
# (2) リンク全体を囲むコードスパン `` `[name](url)` `` と ``[`name`](url)``（HTML 版は <code><a href="url">name</a></code>。
#     スパン内の前後の空白も詰める）。出力・入力・Corrected の引用の 3 つに同じ変換をかける
BS_ESC = re.compile(r"\\([_*+])")
CODE_LINK = re.compile(r"`\s*\[([^\]`]*)\]\(([^)\s]+)\)\s*`")


def _canon(n):
    n = CODE_LINK.sub(lambda m: "[`" + m.group(1).strip() + "`](" + m.group(2) + ")", n)
    return BS_ESC.sub(r"\1", n)


_CANON_POOL = {}


def _canon_pool(pool):
    # 直前のページの pool と同じオブジェクトのときだけ使い回す（参照を保持するので id の再利用で取り違えない）
    if _CANON_POOL.get("src") is not pool:
        _CANON_POOL["src"] = pool
        _CANON_POOL["canon"] = "\n".join(_canon(x) for x in pool.split("\n"))
    return _CANON_POOL["canon"]


def _canon_ok(n, pool, quotes):
    p2 = _canon_pool(pool)
    n2 = _canon(n)
    return n2 in p2 or _corrected_ok(n2, p2, [_canon(q) for q in quotes])


def _norm(s):
    s = s.replace("<br>", "").replace("\\`", "`").replace("\\|", "|")
    s = re.sub(r"^\s*(>\s*)*", "", s)
    s = re.sub(r"^([-*+]|\d+\.)\s+", "", s)
    s = re.sub(r"\[\s+", "[", re.sub(r"\s+\]\(", "](", s))  # MD039: リンク文字列の前後の空白は詰めてよい
    s = re.sub(r"\]\(\s+", "](", s)  # リンク先 URL の先頭の空白（原文の `]( https://...)`）も詰めてよい
    return re.sub(r"\s+", " ", s).strip()


def prose_misses(text, pool):
    # MD051 の機械的変更: 本文の自ページ内リンク `(#frag)` は、見出しに無いアンカーを避けるため
    # frontmatter の source（自ページの URL）+ `#frag` の絶対 URL にしてよい。照合前に `(#frag)` へ戻す
    m = re.match(r"^---\n.*?^source:\s*(\S+)\s*$.*?\n---\n", text, flags=re.S | re.M)
    self_url = m.group(1) if m else None
    corrected = _corrected_quotes(text)
    body = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
    if self_url:
        body = body.replace("](" + self_url + "#", "](#")
    body = body.split("\n## Notes", 1)[0]
    miss = []
    in_f = False
    for ln in body.split("\n"):
        if FENCE_OPEN.match(ln):
            in_f = not in_f
            continue
        s = ln.strip()
        if in_f or not s or s.startswith("#") or re.match(r"^\|?\s*:?-{3,}", s) or re.match(r"^>?\s*\[!\w+\]$", s):
            continue
        if re.match(r"^\*{1,2}[^*]+\*{1,2}$", s) or s.startswith(("Adapted (not in the official docs):", "Snippet taken from", "Text taken from https://docs.aws.amazon.com/")):
            continue
        n = _norm(ln)
        if len(n) < 8:
            continue
        if n not in pool and not _corrected_ok(n, pool, corrected) and not _table_row_ok(s, pool, corrected) \
                and not _canon_ok(n, pool, corrected) and not _table_row_ok(s, pool, corrected, canon=True):
            miss.append(n[:100])
    return miss


TABLE_CELL_SPLIT = re.compile(r"(?<!\\)\|")


def _table_row_ok(s, pool, quotes, canon=False):
    """ユーザー決定 2026-12-06（PR #1915）: 原文の定義リストを Options / Props の表にした行を許容する（追加のみの緩和）。

    行全体が入力に無い表の行（`|` で始まる行）に限り、エスケープされていない `|` でセルに分け、各セルを `<br>` で
    行に分けて、各行を他の散文の行と同じ規則（_norm 後 8 字未満は対象外、入力の部分文字列か Corrected の範囲だけの
    書き換え）で照合する。全セルの全行が照合できたときだけ True。表の行以外は常に False（従来どおり）。"""
    if not s.startswith("|"):
        return False
    row = s.strip()[1:]
    if row.endswith("|") and not row.endswith("\\|"):
        row = row[:-1]
    cells = TABLE_CELL_SPLIT.split(row)
    parts = [p for c in cells for p in re.split(r"<br\s*/?>", c)]
    checked = 0
    for p in parts:
        n = _norm(p)
        if len(n) < 8:
            continue
        checked += 1
        if n not in pool and not _corrected_ok(n, pool, quotes) and not (canon and _canon_ok(n, pool, quotes)):
            return False
    return checked > 0


def _corrected_quotes(text):
    """Notes の `- Corrected from the official docs: the source says "<原文>"; ...` と
    `- Adapted (not in the official docs): the source says "<原文>"; ...` から原文の引用を取る。"""
    notes = text.split("\n## Notes", 1)[1] if "\n## Notes" in text else ""
    out = []
    for m in re.finditer(r'^- (?:Corrected from the official docs|Adapted \(not in the official docs\)): the source says "(.+?)";', notes, re.M):
        q = _norm(m.group(1))
        if len(q) >= 3:
            out.append(q)
    return out


def _corrected_ok(n, pool, quotes):
    """本文の行が、入力のある行の Corrected 行で引用した原文の範囲だけを書き換えたものなら許容する。"""
    import difflib
    for q in quotes:
        for src in pool.split("\n"):
            i = src.find(q)
            if i < 0:
                continue
            ops = difflib.SequenceMatcher(None, src, n, autojunk=False).get_opcodes()
            if all(tag == "equal" or (i <= a1 and a2 <= i + len(q)) for tag, a1, a2, b1, b2 in ops):
                return True
    return False


def named_guide_twins(notes, html_url, idx, cache):
    """Notes の Corrected / Source 行に明記された、同じガイド配下の別ページの twin のパスを返す（ユーザー決定 2026-12-05）。

    照合先を広げすぎないため、(1) `- Corrected from the official docs:` か `- Source:` で始まる Notes の行にある URL だけ、
    (2) ページ自身の html_url と同じディレクトリ（同じガイド）の .html だけ、(3) ページ自身は除く、に限る。"""
    base = html_url.rsplit("/", 1)[0] + "/"
    found, missing, seen = [], [], set()
    for ln in notes.split("\n"):
        # 2026-12-08 ユーザー判断: `- Text taken from <同じガイドの別ページ URL>` の twin も照合先にする（本文の `Text taken from` 行の引用用）
        if not ln.startswith(("- Corrected from the official docs:", "- Source:", "- Text taken from ")):
            continue
        for u in re.findall(r"https://docs\.aws\.amazon\.com/[^\s\"'<>()]+?\.html", ln):
            if not u.startswith(base) or u == html_url or "/" in u[len(base):] or u in seen:
                continue
            seen.add(u)
            path = ""
            if cache:
                c = os.path.join(cache, u[len("https://docs.aws.amazon.com/"):][:-len(".html")] + ".md")
                path = c if os.path.exists(c) else ""
            if not path and u in idx and os.path.exists(idx[u]["input_path"]):
                path = idx[u]["input_path"]
            if path:
                found.append((u, path))
            else:
                missing.append(u)
    return found, missing


def main():
    strict = "--strict-prose" in sys.argv
    cache = sys.argv[sys.argv.index("--twin-cache") + 1] if "--twin-cache" in sys.argv else ""
    rows_opt = sys.argv[sys.argv.index("--rows") + 1] if "--rows" in sys.argv else ""
    unit, root = [x for x in sys.argv[1:] if not x.startswith("--") and x not in (cache, rows_opt)][:2]
    named_used = 0
    rows = list(csv.DictReader(open(unit, encoding="utf-8"), delimiter="\t"))
    sk = rows[0]["target_path"].split("/")[1]
    # v2 以降の unit（out/guides-units-v<N>/）は同じ版の行の索引 data/guides/v<N>/_rows.tsv で照合する
    # （v3 で option から include にした sdkref / template-reference は pages/_index.tsv に input_path が無い）
    mv = re.search(r"guides-units-v(\d+)", unit)
    vr = os.path.join(A, "data", "guides", f"v{mv.group(1)}", "_rows.tsv") if mv else ""
    src_idx = vr if vr and os.path.exists(vr) else os.path.join(A, "data", "guides", "pages", "_index.tsv")
    if rows_opt:
        if not os.path.exists(rows_opt):
            print(f"NG --rows {rows_opt} does not exist")
            return 2
        src_idx = rows_opt
    idx = {r["html_url"]: r for r in csv.DictReader(open(src_idx, encoding="utf-8"), delimiter="\t")
           if r["skill"] == sk and r.get("input_path")}
    idx_url = {r["url"]: r for r in idx.values()}
    ng, warn = [], []
    texts = {r["url"]: open(r["input_path"], encoding="utf-8").read() for r in rows
             if r["input_path"] and os.path.exists(r["input_path"])}
    donors_used = {}
    prose_total = pages_checked = borrowed = adapted = 0
    # 分割ページ（<target>-*.md）の glob は、同じ unit の別の行が自分の target_path として持つページを拾わない。
    # merge-short の親（access-policies-create 等）を統合して置かなかったとき、兄弟の行のページ
    # （access-policies-create-cli 等）を親の URL で照合して誤って NG にしていた（PR #1844）。
    own_targets = {os.path.join(root, r["target_path"]) for r in rows}
    for r in rows:
        tp = os.path.join(root, r["target_path"])
        cands = [tp] if os.path.exists(tp) else sorted(
            f for f in glob.glob(tp[:-3] + "-*.md") if f not in own_targets)
        if not cands:
            hit = False
            for r2 in rows:
                p2 = os.path.join(root, r2["target_path"])
                for f in [p2] + glob.glob(p2[:-3] + "-*.md"):
                    if os.path.exists(f) and r["html_url"] in open(f, encoding="utf-8").read():
                        hit = True
            if not hit:
                ng.append(f"NG missing page {r['target_path']} (and URL not cited in any page of the unit)")
            continue
        own = input_fences(r["input_path"])
        for p in cands:
            pages_checked += 1
            t = open(p, encoding="utf-8").read()
            rel = os.path.relpath(p, root)
            nl, nb = t.count("\n"), len(t.encode("utf-8"))
            if nl > PAGE_LINES or nb > PAGE_BYTES:
                ng.append(f"NG {rel}: {nl} lines / {nb} B exceeds {PAGE_LINES} / {PAGE_BYTES}")
            m = re.match(r"---\n(.*?)\n---\n", t, re.S)
            src = ""
            if m:
                ms = re.search(r"^source:\s*(\S+)", m.group(1), re.M)
                src = ms.group(1) if ms else ""
            if src.rstrip("/") != r["html_url"].rstrip("/"):
                ng.append(f"NG {rel}: source: {src!r} != {r['html_url']}")
            notes = t.split("\n## Notes", 1)[1].split("\n## ", 1)[0] if "\n## Notes" in t else ""
            srcl = [ln for ln in notes.split("\n") if ln.startswith("- Source:") and r["html_url"] in ln]
            if not srcl:
                ng.append(f"NG {rel}: no `- Source:` line with {r['html_url']}")
            elif not any(r["retrieved"] in ln for ln in srcl):
                ng.append(f"NG {rel}: `- Source:` line lacks the retrieval date {r['retrieved']}")
            if rows_opt and re.search(r"^- Caution:", notes, re.M):
                ng.append(f"NG {rel}: `- Caution:` line in Notes (current rule: no new editor Caution lines; use Corrected / "
                          "Omitted / Source inconsistency / Deprecated)")
            if re.search(r"^- No official example:", notes, re.M):
                ng.append(f"NG {rel}: `- No official example:` is an Azure rule; AWS guide pages borrow a snippet instead")
            # 決定 guides v4: 表の行・CLI の項目で分けた部分（row-split）。Notes の "Part n of m of <URL>"、Related の
            # 他の部分へのリンク、ページの表の行 = 繰り返す見出し行 + 入力の input_range の表の行（verbatim・同じ順）
            fl = (r.get("flags") or "").split()
            if "row-split" in fl:
                pm_ = re.search(r"part=(\d+)/(\d+)", r["flags"])
                k_, m_ = int(pm_.group(1)), int(pm_.group(2))
                if not re.search(rf"^- Part {k_} of {m_} of <?{re.escape(r['html_url'])}>?", notes, re.M):
                    ng.append(f"NG {rel}: Notes has no `- Part {k_} of {m_} of {r['html_url']}` line")
                related = t.split("\n## Related", 1)[1] if "\n## Related" in t else ""
                stem = os.path.basename(r["target_path"]).rsplit("-part-", 1)[0]
                mine = {os.path.basename(x["target_path"]) for x in rows}
                for j in range(1, m_ + 1):
                    if j == k_:
                        continue
                    fj = f"{stem}-part-{j}.md"
                    pj = os.path.join(os.path.dirname(p), fj)
                    # 部分は複数の unit に分かれうる。リンク切れを出さないため、存在する部分（この unit と先の unit）だけに
                    # リンクし、先の unit の部分にはこの unit の部分へのリンクを足す（後の unit が先の部分の Related を直す）
                    if os.path.exists(pj) and f"](./{fj})" not in related:
                        ng.append(f"NG {rel}: ## Related has no link to ./{fj}")
                    if os.path.exists(pj) and fj not in mine:
                        tj = open(pj, encoding="utf-8").read()
                        rj = tj.split("\n## Related", 1)[1] if "\n## Related" in tj else ""
                        if f"](./{os.path.basename(p)})" not in rj:
                            ng.append(f"NG {os.path.relpath(pj, root)}: ## Related has no link to ./{os.path.basename(p)} "
                                      "(add it in this unit)")
                srcl_ = open(r["input_path"], encoding="utf-8").read().split("\n")
                a_, b_ = (int(v) for v in r["input_range"].split("-"))
                want = []
                hm_ = re.search(r"repeat-header=(\d+)-(\d+)", r["flags"])
                if hm_:
                    want += srcl_[int(hm_.group(1)) - 1:int(hm_.group(2))]
                want += [ln for ln in srcl_[a_ - 1:b_] if ln.lstrip().startswith("|")]
                want = [ln for ln in want if ln.lstrip().startswith("|")]
                got = [ln for ln in t.split("\n") if ln.lstrip().startswith("|")]
                if [ln.rstrip() for ln in got] != [ln.rstrip() for ln in want]:
                    ng.append(f"NG {rel}: table rows differ from the input rows {r['input_range']} "
                              f"(+ repeated header) ({len(got)} vs {len(want)} lines)")
            pool_txt = [texts.get(r["url"], "")]
            # 決定 guides 4（2026-12-02）: 残す言語は JavaScript / TypeScript、Python、Rust、AWS CLI / シェルだけ
            for lang, body, prev, ln in fences(t):
                if lang in DROP_FENCE:
                    ng.append(f"NG {rel}:{ln}: {lang} code block (only JavaScript / TypeScript, Python, Rust and AWS CLI / shell are kept)")
            for hm in re.finditer(r"^#{2,6} (.+)$", t, re.M):
                # 2026-12-11: `Use Login with Amazon: Android` のように ": <言語>" で終わる見出しも言語の節
                hh = hm.group(1).strip().strip("*")
                if DROP_TAB.match(hh) or DROP_TAB.match(hh.rsplit(": ", 1)[-1]):
                    ng.append(f"NG {rel}: section {hm.group(1)!r} is a dropped language tab")
            dl = [f for f in (r.get("flags") or "").split() if f.startswith("dropped-lang=")]
            has_dl = bool(re.search(r"^- Dropped languages: \S", notes, re.M))
            if dl and not has_dl:
                ng.append(f"NG {rel}: the input has {dl[0]} but Notes has no `- Dropped languages: ...` line")
            if has_dl and not dl:
                ng.append(f"NG {rel}: Notes has `- Dropped languages:` but the unit row has no dropped-lang flag")
            for lang, body, prev, ln in fences(t):
                b = norm(body)
                if not b:
                    continue
                if any(b == x or b in x for x in own):
                    continue
                mm = re.match(r"^Snippet taken from <?(https://docs\.aws\.amazon\.com/\S+?|https://raw\.githubusercontent\.com/\S+?)>?\.?$", prev)
                if mm:
                    du = mm.group(1)
                    mp = MANAGED_POLICY_REF.match(du)
                    mc = CLI_CODE_EXAMPLES.match(du)
                    mr = REDSHIFT_DG.match(du)
                    if mp or mc or mr:
                        cp = (os.path.join(MANAGED_POLICY_DIR, mp.group(1) + ".md") if mp
                              else os.path.join(CLI_CODE_EXAMPLES_DIR, mc.group(1) + ".md") if mc
                              else os.path.join(REDSHIFT_DG_DIR, mr.group(1) + ".md"))
                        if not os.path.exists(cp):
                            kind = 'managed policy' if mp else 'AWS CLI code examples' if mc else 'Amazon Redshift Database Developer Guide'
                            ng.append(f"NG {rel}:{ln}: no local copy {cp} of the {kind} page {du}")
                        elif not any(b == x for x in input_fences(cp)):
                            ng.append(f"NG {rel}:{ln}: borrowed fence does not equal any fence in {cp}")
                        else:
                            borrowed += 1
                            donors_used[rel] = du
                            if not re.search(r"Snippet taken from", notes):
                                ng.append(f"NG {rel}: borrowed fence but Notes does not say so (add `- Snippet taken from <URL> ...` to Notes)")
                        continue
                    d = idx.get(du) or idx_url.get(du)
                    if not d:
                        ng.append(f"NG {rel}:{ln}: `Snippet taken from {du}` is not a fetched page of {sk} (data/guides/pages/_index.tsv)")
                        continue
                    if not any(b == x or b in x for x in input_fences(d["input_path"])):
                        ng.append(f"NG {rel}:{ln}: borrowed fence not found verbatim in the donor input {d['input_path']}")
                        continue
                    borrowed += 1
                    donors_used[rel] = du
                    pool_txt.append(open(d["input_path"], encoding="utf-8").read())
                    if d["category"] != r["category"]:
                        warn.append(f"WARN {rel}:{ln}: donor {du} is in category {d['category']!r}, not {r['category']!r}; "
                                    "confirm it is related (unrelated borrowing is not allowed: merge the page instead)")
                    if not re.search(r"Snippet taken from|borrowed", notes):
                        ng.append(f"NG {rel}: borrowed fence but Notes does not say so (add `- Snippet taken from <URL> ...` to Notes)")
                    continue
                if prev.startswith("Adapted (not in the official docs):"):
                    adapted += 1
                    if not re.search(r"^- Adapted \(not in the official docs\):|Adapted from the official docs|Corrected from the official docs", notes, re.M):
                        ng.append(f"NG {rel}:{ln}: Adapted fence but no matching Adapted line in ## Notes")
                    continue
                ng.append(f"NG {rel}:{ln}: fence not found verbatim in the input, no `Snippet taken from <URL>` and no "
                          f"`Adapted (not in the official docs): ...` line before it ({lang or 'no-lang'}, first line: "
                          f"{b.splitlines()[0][:80]!r})")
            nt, nm = named_guide_twins(notes, r["html_url"], idx, cache)
            for u, path in nt:
                pool_txt.append(open(path, encoding="utf-8").read())
                named_used += 1
                print(f"INFO {rel}: also matched against the twin of {u} named in Notes ({path})")
            for u in nm:
                warn.append(f"WARN {rel}: {u} is named in Notes but no twin was found (--twin-cache / input_path)")
            pool = "\n".join(_norm(x) for tx in pool_txt + list(texts.values()) for x in tx.split("\n"))
            pm = prose_misses(t, pool)
            prose_total += len(pm)
            for x in pm[:3]:
                print(f"{'NG' if strict else 'WARN'} {rel}: prose line not found in the inputs: {x!r}")
            if strict and pm:
                ng.append(f"NG {rel}: {len(pm)} prose line(s) not found verbatim in the inputs")
        readme = os.path.join(root, r["readme_path"])
        if not os.path.exists(readme):
            ng.append(f"NG missing README {r['readme_path']}")
        else:
            rt = open(readme, encoding="utf-8").read()
            for p in cands:
                if f"](./{os.path.basename(p)})" not in rt:
                    ng.append(f"NG {r['readme_path']}: no row for ./{os.path.basename(p)}")
    if "--check-skills" in sys.argv:
        # スキル別の草案（aws-sdk-python / aws-cdk は Apache-2.0 の 6 章付き）があればそれと照合する
        dr = os.path.join(A, f"LICENSE.draft.{sk}.md")
        dr = dr if os.path.exists(dr) else os.path.join(A, "LICENSE.draft.md")
        cmd = [sys.executable, "-I", os.path.join(A, "tools", "check_skills.py"), os.path.join(root, "skills"), sk,
               "--expect-prefix", "AWS (Amazon Web Services) の", "--license-draft", dr]
        cp = subprocess.run(cmd, capture_output=True, text=True)
        kept = 0
        for ln in cp.stdout.splitlines():
            if ln.startswith("NG "):
                ng.append(ln)
                kept += 1
        if cp.returncode != 0 and kept == 0:
            ng.append(f"NG check_skills.py rc={cp.returncode} without NG lines: {(cp.stdout + cp.stderr).strip()[-300:]!r}")
        print(f"check_skills: rc={cp.returncode} findings={kept}")
    for x in warn:
        print(x)
    for x in ng:
        print(x)
    print(f"unit={os.path.basename(unit)} rows={len(rows)} pages_checked={pages_checked} borrowed_fences={borrowed} "
          f"adapted_fences={adapted} findings={len(ng)} warnings={len(warn)} prose_lines_not_found={prose_total}")
    return 1 if ng else 0


if __name__ == "__main__":
    sys.exit(main())
