#!/usr/bin/env python3 -I
"""手書きガイド 1 unit の出力を、その unit の入力（整形済み Learn ページ）と機械照合する（brief-guides.md task 4）。
check_skills.py（構造・混入物・ライセンス表示）を補うもので、Codex が繰り返し指摘する「公式の例を verbatim に写していない」
「出典の pin が無い」「索引の漏れ」を PR 前に潰すために使う。

Usage: python3 -I guide_check_unit.py <unit.tsv> <worktree_root>
検査（違反は NG 行、終了コード 1）:
  - unit の各 target_path が存在する（分割した場合は <name>-*.md でもよい。統合した場合は unit 内の別ページの Notes の
    `- Source:` にその URL があればよい）
  - frontmatter の `source:` が unit の URL（Learn の en-us）
  - `## Notes` の `- Source:` 行がその URL・git_commit_id・取得日を含む
  - 出力ページの各 fence の中身が、そのページの入力の fence に一字一句含まれる。含まれない fence は、直前の非空行が
    `Adapted (not in the official docs):` で始まること。借用（`Snippet taken from`）は禁止（2026-12-02 決定: コードの無いページは
    gcp-architecture と同じ例外で fence を置かない）
  - C# / Java / Go の fence が無い。入力のこのページの範囲に C# / Java / Go のコード（フェンス・pivot・タブ）があれば、
    `## Notes` に `- Adapted (not in the official docs):` で始まる削除の記録がある（無いのに書いてあるのも NG）
  - --check-skills: check_skills.py（共有）を実行し、「fenced code block なし」の指摘は入力に残すべきコードが無いページに限って外す
  - 1 ページ 1,500 行・100,000 バイト以下（layout.md §8）
  - カテゴリ README に unit の各ページのリンク（`](./<file>.md)`）がある
  - 散文の照合（--strict-prose で NG、既定は WARN の件数のみ）: Signature / Usage と Options / Props の本文の各行（見出し・
    ラベル・アラートの見出し・表の区切り・空行を除き、行頭の空白・`> `・リスト記号と `<br>` を除いて正規化）が、unit の入力の
    どれかに部分文字列として含まれること。言い換え・要約を見つけるための目安（表のセルの並べ替えや改行位置の違いも拾う）
"""
import csv
import glob
import os
import re
import sys

FENCE_OPEN = re.compile(r"^(\s*)(```+|~~~+)\s*([A-Za-z0-9_+.-]*)")
PAGE_LINES, PAGE_BYTES = 1500, 100000
# PR の上限から部分版 SKILL.md の予約を引いた値（layout.md §8）。unit のページ・README・LICENSE の合計に使う
UNIT_LINES, UNIT_BYTES = 4350, 328000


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
            prev = ""
            k = i - 1
            while k >= 0 and not lines[k].strip():
                k -= 1
            if k >= 0:
                prev = lines[k].strip()
            out.append((lang.lower(), "\n".join(x.rstrip() for x in body).strip("\n"), prev, i + 1))
            i = j + 1
            continue
        i += 1
    return out


def norm(s):
    return "\n".join(x.rstrip() for x in s.split("\n")).strip("\n")


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide_scope_lines import OUT_FENCE, OUT_LANG_PIVOT, OUT_TAB, scope_stats  # noqa: E402


def _has_dropped_code(text):
    """入力の範囲に、テンプレートの規則で外す C# / Java / Go のコード（フェンス・pivot・タブ）があるか。"""
    for m in re.finditer(r"^\s*(?:```+|~~~+)\s*([A-Za-z0-9_+#.-]*)", text, re.M):
        if m.group(1).lower() in OUT_FENCE:
            return True
    for m in re.finditer(r"^<!-- pivot: (.*?) -->$", text, re.M):
        names = [x for x in re.split(r"[,|\s]+", m.group(1)) if x]
        if names and all(OUT_LANG_PIVOT.search(x) for x in names):
            return True
    return any(OUT_TAB.match(ln.strip()) for ln in text.split("\n"))


def _norm(s):
    s = s.replace("<br>", "").replace("\\`", "`")
    s = re.sub(r"^\s*(>\s*)*", "", s)
    s = re.sub(r"^([-*+]|\d+\.)\s+", "", s)
    return re.sub(r"\s+", " ", s).strip()


def prose_misses(text, pool):
    body = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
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
        if re.match(r"^\*{1,2}[^*]+\*{1,2}$", s) or s.startswith(("Adapted (not in the official docs):", "Snippet taken from")):
            continue
        n = _norm(ln)
        if len(n) < 8:
            continue
        if n not in pool:
            miss.append(n[:100])
    return miss


def main():
    strict = "--strict-prose" in sys.argv
    unit, root = [x for x in sys.argv[1:] if not x.startswith("--")][:2]
    rows = list(csv.DictReader(open(unit, encoding="utf-8"), delimiter="\t"))
    ng = []
    inputs = {}
    for r in rows:
        if r["input_path"] and os.path.exists(r["input_path"]):
            inputs[r["url"]] = open(r["input_path"], encoding="utf-8").read()
    all_in_fences = {u: [norm(f[1]) for f in fences(t)] for u, t in inputs.items()}
    pool = "\n".join(_norm(x) for t in inputs.values() for x in t.split("\n"))
    prose_total = 0
    pages_checked = 0
    for r in rows:
        tp = os.path.join(root, r["target_path"])
        cands = [tp] if os.path.exists(tp) else sorted(glob.glob(tp[:-3] + "-*.md"))
        if not cands:
            # 統合したページ: unit 内のどこかの Notes に URL があればよい
            hit = False
            for r2 in rows:
                p2 = os.path.join(root, r2["target_path"])
                for f in [p2] + glob.glob(p2[:-3] + "-*.md"):
                    if os.path.exists(f) and r["url"] in open(f, encoding="utf-8").read():
                        hit = True
            if not hit:
                ng.append(f"NG missing page {r['target_path']} (and URL not cited in any page of the unit)")
            continue
        for p in cands:
            pages_checked += 1
            t = open(p, encoding="utf-8").read()
            rel = os.path.relpath(p, root)
            nl, nb = t.count("\n"), len(t.encode("utf-8"))
            if nl > PAGE_LINES or nb > PAGE_BYTES:
                # コーディネーター決定（decisions.md「guides-units-v7 の未決点」）: 1 つのフェンスだけで目安を超える part
                # （oversized-part の行）は、そのフェンスを除いた残りが目安に収まるときだけ許す。unit の合計は下で見る
                big = max(fences(t), key=lambda f: len(f[1].split("\n")), default=None)
                rest_l = nl - (len(big[1].split("\n")) + 2 if big else 0)
                rest_b = nb - (len(big[1].encode("utf-8")) + 10 if big else 0)
                if "oversized-part" in r["flags"] and big and rest_l <= PAGE_LINES and rest_b <= PAGE_BYTES:
                    print(f"INFO {rel}: {nl} lines / {nb} B over the page target, allowed (one code block of "
                          f"{len(big[1].split(chr(10)))} lines; the rest is {rest_l} lines / {rest_b} B)")
                else:
                    ng.append(f"NG {rel}: {nl} lines / {nb} B exceeds {PAGE_LINES} / {PAGE_BYTES}")
            m = re.match(r"---\n(.*?)\n---\n", t, re.S)
            src = re.search(r"^source:\s*(\S+)", m.group(1), re.M).group(1) if m and re.search(r"^source:", m.group(1), re.M) else ""
            if src.split("?")[0].rstrip("/") != r["url"].split("?")[0].rstrip("/"):
                ng.append(f"NG {rel}: source: {src!r} != {r['url']}")
            notes = t.split("\n## Notes", 1)[1].split("\n## ", 1)[0] if "\n## Notes" in t else ""
            srcl = [ln for ln in notes.split("\n") if ln.startswith("- Source:") and r["url"].split("?")[0].rstrip("/") in ln]
            if not srcl:
                ng.append(f"NG {rel}: no `- Source:` line with {r['url']}")
            elif not any(r["git_commit_id"] in ln and re.search(r"20\d\d-\d\d-\d\d", ln) for ln in srcl):
                ng.append(f"NG {rel}: `- Source:` line lacks git_commit_id {r['git_commit_id'][:12]} or a retrieval date")
            pm = prose_misses(t, pool)
            prose_total += len(pm)
            for x in pm[:3]:
                print(f"{'NG' if strict else 'WARN'} {rel}: prose line not found in the inputs: {x!r}")
            if strict and pm:
                ng.append(f"NG {rel}: {len(pm)} prose line(s) not found verbatim in the inputs")
            own = [norm(f[1]) for f in fences(inputs.get(r["url"], ""))]
            for lang, body, prev, ln in fences(t):
                if lang in OUT_FENCE:
                    ng.append(f"NG {rel}:{ln}: {lang} code block (C# / Java / Go code is removed by decision)")
                    continue
                b = norm(body)
                if not b:
                    continue
                ok = any(b == x or b in x for x in own)
                if "Snippet taken from" in prev:
                    ng.append(f"NG {rel}:{ln}: borrowed snippet (`Snippet taken from`) is not allowed for Azure guide pages")
                    continue
                if not ok and prev.startswith("Adapted (not in the official docs):"):
                    ok = True
                    print(f"INFO {rel}:{ln}: Adapted fence (verify the change is listed in ## Notes)")
                if not ok:
                    ng.append(f"NG {rel}:{ln}: fence not found verbatim in the input and no `Adapted (not in the official docs): ...` "
                              f"line before it ({lang or 'no-lang'}, first line: {b.splitlines()[0][:80]!r})")
        rng = r.get("input_range") or ""
        src_txt = inputs.get(r["url"], "")
        if rng and "-" in rng:
            a0, a1 = (int(x) for x in rng.split("-"))
            src_txt = "\n".join(src_txt.split("\n")[a0 - 1:a1])
        dropped = _has_dropped_code(src_txt)
        for p in cands:
            tx = open(p, encoding="utf-8").read()
            notes = tx.split("\n## Notes", 1)[1].split("\n## ", 1)[0] if "\n## Notes" in tx else ""
            has = bool(re.search(r"^- Adapted \(not in the official docs\):.*(C#|\bJava\b|\bGo\b)", notes, re.M))
            rel = os.path.relpath(p, root)
            if dropped and not has:
                ng.append(f"NG {rel}: the input has C# / Java / Go code but Notes has no `- Adapted (not in the official docs): ...` removal line")
            if has and not dropped:
                # 原典のタグが内容と違う（C# なのに `C`、Java なのに `groovy`）フェンスを外した場合は、Adapted 行に
                # "tagged `<tag>`" と書き、範囲内の入力のフェンスが実際に出力から消えていることを条件に許す
                mis = re.search(r"^- Adapted \(not in the official docs\):.*tagged `[^`]+`", notes, re.M)
                outf = [norm(f[1]) for f in fences(tx)]
                gone = [f for f in fences(src_txt) if norm(f[1]) and not any(norm(f[1]) == x or norm(f[1]) in x for x in outf)]
                if not (mis and gone):
                    ng.append(f"NG {rel}: Notes records a C# / Java / Go removal but the input range has none "
                              "(for mis-tagged fences say \"tagged `<tag>`\" and remove them)")
            # layout.md v1.4 §5: コードの無いページは Notes に "- No official example:" の行。fence のあるページには置かない
            why = bool(re.search(r"^- No official example: \S", notes, re.M))
            has_fence = bool(fences(tx))
            if not has_fence and not why:
                ng.append(f"NG {rel}: no fenced code block and no `- No official example: ...` line in Notes (layout.md §5)")
            if has_fence and why:
                ng.append(f"NG {rel}: has a fenced code block but Notes says `- No official example: ...`")
        readme = os.path.join(root, r["readme_path"])
        if not os.path.exists(readme):
            ng.append(f"NG missing README {r['readme_path']}")
        else:
            rt = open(readme, encoding="utf-8").read()
            for p in cands:
                if f"](./{os.path.basename(p)})" not in rt:
                    ng.append(f"NG {r['readme_path']}: no row for ./{os.path.basename(p)}")
    # unit の合計（PR の差分の見積もり）: ページ全体、作った README（append は行だけ）、最初の unit の LICENSE.md
    tl = tb = 0
    seen_p = set()
    for r in rows:
        tp = os.path.join(root, r["target_path"])
        for p in ([tp] if os.path.exists(tp) else sorted(glob.glob(tp[:-3] + "-*.md"))):
            if p not in seen_p:
                seen_p.add(p)
                x = open(p, encoding="utf-8").read()
                tl += x.count("\n")
                tb += len(x.encode("utf-8"))
    for rp in sorted({r["readme_path"] for r in rows}):
        f = os.path.join(root, rp)
        if not os.path.exists(f):
            continue
        x = open(f, encoding="utf-8").read()
        if any(r["readme_path"] == rp and r["readme_action"] == "create" for r in rows):
            tl += x.count("\n")
            tb += len(x.encode("utf-8"))
        else:
            for ln in x.split("\n"):
                if any(f"](./{os.path.basename(p)})" in ln for p in seen_p):
                    tl += 1
                    tb += len(ln.encode("utf-8")) + 1
    sk0 = rows[0]["target_path"].split("/")[1]
    lic = os.path.join(root, "skills", sk0, "LICENSE.md")
    um = os.path.join(os.path.dirname(os.path.abspath(unit)), "_units.tsv")
    first = False
    if os.path.exists(um):
        first = any(x["unit"] == os.path.basename(unit)[:-4] and x["part"] == "1"
                    for x in csv.DictReader(open(um, encoding="utf-8"), delimiter="\t"))
    if first and os.path.exists(lic):
        x = open(lic, encoding="utf-8").read()
        tl += x.count("\n")
        tb += len(x.encode("utf-8"))
    print(f"unit total (pages + README rows + LICENSE if first unit, SKILL.md excluded): {tl} lines / {tb} B "
          f"(cap {UNIT_LINES} / {UNIT_BYTES})")
    if tl > UNIT_LINES or tb > UNIT_BYTES:
        ng.append(f"NG unit total {tl} lines / {tb} B exceeds {UNIT_LINES} / {UNIT_BYTES}")
    if "--check-skills" in sys.argv:
        # 共有の check_skills.py（layout.md v1.4）をそのまま実行する。コードの無いページは "- No official example:" の行で通る。
        # tier はページ単位（各ページの frontmatter の原本リポジトリ、decisions.md）の data/guides/_page_tiers.tsv を渡す。
        # data/services.tsv には docs_path "/" の行（operator-5g-core、tier 空欄）があり、最長一致で /kusto などサービスの
        # 接頭辞に入らない URL が全部 tier "?" になるため
        Z = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        sk = rows[0]["target_path"].split("/")[1]
        # ページ単位の tier の表は unit 一式の隣（out/guides-units-vN/_page_tiers.tsv）を優先する（版ごとに整形の索引が違うため）
        tiers_tsv = os.path.join(os.path.dirname(os.path.abspath(unit)), "_page_tiers.tsv")
        if not os.path.exists(tiers_tsv):
            tiers_tsv = os.path.join(Z, "data", "guides", "_page_tiers.tsv")
        import subprocess
        cmd = [sys.executable, "-I", os.path.join(Z, "tools", "check_skills.py"), os.path.join(root, "skills"), sk,
               "--require-license", "--doc-tiers", tiers_tsv,
               "--old-names", os.path.join(Z, "data", "old_names.tsv"), "--services-assign", os.path.join(Z, "data", "assign.tsv")]
        if os.path.exists(os.path.join(Z, "data", "check_allow.tsv")):
            cmd += ["--allow", os.path.join(Z, "data", "check_allow.tsv")]
        cp = subprocess.run(cmd, capture_output=True, text=True)
        kept = 0
        for ln in cp.stdout.splitlines():
            if ln.startswith("NG "):
                ng.append(ln)
                kept += 1
        # fail-closed: check_skills.py は所見のほか「対象のスキルが無い」でも rc=1 を返す。NG 行が無いのに rc≠0 なら失敗扱い
        if cp.returncode != 0 and kept == 0:
            ng.append(f"NG check_skills.py rc={cp.returncode} without NG lines: {(cp.stdout + cp.stderr).strip()[-300:]!r}")
        print(f"check_skills: rc={cp.returncode} findings={kept}")
        # 部分版 SKILL.md の対応表: ブランチにあるカテゴリ README（手書き・機械生成とも）を全部載せる（layout.md §6）。
        # check_skills.py はこれを見ないため、ここで見る（試行 2026-12-02: gen3 の cli / rest を足した木でも 0 件で通った）
        skd = os.path.join(root, "skills", sk)
        skt = open(os.path.join(skd, "SKILL.md"), encoding="utf-8").read() if os.path.exists(os.path.join(skd, "SKILL.md")) else ""
        for rd in sorted(glob.glob(os.path.join(skd, "references", "*", "README.md"))):
            cat = os.path.basename(os.path.dirname(rd))
            if f"references/{cat}/README.md" not in skt:
                ng.append(f"NG skills/{sk}/SKILL.md: no mapping row linking references/{cat}/README.md")
    for x in ng:
        print(x)
    print(f"unit={os.path.basename(unit)} rows={len(rows)} pages_checked={pages_checked} findings={len(ng)} prose_lines_not_found={prose_total}")
    return 1 if ng else 0


if __name__ == "__main__":
    sys.exit(main())
