#!/usr/bin/env python3 -I
"""AWS CLI v2 の `aws <namespace> wait <waiter>` のページを機械生成する（ユーザー決定 guides 2、2026-12-02、decisions-guides.md）。

出典と役割:
  - 本文は AWS CLI v2 command reference（docs.aws.amazon.com/cli/latest/reference/<ns>/wait/...、取得 2026-12-02）の
    Markdown twin を verbatim に写す（CC BY-SA 4.0 / コードは MIT-0。LICENSE.md の 1・2 章で足り、章の追加は要らない）。
    Synopsis と Examples の fence は公式の help のもの。`Generated example (not in the official docs)` の行は使わない
    （AGENTS.md の例外は `references/api/` と `references/iam-actions/` の要求行だけで、CLI のコマンド行は対象外）。
  - botocore 1.45.7 の waiters-2.json（Apache-2.0）は照合だけに使い、値はページに載せない: waiter 名（xform_name で
    ハイフン形）・delay・maxAttempts・operation が CLI の説明文と一致するかを数える。
  - Global Options の節と、全コマンド共通の `--cli-input-json | --cli-input-yaml` / `--generate-cli-skeleton` の説明、
    Examples 冒頭の共通 NOTE は各ページで同文のため省き、Notes にその旨を 1 行書く。
  - 担当スキルは aws-cli（計画: CLI 固有コマンドは aws-cli）。assign.tsv で OUT のサービスの名前空間は作らない。

入力は信頼しないデータ（読むだけ）。
Usage: python3 -I gen_cli_waiters.py <A> <botocore_data_dir> <out_dir>
出力: <out_dir>/skills/aws-cli/references/cli-waiters/<ns>.md（1,500 行を超えるものは <ns>-<k>.md）と README.md、
      <out_dir>/_pages.tsv、<out_dir>/_crosscheck.tsv、<out_dir>/_units.tsv
"""
import collections
import csv
import json
import os
import re
import sys

REF = "https://docs.aws.amazon.com/cli/latest/reference/"
RETRIEVED = "2026-12-23"
PAGE_LINES, PAGE_BYTES = 1500, 100000
PR_LINES, PR_BYTES = 4350, 328000
COMMON_OPTS = ("`--cli-input-json` | `--cli-input-yaml`", "`--generate-cli-skeleton`")


def raw_name(u):
    return u.split("://", 1)[1].replace("/", "__")


def sections(text):
    """`## X` 単位に分ける（fence の中は見ない）。"""
    out = collections.OrderedDict()
    cur = "_head"
    out[cur] = []
    in_f = False
    for ln in text.split("\n"):
        if re.match(r"^\s*```", ln):
            in_f = not in_f
        m = re.match(r"^## (.+)$", ln)
        if m and not in_f:
            cur = m.group(1).strip()
            out[cur] = []
            continue
        out[cur].append(ln)
    return {k: "\n".join(v).strip("\n") for k, v in out.items()}


def fix_lists(text, demote):
    """fence の外だけ: `* ` の箇条書きを `- ` に（MD004）、見出しを demote 段下げる（`####` 以下へ）。"""
    out, in_f = [], False
    for ln in text.split("\n"):
        if re.match(r"^\s*```", ln):
            in_f = not in_f
            out.append(ln)
            continue
        if not in_f:
            ln = re.sub(r"^((?:>\s*)*\s*)\* ", r"\1- ", ln)
            m = re.match(r"^(#{1,6}) (.*)$", ln)
            if m:
                ln = "#" * min(6, len(m.group(1)) + demote) + " " + m.group(2)
        out.append(ln)
    return "\n".join(out)


def strip_common_options(opt):
    blocks = re.split(r"\n(?=`--)", opt)
    keep = [b for b in blocks if not b.startswith(COMMON_OPTS)]
    return "\n".join(keep).strip("\n")


def strip_examples_note(ex):
    return re.sub(r"^#### NOTE\n.*?(?=\n\*\*|\n```|\Z)", "", ex, count=1, flags=re.S).strip("\n")


RST_LINK = re.compile(r"\\` (`[^`]+`|\*[^*]+\*) \[(https?://[^\]\s]+)\]\(\2\)\.(html?)\\`_\\_")


def fix_rst_links(text):
    """Markdown twin に残った reStructuredText のリンク（バッククォートと `_\\_` で囲まれ、拡張子 .html がリンクの外に出たもの）を Markdown のリンクにする。
    URL の拡張子がリンクの外に出てリンク先が途切れていた（#1769 の Codex P2、2026-12-02）。fence の外だけ。戻り値は (本文, 件数)。"""
    out, in_f, n = [], False, 0
    for ln in text.split("\n"):
        if re.match(r"^\s*```", ln):
            in_f = not in_f
        elif not in_f:
            ln, k = RST_LINK.subn(lambda m: f"[{m.group(1)}]({m.group(2)}.{m.group(3)})", ln)
            n += k
        out.append(ln)
    return "\n".join(out), n


RST_LIT = re.compile(r"\\`\\`(.+?)\\`\\`")


def fix_rst_literals(text):
    """Markdown twin に残った reStructuredText のインラインリテラル（\\`\\` ... \\`\\`。中の置き換え部分は *name* /
    \\*name\\* の強調で、区切りの前に空白が入る）をインラインコードにする（acm-pca の #1764 レビュー修正と同じ形、
    2026-12-03）: 強調の名前は `<name>`、空白は外す。ディレクトリバケット名の en dash（–）は S3 の名前の規則どおり `--` に戻す。
    fence の外だけ。戻り値は (本文, 件数, en dash を直した件数)。"""
    out, in_f, n, nd = [], False, 0, 0

    def rep(m):
        nonlocal nd
        s = m.group(1)
        # 「for example,」の直後のリテラルは具体的な値なので、強調を外すだけにする（`amzn-s3-demo-bucket--usw2-az1--x-s3`）
        ex_ = m.string[:m.start()].rstrip().endswith("for example,")
        s = re.sub(r"\\?\*([^*\\]+?)\\?\*", lambda x: x.group(1).strip() if ex_ else "<" + x.group(1).strip() + ">", s)
        s = re.sub(r"\s+", "", s)
        if "–" in s:
            nd += 1
            s = s.replace("–", "--")
        return "`" + s + "`"
    for ln in text.split("\n"):
        if re.match(r"^\s*```", ln):
            in_f = not in_f
        elif not in_f:
            ln, k = RST_LIT.subn(rep, ln)
            n += k
        out.append(ln)
    return "\n".join(out), n, nd


OPT_HEAD = re.compile(r"^(`--[^`]+`(?: \| `--[^`]+`)*) \(([^)]+)\)( \[required\])?$")


def options_table(opt):
    """Options の節を表にする（reference-template.md「Options / Props は必ず表形式」、#1769 の Codex P1、2026-12-02）。
    列は Name / Type / Required / Description で、main に入った unit 1・2（#1764 / #1765 のレビューで表にしたページ）と同じ形:
    Description はオプションの本文を全部 1 セルに入れ、段落を `<br>` でつなぐ。引用の深さ（`> > `）は 2 段目から
    `&nbsp;&nbsp;` を深さごとに付け、空行は落とす。Shorthand / JSON Syntax の fence は中身の空白を 1 つに畳んだ
    インラインコードにする。表のセルの縦棒はバックスラッシュでエスケープする。"""
    rows, cur = [], None
    last = {}
    lines = opt.split("\n")
    k = 0
    while k < len(lines):
        ln = lines[k]
        m = OPT_HEAD.match(ln)
        if m:
            cur = [m.group(1), m.group(2), "yes" if m.group(3) else "no", []]
            last = {}
            rows.append(cur)
            k += 1
            continue
        if cur is None:
            k += 1
            continue
        if re.match(r"^\s*```", ln):
            body = []
            k += 1
            while k < len(lines) and not re.match(r"^\s*```", lines[k]):
                body.append(lines[k])
                k += 1
            cur[3].append("`" + re.sub(r"\s+", " ", " ".join(body)).strip() + "`")
            k += 1
            continue
        if ln.strip():
            ln = re.sub(r"^((?:> ?)*)#{1,6} ", r"\1", ln)   # 本文中の見出し（"#### NOTE"）はセルの中では記号を外す
            mm = re.match(r"^((?:> ?)+)(.*)$", ln)
            if mm:
                # 字下げは入れ子のメンバーの中だけ: 1 段浅い直前の行が "(structure)" かメンバー行（"Name -> (string)"）なら
                # その字下げ + 1、そうでなければ親と同じ（"(string)" の下の Constraints や、説明の中の引用は字下げしない）。
                # main の unit 1・2 のページと同じ形（2026-12-02 に 24 ページで照合）
                depth = mm.group(1).count(">")
                txt = mm.group(2).strip()
                if depth <= 1:
                    ind = 0
                else:
                    pt, pi = last.get(depth - 1, ("", 0))
                    ind = pi + 1 if (pt == "(structure)" or re.match(r"^\S+ -> \(", pt)) else pi
                last[depth] = (txt, ind)
                for dd in [x for x in last if x > depth]:
                    del last[dd]
                cur[3].append("&nbsp;&nbsp;" * ind + txt)
            else:
                cur[3].append(ln.strip())
        k += 1
    if not rows:
        return []
    L = ["| Name | Type | Required | Description |", "| --- | --- | --- | --- |"]
    for o, ty, rq, d in rows:
        L.append(f"| {o.replace('|', chr(92) + '|')} | {ty} | {rq} | {'<br>'.join(d).replace('|', chr(92) + '|')} |")
    return L


def xform(name):
    s = re.sub(r"(.)([A-Z][a-z]+)", r"\1-\2", name)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", s)
    return s.lower()


def botocore_waiters(bc, names):
    for n in names:
        if not n:
            continue
        d = os.path.join(bc, n)
        if not os.path.isdir(d):
            continue
        for v in sorted(os.listdir(d), reverse=True):
            p = os.path.join(d, v, "waiters-2.json")
            if os.path.exists(p):
                w = json.load(open(p, encoding="utf-8")).get("waiters", {})
                return n, v, {xform(k): x for k, x in w.items()}
    return None, None, {}


RST_FIXED = [0]
OPT_ROWS = [0]
OPT_NOTABLE = []


PIN_SPLIT = {}
RST_LIT_FIXED = [0]
REVIEW_NS = set()           # waiters-review.tsv の行があるページの namespace（load_review で埋める）
REVIEW = []                 # (file, old, new, count) — data/guides/cli/waiters-review.tsv
REVIEW_HITS = collections.Counter()


def load_review(path):
    """PR のレビューで main に入れた修正（#1764 / #1765 のレビュー対応: Adapted の行、`MetricAlarms`、ARN の書式）。
    列は file / old / new / count。old と new はページの行の並び（改行は \\n）で、old がちょうど count 回出てくることを
    確かめてから置き換える。合わなければ生成を止める（作り直しでレビュー済みの修正が消えないようにする。2026-12-02）。"""
    if not os.path.exists(path):
        return
    for i, r in enumerate(csv.DictReader(open(path, encoding="utf-8"), delimiter="\t"), 2):
        REVIEW_NS.add(re.sub(r"(-\d+)?\.md$", "", r["file"]))
        REVIEW.append((i, r["file"], r["old"].replace("\\n", "\n"), r["new"].replace("\\n", "\n"), int(r["count"])))


def apply_review(fn, txt):
    for i, f, old, new, cnt in REVIEW:
        if f != fn:
            continue
        if txt.count(old) != cnt:
            raise SystemExit(f"waiters-review.tsv:{i}: {fn}: expected {cnt} occurrence(s), found {txt.count(old)}")
        txt = txt.replace(old, new)
        REVIEW_HITS[i] += 1
    return txt


def load_split(d):
    """以前の出力（<d>/skills/aws-cli/references/cli-waiters/<ns>-<k>.md）から、分割したページの waiter の割り当てを読む。"""
    D = os.path.join(d, "skills", "aws-cli", "references", "cli-waiters")
    for f in sorted(os.listdir(D)):
        m = re.fullmatch(r"(.+)-(\d+)\.md", f)
        if not m:
            continue
        sig = open(os.path.join(D, f), encoding="utf-8").read().split("\n## Options / Props")[0]
        for w in re.findall(r"^### (\S+)$", sig, re.M):
            PIN_SPLIT.setdefault(m.group(1), {})[w] = f


def main():
    allow_removed = "--allow-removed-waiters" in sys.argv
    if allow_removed:
        sys.argv.remove("--allow-removed-waiters")
    if "--split-from" in sys.argv:
        i = sys.argv.index("--split-from")
        load_split(sys.argv[i + 1])
        del sys.argv[i:i + 2]
    A, bc, out = sys.argv[1:4]
    load_review(os.path.join(A, "data", "guides", "cli", "waiters-review.tsv"))
    C = os.path.join(A, "data", "guides", "cli")
    rows = list(csv.DictReader(open(os.path.join(C, "cli-measure.tsv"), encoding="utf-8"), delimiter="\t"))
    cmp_ = {r["ns"]: r for r in csv.DictReader(open(os.path.join(A, "cli_compare.tsv"), encoding="utf-8"), delimiter="\t")}
    by_ns = collections.OrderedDict()
    skipped = collections.Counter()
    for r in rows:
        if r["kind"] != "wait":
            continue
        if r["model_skill"] == "OUT":
            skipped[r["ns"]] += 1
            continue
        by_ns.setdefault(r["ns"], []).append(r)
    D = os.path.join(out, "skills", "aws-cli", "references", "cli-waiters")
    os.makedirs(D, exist_ok=True)
    pages, cross = [], []
    for ns, rs in by_ns.items():
        idx = [r for r in rs if r["role"] == "index"]
        subs = [r for r in rs if r["role"] == "subcommand"]
        iu = idx[0]["page"] if idx else REF + ns + "/wait/index.md"
        it = open(os.path.join(C, "raw", raw_name(iu)), encoding="utf-8").read() if idx else ""
        idesc = sections(it).get("Description", "")
        svc, ver, bw = botocore_waiters(bc, [ns, cmp_.get(ns, {}).get("model", ""), ns.replace("-", "")])
        blocks = []
        for s in subs:
            t = open(os.path.join(C, "raw", raw_name(s["page"])), encoding="utf-8").read()
            sec = sections(t)
            name = s["page"].rsplit("/", 1)[1][:-3]
            html = s["page"][:-3] + ".html"
            desc = sec.get("Description", "")
            syn = sec.get("Synopsis", "")
            opt = strip_common_options(sec.get("Options", ""))
            ex = strip_examples_note(sec.get("Examples", ""))
            outp = sec.get("Output", "")
            nfix = 0
            desc, k_ = fix_rst_links(desc); nfix += k_
            opt, k_ = fix_rst_links(opt); nfix += k_
            ex, k_ = fix_rst_links(ex); nfix += k_
            outp, k_ = fix_rst_links(outp); nfix += k_
            RST_FIXED[0] += nfix
            nlit = ndash = 0
            if ns not in REVIEW_NS:   # レビュー行（waiters-review.tsv）で直すページは手を付けない（acm-pca）
                for key_ in ("desc", "opt", "ex", "outp"):
                    v_, k_, d_ = fix_rst_literals(locals()[key_])
                    nlit += k_; ndash += d_
                    if key_ == "desc": desc = v_
                    elif key_ == "opt": opt = v_
                    elif key_ == "ex": ex = v_
                    else: outp = v_
            RST_LIT_FIXED[0] += nlit
            # 照合: botocore の waiter と説明文の delay / maxAttempts / operation
            m = re.search(r"poll every (\d+) seconds.*?after (\d+) failed checks", desc, re.S)
            op = re.search(r"when polling with `([a-z0-9-]+)`", desc)
            b = bw.get(name)
            st = "no-botocore-waiter"
            if b:
                okd = m and int(m.group(1)) == int(b.get("delay", -1)) and int(m.group(2)) == int(b.get("maxAttempts", -1))
                oko = (op.group(1) == xform(b.get("operation", ""))) if op else None
                st = ("delay/attempts-differ" if not okd else "operation-differs" if oko is False
                      else "match" if oko else "match (operation not stated in the description)")
            cross.append((ns, name, svc or "", ver or "", st))
            blocks.append(dict(name=name, html=html, md=s["page"], desc=desc, syn=syn, opt=opt, ex=ex, out=outp, nfix=nfix,
                               nlit=nlit, ndash=ndash))
        # ページに組む（1,500 行 / 100,000 B を超えたら waiter 単位で分ける）
        parts, cur = [], []

        def render(bl, k, n):
            title = f"aws {ns} wait" + (f" (part {k} of {n})" if n > 1 else "")
            src = iu[:-3] + ".html"
            L = ["---", f"source: {src}", "---", "", f"# {title}", "", "## Signature / Usage", ""]
            if idesc:
                L += [idesc, ""]
            for x in bl:
                L += [f"### {x['name']}", "", x["desc"], "", "#### Synopsis", "", x["syn"], ""]
                if x["ex"]:
                    L += ["#### Examples", "", fix_lists(x["ex"], 1), ""]
                if x["out"]:
                    L += ["#### Output", "", fix_lists(x["out"], 1), ""]
            L += ["## Options / Props", ""]
            for x in bl:
                tb = options_table(fix_lists(x["opt"], 0))
                if tb:
                    L += [f"### {x['name']}", ""] + tb + [""]
                    OPT_ROWS[0] += len(tb) - 2
                elif x["opt"]:
                    OPT_NOTABLE.append((ns, x["name"]))
            L += ["## Notes", "",
                  f"- Source: {src} (Markdown twin {iu}; AWS CLI v2 command reference; retrieved {RETRIEVED})"]
            for x in bl:
                L.append(f"- Source: {x['html']} (Markdown twin {x['md']}; retrieved {RETRIEVED})")
            L += ["- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples "
                  "and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / "
                  "`--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each "
                  "Examples section are omitted because they are the same on every command page.",
                  f"- Cross-checked against the waiter definitions of botocore 1.45.7 "
                  f"(`botocore/data/{svc}/{ver}/waiters-2.json`): waiter names, polling interval, maximum attempts and "
                  "polled operation." if svc else
                  "- No waiter definition for this namespace was found in botocore 1.45.7; the page was not cross-checked.",
                  ]
            nf = sum(x["nfix"] for x in bl)
            if nf:
                L.append(f"- Corrected from the official docs: {nf} reStructuredText link(s) that the Markdown twin renders "
                         "with the `.html` extension outside the link target are written as Markdown links to the `.html` page.")
            nl = sum(x["nlit"] for x in bl)
            nd = sum(x["ndash"] for x in bl)
            if nl:
                L.append(f"- Corrected from the official docs: {nl} reStructuredText inline literal(s) that the Markdown twin "
                         "renders as escaped double backticks with stray spaces are written as inline code without the spaces, "
                         "with the emphasized placeholders as `<name>` (a literal that follows \"for example,\" is a concrete value "
                         "and keeps its text without the emphasis)." +
                         (f" In {nd} of them the en dash (–) of the directory bucket name format is written as `--`, as in the "
                          "Amazon S3 directory bucket naming rules (`bucket-base-name--zone-id--x-s3`)." if nd else ""))
            L += ["", "## Related", "", "- [cli-waiters](./README.md)", ""]
            return "\n".join(L)

        def fits(bl):
            # 分割後の見出し "(part k of n)" の分も測る（桁数の多い側で見積もる）
            trial = render(sorted(bl, key=lambda y: y["name"]), 99, 99)
            return trial.count("\n") <= PAGE_LINES and len(trial.encode()) <= PAGE_BYTES

        if ns in PIN_SPLIT:
            # --split-from: 既に main に入ったページの分け方（waiter -> ページ）を変えない（2026-12-02、表にしてページの
            # 行数が変わっても ec2-1〜6 / dms-1・2 のファイル名と中身の waiter を動かさない）
            # 固定した waiter が無くなった・改名された場合は止める（意図して受け入れるときだけ --allow-removed-waiters）
            gone = sorted(set(PIN_SPLIT[ns]) - {x["name"] for x in blocks})
            if gone:
                print(f"pinned waiters not found: {ns} {gone}")
            if gone and not allow_removed:
                raise SystemExit(f"--split-from: pinned waiter not found: {ns} {gone}")
            byfile, new = {}, []
            for x in blocks:
                pf = PIN_SPLIT[ns].get(x["name"])
                (byfile.setdefault(pf, []) if pf else new).append(x)
            parts = [byfile[f] for f in sorted(byfile, key=lambda f: int(re.search(r"-(\d+)\.md$", f).group(1)))]
            # 2026-12-23: 新しい waiter は固定した分割の最後のページに名前順で足し、上限を超える分は次のページにする
            # （固定した waiter が 1 件も残らなければ、通常の詰め方と同じになる）
            for x in new:
                if parts and fits(parts[-1] + [x]):
                    parts[-1] = sorted(parts[-1] + [x], key=lambda y: y["name"])
                else:
                    parts.append([x])
        else:
            for x in blocks:
                if cur and not fits(cur + [x]):
                    parts.append(cur)
                    cur = []
                cur.append(x)
            if cur:
                parts.append(cur)
        for k, bl in enumerate(parts, 1):
            fn = f"{ns}.md" if len(parts) == 1 else f"{ns}-{k}.md"
            txt = render(bl, k, len(parts))
            txt = apply_review(fn, txt)
            open(os.path.join(D, fn), "w", encoding="utf-8").write(txt)
            first = idesc.split("\n")[0] if idesc else f"Wait until a particular condition is satisfied."
            pages.append((fn, ns, len(bl), txt.count("\n"), len(txt.encode()), f"aws {ns} wait" + (f" (part {k} of {len(parts)})" if len(parts) > 1 else ""), first))
    with open(os.path.join(D, "README.md"), "w", encoding="utf-8") as f:
        f.write("# cli-waiters\n\n| Name | Description | Path |\n| --- | --- | --- |\n")
        for fn, ns, n, l, b, title, first in pages:
            f.write(f"| {title} | {first.replace('|', chr(92) + '|')} ({n} waiters) | [{fn}](./{fn}) |\n")
    with open(os.path.join(out, "_pages.tsv"), "w", encoding="utf-8") as f:
        f.write("file\tns\twaiters\tlines\tbytes\n")
        for p in pages:
            f.write("\t".join(str(x) for x in p[:5]) + "\n")
    with open(os.path.join(out, "_crosscheck.tsv"), "w", encoding="utf-8") as f:
        f.write("ns\twaiter\tbotocore_service\tbotocore_version\tstatus\n")
        for c in cross:
            f.write("\t".join(c) + "\n")
    # PR 単位（README の行を含め上限まで詰める。番号は aws-cli の手書き unit とは別系列 cli-waiters-<n>）
    units, cur, cl, cb = [], [], 0, 0
    for p in pages:
        if cur and (cl + p[3] + 1 > PR_LINES or cb + p[4] + 200 > PR_BYTES):
            units.append(cur)
            cur, cl, cb = [], 0, 0
        cur.append(p)
        cl += p[3] + 1
        cb += p[4] + 200
    if cur:
        units.append(cur)
    with open(os.path.join(out, "_units.tsv"), "w", encoding="utf-8") as f:
        f.write("unit\tpages\tlines\tbytes\tfiles\n")
        for i, u in enumerate(units, 1):
            f.write(f"cli-waiters-{i}\t{len(u)}\t{sum(x[3] + 1 for x in u)}\t{sum(x[4] + 200 for x in u)}\t{' '.join(x[0] for x in u)}\n")
    stale = [i for i, *_ in REVIEW if not REVIEW_HITS[i]]
    print("review rows applied", dict(REVIEW_HITS), "stale", stale)
    if stale:
        raise SystemExit(f"waiters-review.tsv rows not applied: {stale}")
    st = collections.Counter(c[4] for c in cross)
    print("namespaces", len(by_ns), "waiters", len(cross), "pages", len(pages), "lines", sum(p[3] for p in pages),
          "bytes", sum(p[4] for p in pages), "units", len(units), "crosscheck", dict(st),
          "skipped OUT namespaces", len(skipped), "pages", sum(skipped.values()),
          "rst links fixed", RST_FIXED[0], "rst literals fixed", RST_LIT_FIXED[0], "option rows", OPT_ROWS[0], "options without a table", OPT_NOTABLE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
