"""azure-rest-api-specs の operation 棚卸し（Azure Phase 0-5 / 0-11 の REST 照合の入力を作る）。

Usage:
  python3 -I rest_inventory.py SPEC_ROOT OUT_TSV [OPS_TSV]

SPEC_ROOT  checkout の `specification/`（読み取りのみ）。
OUT_TSV    spec unit（readme.md のあるディレクトリ。無ければ `stable/` `preview/` の直前までのパス）ごとに 1 行。
OPS_TSV    収録対象 operation を 1 行ずつ（spec_path, api_version, kind, operationId, method, path, file）。
           check_coverage.py がスキルのページと突合する入力。

収録規則（Phase 0-5 の提案。readme 規則が主、ディレクトリ規則は readme の無い unit の代替と比較用）:
- readme 規則: unit の readme.md の既定 `tag:` と各 `yaml $(tag) == '<tag>'` ブロックの `input-file:` を読む。
  * stable tag = input-file がすべて `stable/` の tag のうち、既定 tag（stable なら最優先）、無ければ最大の api-version を含む tag。
    Compute のように 1 unit に版系列が複数ある（ComputeRP 2026-04-01 / DiskRP 2026-03-02 / GalleryRP 2025-12-03）場合も
    tag が現行の組み合わせを持つため、取りこぼさない（ディレクトリ規則では 107 operation を落とす）。
  * preview tag = `preview/` のファイルを含む tag のうち、最大 api-version が stable tag の最大より新しいもの（既定 tag を優先）。
  * 収録 = stable tag の全 operationId + preview tag にのみある operationId（preview-only）。
  * 旧版（stable tag に無く旧 stable にだけある operationId）は operationId の突合で除外する。
- ディレクトリ規則（比較用）: unit 内の最大 stable 版の operation + それより新しい最新 preview にだけある operation。
`examples/` `common-types/` `scenarios/` と paths / definitions を持たない JSON は無視する。
"""
import json
import os
import re
import sys

METHODS = {"get", "put", "post", "patch", "delete", "head", "options"}
TAGBLK = re.compile(r"^```\s*ya?ml\s+\$\(tag\)\s*==\s*'([^']+)'\s*$", re.M)


def vkey(v):
    nums = [int(x) for x in re.findall(r"\d+", v)]
    return (nums, "preview" not in v.lower(), v)


def stab_ver(relpath):
    parts = relpath.replace("\\", "/").split("/")
    for i, c in enumerate(parts):
        if c in ("stable", "preview") and i + 1 < len(parts):
            return c, parts[i + 1]
    return None, None


def load_swaggers(root):
    files = {}
    bad = 0
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in ("examples", "common-types", "scenarios", "node_modules")]
        for fn in fns:
            if not fn.endswith(".json"):
                continue
            full = os.path.join(dp, fn)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            parts = rel.split("/")
            if len(parts) < 2 or parts[1] not in ("resource-manager", "data-plane"):
                continue
            if "stable" not in parts and "preview" not in parts:
                continue
            try:
                with open(full, encoding="utf-8-sig") as f:
                    doc = json.load(f)
            except Exception:
                bad += 1
                continue
            if not isinstance(doc, dict):
                continue
            paths = {}
            for k in ("paths", "x-ms-paths"):
                if isinstance(doc.get(k), dict):
                    paths.update(doc[k])
            defs = doc.get("definitions") if isinstance(doc.get("definitions"), dict) else {}
            if not paths and not defs:
                continue
            ops = {}
            for p, item in paths.items():
                if isinstance(item, dict):
                    for m, op in item.items():
                        if m in METHODS and isinstance(op, dict) and op.get("operationId"):
                            ops[op["operationId"]] = (m.upper(), p)
            files[rel] = {"ops": ops, "defs": set(defs.keys())}
    return files, bad


def parse_readme(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    default = None
    for m in re.finditer(r"^```\s*ya?ml\s*$(.*?)^```", txt, re.M | re.S):
        mm = re.search(r"^\s*tag:\s*['\"]?([^'\"\s]+)", m.group(1), re.M)
        if mm:
            default = mm.group(1)
            break
    tags = {}
    for m in TAGBLK.finditer(txt):
        end = txt.find("```", m.end())
        body = txt[m.end():end]
        # input-file: の直下の列挙だけを読む（suppressions: の from: にも `- x.json` があり、混ぜると tag 全体が無効になる。
        # 2026-12-02、DeviceRegistry の既定 tag package-2026-11 が落ちて 2024-11 が選ばれたことで判明）
        inp = []
        lines = body.splitlines()
        for i, ln in enumerate(lines):
            m1 = re.match(r"^\s*input-file:\s*(\S+\.json)?\s*$", ln)
            if not m1:
                continue
            if m1.group(1):
                inp.append(m1.group(1).strip("'\""))
            for ln2 in lines[i + 1:]:
                m2 = re.match(r"^\s*-\s*['\"]?([^'\"\s]+\.json)", ln2)
                if not m2:
                    break
                inp.append(m2.group(1))
        if inp:
            tags.setdefault(m.group(1), []).extend(inp)
    return default, tags


def main():
    root, out = sys.argv[1], sys.argv[2]
    ops_out = sys.argv[3] if len(sys.argv) > 3 else None
    files, bad = load_swaggers(root)
    # unit by directory rule
    dir_units = {}
    for rel in files:
        parts = rel.split("/")
        idx = next(i for i, c in enumerate(parts) if c in ("stable", "preview"))
        dir_units.setdefault("/".join(parts[:idx]), []).append(rel)
    # readmes
    readmes = {}
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in ("examples", "common-types", "node_modules")]
        if "readme.md" in fns:
            rel = os.path.relpath(dp, root).replace(os.sep, "/")
            p = rel.split("/")
            if len(p) >= 2 and p[1] in ("resource-manager", "data-plane"):
                readmes[rel] = os.path.join(dp, "readme.md")

    def unit_of(rel):
        best = None
        for r in readmes:
            if rel.startswith(r + "/") and (best is None or len(r) > len(best)):
                best = r
        return best

    file_unit = {r: unit_of(r) for r in files}
    by_unit = {}
    for r, u in file_unit.items():
        by_unit.setdefault(u, []).append(r)
    rows, oprows = [], []
    covered = set()
    stats = {"readme_units": 0, "fallback_units": 0, "missing_input": 0}
    for runit in sorted(readmes):
        default, tags = parse_readme(readmes[runit])
        info = {}
        for t, inp in tags.items():
            rels = [os.path.normpath(runit + "/" + i).replace(os.sep, "/") for i in inp]
            sv = [stab_ver(r) for r in rels]
            if any(s is None for s, _ in sv):
                continue
            present = [r for r in rels if r in files]
            stats["missing_input"] += len(rels) - len(present)
            if not present:
                continue
            kinds = {s for s, _ in sv}
            maxv = max((v for _, v in sv), key=vkey)
            info[t] = {"rels": present, "stable": kinds == {"stable"}, "maxv": maxv}
        if not info:
            continue
        st = [t for t in info if info[t]["stable"]]
        S = default if default in st else (max(st, key=lambda t: (vkey(info[t]["maxv"]), len(info[t]["rels"]))) if st else None)
        pv = [t for t in info if not info[t]["stable"] and (S is None or vkey(info[t]["maxv"]) > vkey(info[S]["maxv"]))]
        P = default if default in pv else (max(pv, key=lambda t: (vkey(info[t]["maxv"]), len(info[t]["rels"]))) if pv else None)
        sops, sdefs, pops = {}, set(), {}
        for r in (info[S]["rels"] if S else []):
            for o, mp in files[r]["ops"].items():
                sops[o] = (mp, r)
            sdefs |= files[r]["defs"]
        for r in (info[P]["rels"] if P else []):
            for o, mp in files[r]["ops"].items():
                if o not in sops:
                    pops[o] = (mp, r)
        under = by_unit.get(runit, [])
        covered.update(under)
        all_ops = set().union(*[set(files[r]["ops"]) for r in under]) if under else set()
        dropped = all_ops - set(sops) - set(pops)
        parts = runit.split("/")
        ns = next((x for x in parts if re.match(r"^Microsoft\.[A-Za-z0-9.]+$", x)), "")
        provider = ns or "/".join(parts[:1] + parts[2:3])
        rows.append([provider, parts[1], runit, "readme", S or "-", info[S]["maxv"] if S else "-", str(len(sops)),
                     P or "-", str(len(pops)), str(len(dropped)), str(len(sdefs)), str(len(under))])
        stats["readme_units"] += 1
        for o, ((m, p), r) in sorted(sops.items()):
            oprows.append([runit, stab_ver(r)[1], "stable", o, m, p, r])
        for o, ((m, p), r) in sorted(pops.items()):
            # preview tag が stable ファイルも含む場合、そのファイルにだけある operation は stable（stable tag より新しい版）
            oprows.append([runit, stab_ver(r)[1], "preview-only" if stab_ver(r)[0] == "preview" else "stable-in-preview-tag",
                           o, m, p, r])
    # fallback: dir units with files not under any readme unit that produced rows
    for unit, rels in sorted(dir_units.items()):
        rest = [r for r in rels if r not in covered]
        if not rest:
            continue
        vers = {}
        for r in rest:
            s, v = stab_ver(r)
            vers.setdefault(v, {"stab": s, "ops": {}, "defs": set()})
            for o, mp in files[r]["ops"].items():
                vers[v]["ops"][o] = (mp, r)
            vers[v]["defs"] |= files[r]["defs"]
        stables = sorted([v for v in vers if vers[v]["stab"] == "stable"], key=vkey)
        previews = sorted([v for v in vers if vers[v]["stab"] == "preview"], key=vkey)
        ls = stables[-1] if stables else None
        lp = previews[-1] if previews and (not ls or vkey(previews[-1]) > vkey(ls)) else None
        sops = vers[ls]["ops"] if ls else {}
        pops = {o: x for o, x in (vers[lp]["ops"].items() if lp else []) if o not in sops}
        all_ops = set().union(*[set(vers[v]["ops"]) for v in vers])
        parts = unit.split("/")
        ns = next((x for x in parts if re.match(r"^Microsoft\.[A-Za-z0-9.]+$", x)), "")
        provider = ns or "/".join(parts[:1] + parts[2:3])
        rows.append([provider, parts[1], unit, "dir", ls or "-", ls or "-", str(len(sops)), lp or "-", str(len(pops)),
                     str(len(all_ops - set(sops) - set(pops))), str(len(vers[ls]["defs"]) if ls else 0), str(len(rest))])
        stats["fallback_units"] += 1
        for o, ((m, p), r) in sorted(sops.items()):
            oprows.append([unit, ls, "stable", o, m, p, r])
        for o, ((m, p), r) in sorted(pops.items()):
            oprows.append([unit, lp, "preview-only", o, m, p, r])
    hdr = ["provider", "plane", "spec_path", "rule", "stable_tag_or_version", "latest_stable_api_version", "n_ops_stable",
           "preview_tag_or_version", "n_preview_only", "n_dropped_old", "n_definitions", "n_swagger_files"]
    with open(out, "w", encoding="utf-8") as f:
        f.write("\t".join(hdr) + "\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    if ops_out:
        with open(ops_out, "w", encoding="utf-8") as f:
            f.write("spec_path\tapi_version\tkind\toperationId\tmethod\tpath\tfile\n")
            for r in oprows:
                f.write("\t".join(r) + "\n")
    tot = lambda i, pl=None: sum(int(r[i]) for r in rows if pl is None or r[1] == pl)
    print(f"swagger_files={len(files)} unparsable_json={bad} readmes={len(readmes)} {stats}")
    print(f"units={len(rows)} providers={len(set(r[0] for r in rows))} "
          f"rm_providers={len(set(r[0] for r in rows if r[1]=='resource-manager'))} "
          f"ops_stable={tot(6)} (rm {tot(6,'resource-manager')} / dp {tot(6,'data-plane')}) "
          f"preview_only={tot(8)} (rm {tot(8,'resource-manager')} / dp {tot(8,'data-plane')}) "
          f"dropped_old={tot(9)} definitions={tot(10)} kept_ops_rows={len(oprows)}")


if __name__ == "__main__":
    main()
