"""azure-* スキルの構造検査（Azure Phase 0-12。AWS の _/tools/aws/tools/check_skills.py と GCP の check_gcp_skills.py を
計画 azure-skills.md「仕様」に合わせた版）。公開前の PR ごとに走らせ、指摘 0・終了コード 0 を完了条件にする。

Usage:
  python3 -I check_skills.py SKILLS_ROOT GLOB [--old-names TSV [--services-assign TSV]] [--require-license] [--doc-tiers TSV]

検査:
- SKILL.md の frontmatter が name / description / user-invocable の 3 キーのみ、name が ^[a-z0-9]+(-[a-z0-9]+)*$ でディレクトリ名と一致
- description: 空でない / 400 字以内（改行・連続空白を 1 空白に畳む）/ 先頭が PREFIXES のどれか / prefix 直後（と先頭）の語が
  禁止 lead word でない / --old-names（列: skill, old_name）にそのスキルの旧名があれば先頭 160 字に含む
- references / samples / scripts の個別ページ（README.md 以外）: frontmatter の `source: https://` / fenced code ≥ 1 /
  H2 が Signature / Usage → Options / Props → Notes → Related の部分列 / references は ## Notes に `- Source: https://` 行があり、
  そのどれかが取得日（YYYY-MM-DD）と識別子（git_commit_id / SHA / タグ / api-version）を含む（計画 0-12）
- Learn の混入物の残存: `::: moniker` `::: zone` `:::image` `[!INCLUDE` `[!div` `(#tab/` `#tab/` `[!VIDEO` と clean_page.py の目印
  `<!-- tabs-end -->` `<!-- pivot:` `<!-- moniker:` `<!-- end -->`、H1 末尾の ` | Microsoft Learn`、`accept=text/markdown`（fence 内も含む）
- ja-jp を含む en-us 以外の locale の learn.microsoft.com / docs.microsoft.com URL
- スキルルートの外へ出る相対リンク・リンク切れ（fence とインラインコードの中は除く）
- 参照本文の日本語: SKILL.md 以外の公開ファイルに仮名・漢字があれば NG（参照本文は en-us の原文言語）。スキル直下の補助ファイル
  （coverage.md・layout.md・task-map.md・freshness.md）は対象外
- --require-license: LICENSE.md があり、CC BY 4.0 と MIT の節を含み、SKILL.md に LICENSE.md へのリンクがある（phase0-B.md 1.4 の提案）
- --doc-tiers（doc_sources.tsv か part A の services.tsv）: decisions.md のライセンス決定を検査する（tier_problems()）。
  tier 2 / 不明の URL を source にするページは `- Not transcribed:` 行と長い段落なしが条件、tier 3 は CC BY 4.0 と MIT の表示、
  Terraform azurerm provider の docs は MPL-2.0 の表示
先頭 160 字の主用途は機械判定できないため、description-optimizer の出力を人が確認する。
"""
import collections
import csv
import glob
import json
import os
import re
import sys

PREFIXES = ["Microsoft Azure (learn.microsoft.com/azure) の", "Microsoft Foundry (Azure, 旧 Azure AI Foundry / Azure OpenAI) の"]
BANNED_LEAD = ["Static Web Apps", "Functions", "Storage", "Queue", "Table", "Blob", "Container", "Kubernetes", "Redis",
               "SQL", "Pipelines", "Actions", "Agent", "Models", "MCP", "Tools", "Skills", "Identity", "Auth", "Monitor",
               "Logs"]
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
H2_ORDER = ["Signature / Usage", "Options / Props", "Notes", "Related"]
# `> [!NOTE]` 等の alert は GitHub がそのまま描画し、既存スキル（docker 等）でも使っているため混入物に数えない
# clean_page.py（part A）が残す目印（`<!-- tabs-end -->` / `<!-- pivot: x -->` / `<!-- moniker: x -->` / `<!-- end -->`）、
# H1 末尾の " | Microsoft Learn"、リンクの `accept=text/markdown` も、公開ページに残っていれば除去漏れ（part A 2 章の申し送り）
LEFTOVER = re.compile(r"(::: ?moniker|::: ?zone|:::image|:::code|\[!INCLUDE|\[!div|\]\(#tab/|#tab/|\[!VIDEO|"
                      r"<!--\s*tabs-end\s*-->|<!--\s*pivot:|<!--\s*moniker:|<!--\s*end\s*-->|^#\s.*\|\s*Microsoft Learn\s*$|"
                      r"accept=text/markdown)", re.M | re.I)
LOCALE = re.compile(r"https?://(?:learn|docs)\.microsoft\.com/(?!en-us/)([a-z]{2}-[a-z]{2,4})/", re.I)
DATE = re.compile(r"\b20\d{2}-\d{2}-\d{2}\b")
# 識別子: Learn の git_commit_id・原本リポジトリの SHA（7〜40 桁の 16 進）・タグ（azure-cli-2.94.0 / v0.49.2 等）・api-version
IDENT = re.compile(r"(\b[0-9a-f]{7,40}\b|git_commit_id|api-version|\bazure-cli-\d|\bv\d+\.\d+|@\d+\.\d+|_\d+\.\d+)")
JA = re.compile(r"[぀-ヿ㐀-鿿！-｠]")
# SKILL.md が 30KB を超えるとき探索ガイドの節を移すスキル直下の補助ファイル（skill-anatomy.md「補助ファイル」）。日本語の検査から外す。references/ 配下の同名ファイルは外さない
COMPANION_MD = ("coverage.md", "layout.md", "task-map.md", "freshness.md")


def fm(t):
    if not t.startswith("---\n"):
        return None, t
    e = t.find("\n---\n", 4)
    return (t[4:e], t[e + 5:]) if e > 0 else (None, t)


def tier_problems(src, body, tiers):
    """decisions.md（2026-12-02）のライセンス決定に照らした問題の一覧。
    tier 2 / 不明: ガイド本文は転記しない。`## Notes` に `- Not transcribed:` 行があり、フェンス・表・見出し・リスト以外に
    200 字を超える段落が無いこと（URL と見出しだけの索引ページ）。tier 3（entra-docs）: CC BY 4.0 と MIT の両方を表示。
    Terraform azurerm provider の docs: MPL-2.0 を表示。tier 1: 追加の条件なし。"""
    out = []
    u = src.split("?")[0].split("#")[0].rstrip("/")
    if "terraform-provider-azurerm" in u or "registry.terraform.io/providers/hashicorp/azurerm" in u:
        if "MPL-2.0" not in body:
            out.append("source が Terraform azurerm provider の docs だが MPL-2.0 の表示なし")
        return out
    tier = next((t for pfx, t in tiers if u == pfx or u.startswith(pfx + "/")), None)
    if tier in ("2", "?"):
        nb = re.sub(r"(```|~~~).*?\1", "", body, flags=re.S)
        notes = re.search(r"^## Notes\n(.*?)(?=^## |\Z)", nb, re.S | re.M)
        if not notes or not re.search(r"^- Not transcribed: \S", notes.group(1), re.M):
            out.append(f"source が tier {tier}（明示ライセンスなし）の URL で、## Notes に `- Not transcribed:` 行なし")
        long_ = [l for l in nb.splitlines() if len(l) > 200 and not re.match(r"^\s*([#|>]|[-*] |\d+\. )", l)]
        if long_:
            out.append(f"source が tier {tier} の URL なのに 200 字を超える段落 {len(long_)} 件（ガイド本文の転記の疑い）")
    elif tier == "3":
        for w in ("CC BY 4.0", "MIT"):
            if w not in body:
                out.append(f"source が tier 3（entra-docs）の URL だが {w} の表示なし")
    return out


# ---- fence の規則（decisions.md 2026-12-02: 機械生成ページは AWS と同じ例外、コード例の無いガイドは gcp-architecture と同じ例外）----
# - references/rest/ のページ: fence 必須。operations は要求行の例外（下の RL_PRE の行 + ```http に 1 行）、types は spec ファイルの
#   行番号付きの verbatim 抜粋（"Snippet taken from <blob>#La-Lb"）。--specs SPEC_ROOT --rest-ops TSV を渡すと、要求行を spec から
#   作り直し（生成器を import しない）、抜粋は pin した spec の該当行と 1 バイト単位で照合する
# - references/cli/ のページ: fence 必須（syntax）。--az-commands TSV を渡すと、例を持つコマンド（az_commands.tsv の n_examples > 0）の
#   節に ```azurecli が 1 つ以上あること
# - それ以外: 公式の例があれば載せる。fence を省けるのは AGENTS.md の範囲（references/rbac/・azure-services-index（docs 索引を含む）・
#   Learn から転記するガイド）だけで、そのとき ## Notes に "- No official example: <理由>" の行を置く（fence も理由の行も無ければ NG、
#   範囲外で fence が無ければ NG。azurerm 等の範囲外のページは関連ページから `Snippet taken from` で借りる）
RL_PRE = re.compile(r"^Generated example \(not in the official docs\): the request line of `([^`]+)`, built from the OpenAPI path, "
                    r"method and `api-version` of the spec; no values or body\.$")
SPECS = sys.argv[sys.argv.index("--specs") + 1] if "--specs" in sys.argv else None
REST_OPS = sys.argv[sys.argv.index("--rest-ops") + 1] if "--rest-ops" in sys.argv else None
AZC = sys.argv[sys.argv.index("--az-commands") + 1] if "--az-commands" in sys.argv else None
_OPS, _AZX, _JS, _LINES = None, None, {}, {}


def _ops():
    global _OPS
    if _OPS is None:
        _OPS = {}
        if REST_OPS:
            for r in csv.DictReader(open(REST_OPS, encoding="utf-8"), delimiter="\t"):
                _OPS[(r["spec_path"], r["operationId"])] = r
    return _OPS


def _load(path):
    if path not in _JS:
        try:
            _JS[path] = json.load(open(path, encoding="utf-8-sig"))
        except Exception:
            _JS[path] = None
    return _JS[path]


def _deref(obj, base):
    """$ref を 1 段ずつ辿る（このファイル独自の実装。gen_rest.py を使わない）。"""
    seen = 0
    while isinstance(obj, dict) and "$ref" in obj and seen < 10:
        f, _, ptr = obj["$ref"].partition("#")
        base = os.path.normpath(os.path.join(os.path.dirname(base), f)) if f else base
        obj = _load(base)
        for part in [x for x in ptr.split("/") if x]:
            obj = obj.get(part.replace("~1", "/").replace("~0", "~")) if isinstance(obj, dict) else None
        seen += 1
    return obj, base


def expected_request_line(spec_path, oid):
    r = _ops().get((spec_path, oid))
    if not r or not SPECS:
        return None
    f = os.path.join(SPECS, r["file"])
    doc = _load(f) or {}
    paths = dict(doc.get("paths") or {})
    paths.update(doc.get("x-ms-paths") or {})
    item = paths.get(r["path"]) or {}
    op = item.get(r["method"].lower()) or {}
    has_v = False
    for p in list(item.get("parameters") or []) + list(op.get("parameters") or []):
        q, _ = _deref(p, f)
        if isinstance(q, dict) and q.get("name") == "api-version" and q.get("in") == "query":
            has_v = True
    v = (doc.get("info") or {}).get("version")
    return f"{r['method']} {r['path']}" + ((("&" if "?" in r["path"] else "?") + f"api-version={v}") if has_v else "") + " HTTP/1.1"


def _azx():
    global _AZX
    if _AZX is None:
        _AZX = collections.Counter()
        if AZC:
            for r in csv.DictReader(open(AZC, encoding="utf-8"), delimiter="\t"):
                _AZX[r["command"]] += int(r["n_examples"])
    return _AZX


# ---- REST の型の参照（2026-12-02 の監査。AWS の生成器で Codex が指摘した型: 定義の無い型名・定義へリンクしない型名）----
# references/rest/ のページで、(1) 型へのリンク [`X`](types-N.md#a) / [`X`](#a) は、同じ unit のそのページに見出しのアンカー a があり、
# 見出しの型名が X であること。(2) 後ろのページの型の文字の指し先 `X` (types-N.md#a) も同じ条件（ページ名だけ・アンカーの無い形は NG:
# 同じページに同名の型が複数あると定義を特定できない）。(3) 表の Type 列に、リンクでも指し先でもない型名（backtick の名前）が無いこと
_TR_HEADS = {}
_TR_WORDS = re.compile(r"\b(?:array|map|of|oneOf|anyOf|string|integer|number|boolean|object|any|file)\b|\([\w.-]+\)|[—,:\s]")


def _tr_heads(path):
    if path not in _TR_HEADS:
        out = None
        if os.path.exists(path):
            out, seen = {}, {}
            t = re.sub(r"(```|~~~).*?\1", "", open(path, encoding="utf-8").read(), flags=re.S)
            for l in t.split("\n"):
                m = re.match(r"^#{1,6} (.*)$", l)
                if not m:
                    continue
                a = re.sub(r"[^\w\- ]", "", m.group(1).replace("`", "").strip().lower()).replace(" ", "-")
                n = seen.get(a, 0)
                seen[a] = n + 1
                nm = re.match(r"^`([^`]+)`", m.group(1))
                out[a if not n else f"{a}-{n}"] = nm.group(1) if nm else None
        _TR_HEADS[path] = out
    return _TR_HEADS[path]


def type_ref_problems(path, body):
    out = []
    d = os.path.dirname(path)
    t = re.sub(r"(```|~~~).*?\1", "", body, flags=re.S)
    for m in re.finditer(r"\[`([^`]+)`\]\((types-\d+\.md)?#([^)\s]+)\)", t):
        nm, f, a = m.groups()
        h = _tr_heads(os.path.join(d, f) if f else path)
        if h is None:
            out.append(f"型 `{nm}` のリンク先 {f} が無い")
        elif a not in h:
            out.append(f"型 `{nm}` のリンク先 {f or ''}#{a} に見出しが無い")
        elif h[a] != nm:
            out.append(f"型 `{nm}` のリンク先 {f or ''}#{a} の見出しの型名が違う（{h[a]}）")
    for m in re.finditer(r"`([^`]+)` \((types-\d+\.md)(?:#([^)\s]+))?\)", t):
        nm, f, a = m.groups()
        h = _tr_heads(os.path.join(d, f))
        if not a:
            out.append(f"型 `{nm}` の指し先 {f} にアンカーが無い（同名の型が複数あると定義を特定できない）")
        elif h is None or a not in h or h[a] != nm:
            out.append(f"型 `{nm}` の指し先 {f}#{a} に同じ名前の定義が無い")
    hdr = None
    for l in t.split("\n"):
        if not l.startswith("|"):
            hdr = None
            continue
        cells = [x.strip() for x in re.split(r"(?<!\\)\|", l)[1:-1]]
        if hdr is None:
            hdr = cells
            continue
        if set(l) <= set("|-: ") or "Type" not in hdr or len(cells) != len(hdr):
            continue
        v = cells[hdr.index("Type")]
        rest = re.sub(r"\[`[^`]+`\]\([^)]+\)|`[^`]+` \(types-\d+\.md(?:#[^)\s]+)?\)", "", v)
        if _TR_WORDS.sub("", rest):
            out.append(f"Type 列に定義へ辿れない型名（{v[:60]}）")
    return out


def fence_problems(name, rel, body, src, allow=None):
    out = []
    has = "```" in body or "~~~" in body
    notes = re.search(r"^## Notes\n(.*?)(?=^## |\Z)", re.sub(r"(```|~~~).*?\1", "", body, flags=re.S), re.S | re.M)
    why = bool(notes and re.search(r"^- No official example: \S", notes.group(1), re.M))
    L = body.split("\n")
    if rel.startswith("references/rest/"):
        if not has:
            return ["fenced code block なし（REST のページは要求行か spec の抜粋が必須）"]
        sp = re.search(r"/specification/(.+?)(?:/readme\.md)?$", src)
        for i, l in enumerate(L):
            if l.startswith("```http") and not (i >= 2 and RL_PRE.match(L[i - 2]) and L[i - 1] == ""):
                out.append("```http の fence の前に要求行の例外の行が無い")
            m = RL_PRE.match(l)
            if m:
                if not (i + 4 < len(L) and L[i + 1] == "" and L[i + 2] == "```http" and L[i + 4] == "```"):
                    out.append(f"要求行の fence の形が違う（{m.group(1)}）")
                elif SPECS and REST_OPS and sp:
                    exp = expected_request_line(sp.group(1), m.group(1))
                    if exp is None:
                        out.append(f"要求行の operation が rest_ops.tsv に無い（{m.group(1)}）")
                    elif L[i + 3] != exp:
                        out.append(f"要求行が spec と一致しない（{m.group(1)}）")
            ms = re.match(r"^Snippet taken from https://github\.com/Azure/azure-rest-api-specs/blob/[0-9a-f]{40}/specification/(\S+?)#L(\d+)-L(\d+) ", l)
            if ms and SPECS:
                fp = os.path.join(SPECS, ms.group(1))
                if fp not in _LINES:
                    _LINES[fp] = open(fp, encoding="utf-8-sig").read().split("\n") if os.path.exists(fp) else None
                a_, b_ = int(ms.group(2)), int(ms.group(3))
                j = i + 2
                ok = _LINES[fp] is not None and L[j].startswith("```") and L[j + 1:j + 1 + (b_ - a_ + 1)] == _LINES[fp][a_ - 1:b_] \
                    and L[j + 1 + (b_ - a_ + 1)] == "```"
                if not ok:
                    out.append(f"spec の抜粋が原本の行と一致しない（{ms.group(1)}#L{a_}-L{b_}）")
        return out
    if rel.startswith("references/cli/"):
        if not has:
            return ["fenced code block なし（az のページは構文の fence が必須）"]
        if AZC:
            for sec in re.split(r"^### ", body, flags=re.M)[1:]:
                cmd = sec.split("\n", 1)[0].strip()
                if _azx().get(cmd, 0) > 0 and "```azurecli" not in sec:
                    out.append(f"例を持つコマンドの節に ```azurecli が無い（{cmd}）")
        return out
    if not has and not why:
        return ["fenced code block なし（公式の例が無いなら ## Notes に `- No official example:` 行が要る）"]
    if not has:
        # AGENTS.md の azure-* の例外で fence を省けるのは references/rbac/・azure-services-index・Microsoft Learn から転記する
        # ガイドページだけ（decisions.md 2026-12-02: 範囲外の個別許可は設けない。--allow では外せない）。範囲外でコードの無いページは
        # 担当範囲内の関連ページから `Snippet taken from` で借りるか、関連ページに統合する
        learn_guide = src.startswith("https://learn.microsoft.com/") and not rel.startswith("references/docs-index/")
        if not (rel.startswith("references/rbac/") or name == "azure-services-index" or learn_guide):
            out.append("fence が無い（AGENTS.md の例外で fence を省ける範囲の外。--allow でも外せない）")
    return out


def strip_code(t):
    return re.sub(r"`[^`\n]*`", "", re.sub(r"(```|~~~).*?\1", "", t, flags=re.S))


def main():
    root, pat = sys.argv[1], sys.argv[2]
    old = {}
    if "--old-names" in sys.argv:
        # 2 形式を受ける: (1) 列 skill, old_name（ヘッダー付き）、(2) part A の old_names.tsv（old_name, current_name, ...）+
        # --services-assign <part A の assign.tsv（service, skill）>。(2) は current_name とサービス名の一致で担当スキルを引く
        rd = list(csv.DictReader(open(sys.argv[sys.argv.index("--old-names") + 1], encoding="utf-8"), delimiter="\t"))
        svc = {}
        if "--services-assign" in sys.argv:
            for r in csv.DictReader(open(sys.argv[sys.argv.index("--services-assign") + 1], encoding="utf-8"), delimiter="\t"):
                svc[r["service"].lower()] = r["skill"]
        unmatched = []
        for r in rd:
            sk_ = r.get("skill") or svc.get((r.get("current_name") or "").lower())
            if sk_ and r.get("old_name"):
                old.setdefault(sk_, []).append(r["old_name"])
            elif r.get("old_name"):
                unmatched.append(r["old_name"])
        print(f"old names loaded: {sum(len(v) for v in old.values())} for {len(old)} skills; unmatched {len(unmatched)} {unmatched[:5]}")
    # tier の表: doc_sources.tsv（effective_url, tier）か part A の services.tsv（docs_path, license_tier）。どちらも
    # URL 接頭辞 → tier にし、最長一致で引く。services.tsv の空欄は "?"（tier 不明。tier 2 と同じく転記しない扱い）
    tiers = []
    if "--doc-tiers" in sys.argv:
        for r in csv.DictReader(open(sys.argv[sys.argv.index("--doc-tiers") + 1], encoding="utf-8"), delimiter="\t"):
            if r.get("effective_url") and r.get("tier") in ("1", "2", "3"):
                tiers.append((r["effective_url"].split("?")[0].rstrip("/"), r["tier"]))
            elif r.get("docs_path"):
                t = (r.get("license_tier") or "?")[:1]
                dp = r["docs_path"].strip().rstrip("/")
                # docs_path が空や "/" だけの行（Learn のルートへ転送されたサービス等）は全 URL の接頭辞になり、
                # tier の無いすべてのページを "?" にしてしまう（/kusto の 1,106 ページが落ちた）。サービスの接頭辞として使わない
                if not dp.startswith("/"):
                    continue
                tiers.append(("https://learn.microsoft.com/en-us" + dp, t))
        tiers.sort(key=lambda x: -len(x[0]))
    need_lic = "--require-license" in sys.argv
    # --allow TSV（列: path, kind, reason）: 原典の文をそのまま写した結果として出る日本語（kind=ja）・en-us 以外の locale の URL（kind=locale）・
    # 識別子を持たない出典（kind=ident: 現行の Learn ページが無い退役・リンク切れのサービスの索引ページ）を
    # ページ単位で許す（機械生成ページの verbatim 転記用。理由を必ず書く）
    allow = set()
    if "--allow" in sys.argv:
        for r in csv.DictReader(open(sys.argv[sys.argv.index("--allow") + 1], encoding="utf-8"), delimiter="\t"):
            if r.get("reason"):
                allow.add((r["path"], r["kind"]))
    err = 0
    pages = 0

    def bad(m):
        nonlocal err
        err += 1
        print("NG", m)

    dirs = sorted(d for d in glob.glob(os.path.join(root, pat)) if os.path.isdir(d))
    for d in dirs:
        d = os.path.abspath(d)
        name = os.path.basename(d)
        sk = os.path.join(d, "SKILL.md")
        if not os.path.exists(sk):
            bad(f"{name}: SKILL.md なし")
            continue
        st = open(sk, encoding="utf-8").read()
        f, _ = fm(st)
        if f is None:
            bad(f"{name}: frontmatter なし")
            continue
        keys = re.findall(r"^([A-Za-z-]+):", f, re.M)
        if sorted(keys) != ["description", "name", "user-invocable"]:
            bad(f"{name}: frontmatter キー {keys}")
        nm = re.search(r"^name:\s*(\S+)", f, re.M)
        if not nm or not NAME.match(nm.group(1)) or nm.group(1) != name:
            bad(f"{name}: name が規則違反かディレクトリ名と不一致 ({nm.group(1) if nm else None})")
        m = re.search(r"^description:\s*[>|]?-?\s*\n?(.*?)(?=^\S|\Z)", f, re.S | re.M)
        desc = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
        if not desc:
            bad(f"{name}: description 空")
        if len(desc) > 400:
            bad(f"{name}: description {len(desc)} 字 > 400")
        pre = next((p for p in PREFIXES if desc.startswith(p)), None)
        if desc and not pre:
            bad(f"{name}: description の先頭が規定の prefix でない: {desc[:40]!r}")
        rest = desc[len(pre):] if pre else desc
        for w in BANNED_LEAD:
            if re.match(r"\s*" + re.escape(w) + r"\b", desc) or re.match(r"\s*" + re.escape(w) + r"\b", rest):
                bad(f"{name}: 禁止 lead word {w}")
        for o in old.get(name, []):
            if o not in desc[:160]:
                bad(f"{name}: 旧名 {o!r} が description の先頭 160 字にない")
        if need_lic:
            lp = os.path.join(d, "LICENSE.md")
            if not os.path.exists(lp):
                bad(f"{name}: LICENSE.md なし")
            else:
                lt = open(lp, encoding="utf-8").read()
                for w in ("CC BY 4.0", "MIT License", "Microsoft Corporation"):
                    if w not in lt:
                        bad(f"{name}: LICENSE.md に {w!r} なし")
            if "[LICENSE.md](LICENSE.md)" not in st:
                bad(f"{name}: SKILL.md に LICENSE.md へのリンクなし")
        for p in sorted(glob.glob(os.path.join(d, "**", "*.md"), recursive=True)):
            rel = os.path.relpath(p, d)
            top = rel.split(os.sep)[0]
            t = open(p, encoding="utf-8").read()
            for mm in LEFTOVER.finditer(t):
                bad(f"{name}/{rel}: Learn の混入物 {mm.group(0)!r} (line {t[:mm.start()].count(chr(10)) + 1})")
            for mm in LOCALE.finditer(t):
                if (f"{name}/{rel}", "locale") not in allow:
                    bad(f"{name}/{rel}: en-us 以外の locale の URL ({mm.group(1)})")
            if rel != "SKILL.md" and rel not in COMPANION_MD and JA.search(t) and (f"{name}/{rel}", "ja") not in allow:
                ln = t[:JA.search(t).start()].count("\n") + 1
                bad(f"{name}/{rel}: 参照本文に日本語 (line {ln})")
            if os.path.basename(p) not in ("README.md", "SKILL.md", "LICENSE.md") and top in ("references", "samples", "scripts"):
                pages += 1
                ff, body = fm(t)
                src = re.search(r"^source:\s*(https://\S+)", ff or "", re.M)
                if not src:
                    bad(f"{name}/{rel}: source: なし")
                elif tiers or "terraform-provider-azurerm" in src.group(1) or "registry.terraform.io/providers/hashicorp/azurerm" in src.group(1):
                    for pr in tier_problems(src.group(1), body, tiers):
                        bad(f"{name}/{rel}: {pr}")
                for pr in fence_problems(name, rel.replace(os.sep, "/"), body, src.group(1) if src else "", allow):
                    bad(f"{name}/{rel}: {pr}")
                if rel.replace(os.sep, "/").startswith("references/rest/"):
                    for pr in type_ref_problems(p, body):
                        bad(f"{name}/{rel}: {pr}")
                nb = re.sub(r"(```|~~~).*?\1", "", body, flags=re.S)
                if top == "references":
                    notes = re.search(r"^## Notes\n(.*?)(?=^## |\Z)", nb, re.S | re.M)
                    if not notes or not re.search(r"^- Source: https://", notes.group(1), re.M):
                        bad(f"{name}/{rel}: ## Notes に `- Source: https://` 行なし")
                    elif not any(DATE.search(l) and IDENT.search(l)
                                 for l in re.findall(r"^- Source: https://.*$", notes.group(1), re.M)) \
                            and (f"{name}/{rel}", "ident") not in allow:
                        bad(f"{name}/{rel}: `- Source:` 行に取得日（YYYY-MM-DD）と識別子（git_commit_id / SHA / タグ / api-version）がない")
                h2 = [h.strip() for h in re.findall(r"^## (.+)$", nb, re.M)]
                it = iter(H2_ORDER)
                if any(h not in H2_ORDER for h in h2) or not all(h in it for h in h2):
                    bad(f"{name}/{rel}: H2 がテンプレート外か順序違い {h2}")
            for link in re.findall(r"\]\(([^)#\s]+)", strip_code(t)):
                if re.match(r"^[a-z][a-z0-9+.-]*:", link, re.I):
                    continue
                tgt = os.path.normpath(os.path.join(os.path.dirname(p), link))
                if not tgt.startswith(d + os.sep):
                    bad(f"{name}/{rel}: ルート外リンク {link}")
                elif not os.path.exists(tgt):
                    bad(f"{name}/{rel}: リンク切れ {link}")
        # LICENSE.md の条件付きの節（make_license.py）: azurerm docs を出典にするページがあれば MPL-2.0 の全文、
        # tier 3（entra-docs）を出典にするページがあれば Entra の節
        if need_lic and os.path.exists(os.path.join(d, "LICENSE.md")):
            lt = open(os.path.join(d, "LICENSE.md"), encoding="utf-8").read()
            srcs = [re.search(r"^source:\s*(\S+)", open(q, encoding="utf-8").read(2000), re.M) for q in
                    glob.glob(os.path.join(d, "**", "*.md"), recursive=True)]
            srcs = [m.group(1) for m in srcs if m]
            if any("terraform-provider-azurerm" in x or "registry.terraform.io/providers/hashicorp/azurerm" in x for x in srcs) \
                    and "Mozilla Public License Version 2.0" not in lt:
                bad(f"{name}: azurerm docs を出典にするページがあるのに LICENSE.md に MPL-2.0 の全文なし")
            if tiers and any(next((t for pfx, t in tiers if x.split("?")[0].rstrip("/") == pfx or x.startswith(pfx + "/")), None) == "3"
                             for x in srcs) and "Microsoft Entra documentation" not in lt:
                bad(f"{name}: tier 3（entra-docs）を出典にするページがあるのに LICENSE.md に Entra の節なし")
    print("skills checked:", len(dirs), "pages:", pages, "findings:", err)
    sys.exit(1 if err or not dirs else 0)


if __name__ == "__main__":
    main()
