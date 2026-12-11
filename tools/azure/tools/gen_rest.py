"""Azure REST の機械生成ページ（layout.md §3.1）。azure-rest-api-specs（SHA pin）の OpenAPI から spec unit ごとに
`references/rest/<unit-slug>/{README.md,operations-N.md,types-N.md}` と各スキルの `references/rest/README.md` を書く。

対象 operation は rest_inventory.py が決めた rest_ops.tsv（readme の tag 規則: stable tag の全 operation + 新しい preview tag にだけある
operation）。担当スキルは assign_kind.tsv（kind=rest、`a;b` は共有で両方に書く、OUT は書かない）。
x-ms-examples の JSON は載せない（ユーザー決定 b）。説明は spec の文を 1 行に畳んで verbatim（gen_common.esc）。

型のリンクは「同じページか前のページ」だけをリンクにし、後ろのページは平文で書く（types ページ間に循環リンクを作らない。
PR を types → operations の順に積めば、どの時点でもリンクが閉じる。plan_units.py の前提）。

Usage:
  python3 -I gen_rest.py SPEC_ROOT DATA_DIR OUT_DIR [--rest-fence readme|none|request-line] [--skills a,b]
出力: OUT_DIR/<skill>/references/rest/...、OUT_DIR/rest_units.tsv、OUT_DIR/rest_report.txt、
      OUT_DIR/rest_placeholder_audit.jsonl（`<` を含む原文と、それを書いたページ。check_placeholders.py の入力）
"""
import argparse
import collections
import csv
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_common import (RETRIEVED, SPEC_SHA, Anchors, code, esc, one, page, pack, readme, require_empty, write)  # noqa: E402

BLOB = f"https://github.com/Azure/azure-rest-api-specs/blob/{SPEC_SHA}/specification/"
TREE = f"https://github.com/Azure/azure-rest-api-specs/tree/{SPEC_SHA}/specification/"
METHODS = ("get", "put", "post", "patch", "delete", "head", "options")
CONSTRAINT_KEYS = ("minimum", "maximum", "exclusiveMinimum", "exclusiveMaximum", "minLength", "maxLength", "pattern",
                   "minItems", "maxItems", "uniqueItems", "multipleOf", "minProperties", "maxProperties")
# 型・パラメーター・operation の x-ms-* のうち、表で別に扱うもの（それ以外は「Extensions」に JSON で出す）
OP_HANDLED = {"operationId", "parameters", "responses", "description", "summary", "tags", "x-ms-examples",
              "x-ms-long-running-operation", "x-ms-long-running-operation-options", "x-ms-pageable", "deprecated",
              "produces", "consumes", "requestBody", "security", "externalDocs"}


class Spec:
    """JSON の読み込みと $ref 解決（ファイルを跨ぐ参照を含む）。解決できなかった参照は unresolved に記録する。"""

    def __init__(self, root):
        self.root = os.path.abspath(root)
        self.cache = {}
        self.unresolved = collections.Counter()

    def load(self, path):
        if path not in self.cache:
            try:
                with open(path, encoding="utf-8-sig") as f:
                    self.cache[path] = json.load(f)
            except Exception:
                self.cache[path] = None
        return self.cache[path]

    def resolve(self, ref, base):
        f, _, ptr = ref.partition("#")
        path = os.path.normpath(os.path.join(os.path.dirname(base), f)) if f else base
        node = self.load(path)
        if node is None:
            self.unresolved[f"{self.rel(base)} -> {ref} (file missing)"] += 1
            return None, path, ptr
        for part in [p for p in ptr.split("/") if p]:
            part = part.replace("~1", "/").replace("~0", "~")
            node = node.get(part) if isinstance(node, dict) else None
            if node is None:
                self.unresolved[f"{self.rel(base)} -> {ref} (pointer missing)"] += 1
                return None, path, ptr
        return node, path, ptr

    def rel(self, path):
        return os.path.relpath(path, self.root).replace(os.sep, "/")


def slug_of(spec_path):
    parts = spec_path.split("/")
    plane = parts[1]
    toks = [parts[0]] + parts[2:]
    out = []
    for t in toks:
        t = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
        tt = t.replace("microsoft-", "")
        if out and (t == out[-1] or tt == out[-1] or tt.replace("-", "") == out[0].replace("-", "")):
            continue
        out.append(t)
    s = "-".join(out)
    return s + ("-data-plane" if plane == "data-plane" else "")


def readme_block(readme_path, tag):
    """readme.md の ```yaml $(tag) == '<tag>' ブロックを verbatim（本文の行）で返す。無ければ None。"""
    if not tag or tag == "-" or not os.path.exists(readme_path):
        return None
    txt = open(readme_path, encoding="utf-8", errors="replace").read()
    m = re.search(r"^```\s*ya?ml\s+\$\(tag\)\s*==\s*'" + re.escape(tag) + r"'\s*$", txt, re.M)
    if not m:
        return None
    end = txt.find("\n```", m.end())
    lines = txt[m.end():end].strip("\n").split("\n")
    # input-file: とその直下の列挙だけを連続範囲として切り出す（suppressions / directive は載せない）
    for i, ln in enumerate(lines):
        if re.match(r"^\s*input-file:", ln):
            j = i + 1
            while j < len(lines) and re.match(r"^\s*-\s*\S", lines[j]):
                j += 1
            return m.group(0).strip(), "\n".join(lines[i:j])
    return None


_TEXT = {}


def def_lines(path, name, obj, container="definitions"):
    """OpenAPI ファイルの definitions/<name> の行範囲を探し、(開始行, 終了行, 行のリスト) を返す。抜いた文字列を JSON として
    読んで定義と一致することを確かめる（一致しなければ None）。80 行を超える定義は使わない（fence を短く保つ）。"""
    if path not in _TEXT:
        try:
            _TEXT[path] = open(path, encoding="utf-8-sig").read().split("\n")
        except Exception:
            _TEXT[path] = []
    L = _TEXT[path]
    try:
        di = next(i for i, l in enumerate(L) if re.match(r'^\s*"' + container + r'"\s*:\s*\{\s*$', l))
    except StopIteration:
        return None
    ind = len(L[di]) - len(L[di].lstrip())
    pat = re.compile(r'^(\s*)' + re.escape(json.dumps(name)) + r'\s*:\s*\{\s*$')
    for i in range(di + 1, len(L)):
        m = pat.match(L[i])
        if not m or len(m.group(1)) <= ind:
            continue
        depth, j = 0, i
        while j < len(L):
            depth += L[j].count("{") - L[j].count("}")
            if depth == 0:
                break
            j += 1
        if j - i + 1 > 80:
            return None
        chunk = L[i:j + 1]
        try:
            txt = "{" + "\n".join(chunk).rstrip().rstrip(",") + "}"
            if json.loads(txt).get(name) != obj:
                return None
        except Exception:
            return None
        return i + 1, j + 1, chunk
    return None


class Unit:
    def __init__(self, spec, sp, prov, ops_rows, audit, links_cap):
        self.spec, self.sp, self.prov, self.rows = spec, sp, prov, ops_rows
        self.types = {}          # key -> dict(name, schema, file, ptr)
        self.order = []          # 到達順
        self.queue = []
        self.audit = audit
        self.files = sorted({r["file"] for r in ops_rows})
        self.children = None
        self._child_files = set()
        self.reqline = {}

    # ---- 型の登録 ----
    def key_for_ref(self, ref, base):
        node, path, ptr = self.spec.resolve(ref, base)
        if node is None:
            return None
        k = (path, ptr)
        if k not in self.types:
            name = ptr.split("/")[-1].replace("~1", "/").replace("~0", "~") or os.path.basename(path)
            self.types[k] = {"name": name, "schema": node, "file": path, "inline": False}
            self.order.append(k)
            self.queue.append(k)
        return k

    def key_inline(self, parent_key, suffix, schema):
        path, ptr = parent_key
        k = (path, ptr + "/" + suffix)
        if k not in self.types:
            self.types[k] = {"name": self.types[parent_key]["name"] + "." + suffix, "schema": schema, "file": path,
                             "inline": True}
            self.order.append(k)
            self.queue.append(k)
        return k

    # ---- 型の表示 ----
    def type_cell(self, s, base, ctx_key=None, ctx_name="", link=None):
        """スキーマ s の型を表のセル用の文字列にする。参照した型は登録する。link(key) -> Markdown。"""
        if not isinstance(s, dict):
            return "any"
        if "$ref" in s:
            k = self.key_for_ref(s["$ref"], base)
            return link(k) if k else code(s["$ref"].split("/")[-1]) + " (unresolved)"
        al = s.get("allOf")
        if isinstance(al, list) and len(al) == 1 and isinstance(al[0], dict) and "$ref" in al[0] and not s.get("properties"):
            return self.type_cell(al[0], base, ctx_key, ctx_name, link)
        t = s.get("type")
        if isinstance(t, list):
            t = " \\| ".join(str(x) for x in t)
        if t == "array" or "items" in s:
            return "array of " + self.type_cell(s.get("items"), base, ctx_key, ctx_name + "Item", link)
        if (s.get("properties") or s.get("allOf") or s.get("discriminator")) and ctx_key is not None:
            if ctx_key[0] == "@op":
                k = (ctx_key[1], f"/@op/{ctx_key[2]}/{ctx_name}")
                if k not in self.types:
                    self.types[k] = {"name": f"{ctx_key[2]}.{ctx_name}", "schema": s, "file": ctx_key[1], "inline": True}
                    self.order.append(k)
                    self.queue.append(k)
            else:
                k = self.key_inline(ctx_key, ctx_name or "inline", s)
            return link(k)
        if isinstance(s.get("additionalProperties"), dict):
            return "map of " + self.type_cell(s["additionalProperties"], base, ctx_key, ctx_name + "Value", link)
        if s.get("additionalProperties") is True:
            return "map of any"
        for comb in ("oneOf", "anyOf"):
            if isinstance(s.get(comb), list):
                return f"{comb}: " + ", ".join(self.type_cell(x, base, ctx_key, ctx_name, link) for x in s[comb])
        base_t = t or ("object" if s.get("properties") else "any")
        if s.get("format"):
            base_t += f" ({s['format']})"
        if s.get("type") == "file":
            base_t = "file"
        return base_t

    def constraints(self, s):
        if not isinstance(s, dict):
            return ""
        c = []
        for k in CONSTRAINT_KEYS:
            if k in s:
                c.append(f"{k} {code(json.dumps(s[k], ensure_ascii=False))}")
        if "default" in s:
            c.append(f"default {code(json.dumps(s['default'], ensure_ascii=False))}")
        if isinstance(s.get("enum"), list):
            c.append("enum " + ", ".join(code(json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v) for v in s["enum"]))
        if isinstance(s.get("x-ms-enum"), dict):
            e = s["x-ms-enum"]
            c.append("x-ms-enum " + code(e.get("name", "")) + (f" (modelAsString {str(e.get('modelAsString')).lower()})"
                                                               if "modelAsString" in e else ""))
        for k, v in sorted(s.items()):
            if k.startswith("x-ms-") and k != "x-ms-enum":
                c.append(f"{k} {code(json.dumps(v, ensure_ascii=False))}")
        if s.get("x-nullable") is not None:
            c.append(f"x-nullable {code(json.dumps(s['x-nullable']))}")
        if s.get("deprecated"):
            c.append("deprecated")
        if isinstance(s.get("items"), dict):
            ic = self.constraints({k: v for k, v in s["items"].items() if k in CONSTRAINT_KEYS or k in ("enum", "x-ms-enum")})
            if ic:
                c.append("items: " + ic)
        return "; ".join(c)

    def d(self, text, where):
        """説明文（verbatim、esc 済み）。`<` を含む原文は監査ファイルに残す。"""
        if text is None or text == "":
            return ""
        if "<" in str(text):
            self.audit.append((where, str(text)))
        return esc(text)

    # ---- operation ----
    def params_of(self, r):
        doc = self.spec.load(os.path.join(self.spec.root, r["file"]))
        base = os.path.join(self.spec.root, r["file"])
        paths = dict(doc.get("paths") or {})
        paths.update(doc.get("x-ms-paths") or {})
        item = paths.get(r["path"]) or {}
        op = item.get(r["method"].lower()) or {}
        ps = collections.OrderedDict()
        for p in list(item.get("parameters") or []) + list(op.get("parameters") or []):
            pb = base
            if isinstance(p, dict) and "$ref" in p:
                p2, pb, _ = self.spec.resolve(p["$ref"], base)
                if p2 is None:
                    ps[("?", p["$ref"])] = ({"name": p["$ref"], "in": "?"}, base, True)
                    continue
                p = p2
            if not isinstance(p, dict):
                continue
            ps[(p.get("name"), p.get("in"))] = (p, pb, False)
        return doc, base, item, op, list(ps.values())

    def render_op(self, r, link):
        doc, base, item, op, params = self.params_of(r)
        oid = r["operationId"]
        L = [f"### `{oid}`", ""]
        L.append(f"- Request: {code(r['method'] + ' ' + r['path'])}")
        kind = {"stable": "stable", "preview-only": "preview-only (not in the stable tag)",
                "stable-in-preview-tag": "stable (only in the preview tag)"}[r["kind"]]
        L.append(f"- api-version: `{r['api_version']}` ({kind})")
        if op.get("summary"):
            L.append(f"- Summary: {self.d(op['summary'], oid)}")
        if op.get("description"):
            L.append(f"- Description: {self.d(op['description'], oid)}")
        if op.get("tags"):
            L.append("- Tags: " + ", ".join(code(t) for t in op["tags"]))
        if op.get("deprecated"):
            L.append("- Deprecated: true")
        if op.get("x-ms-long-running-operation"):
            o = op.get("x-ms-long-running-operation-options") or {}
            L.append("- Long-running: true" + (f" ({', '.join(k + ' ' + code(json.dumps(v, ensure_ascii=False)) for k, v in sorted(o.items()))})"
                                                 if o else ""))
        if "x-ms-pageable" in op:
            pg = op["x-ms-pageable"] or {}
            L.append("- Pageable: " + (", ".join(f"{k} {code(json.dumps(v, ensure_ascii=False))}" for k, v in sorted(pg.items()))
                                        if pg else "true"))
        for k in ("consumes", "produces"):
            if op.get(k):
                L.append(f"- {k.capitalize()}: " + ", ".join(code(x) for x in op[k]))
        if op.get("security") is not None:
            L.append("- Security: " + code(json.dumps(op["security"], ensure_ascii=False)))
        if isinstance(op.get("externalDocs"), dict) and op["externalDocs"].get("url"):
            L.append("- External docs: " + esc(op["externalDocs"].get("description") or "") + " " + op["externalDocs"]["url"])
        ext = {k: v for k, v in op.items() if k not in OP_HANDLED}
        for k, v in sorted(ext.items()):
            L.append(f"- {k}: " + code(json.dumps(v, ensure_ascii=False)))
        L += ["", "| Name | In | Type | Required | Constraints | Description |", "| --- | --- | --- | --- | --- | --- |"]
        n_params = 0
        # 要求行（AWS と同じ例外の fence）に api-version を入れるのは、query の api-version パラメーターを持つ operation だけ
        # （Storage のデータプレーンのように x-ms-version ヘッダーで版を渡すものには付けない）。版は spec の info.version
        self.reqline[oid] = (r["method"], r["path"],
                             (doc.get("info") or {}).get("version") if any(p.get("name") == "api-version" and p.get("in") == "query"
                                                                          for p, _, broken in params if not broken) else None)
        for p, pb, broken in params:
            n_params += 1
            if broken:
                L.append(f"| {code(p['name'])} | ? | unresolved $ref | — | — | — |")
                continue
            loc = p.get("in", "")
            if loc == "body" or "schema" in p:
                ty = self.type_cell(p.get("schema"), pb, ("@op", pb, oid), re.sub(r"[^A-Za-z0-9]", "", p.get("name", "")) or "body", link)
                cons = self.constraints(p.get("schema") if loc != "body" else {})
            else:
                ty = self.type_cell(p, pb, None, "", link)
                cons = self.constraints(p)
            for k in ("collectionFormat", "allowEmptyValue"):
                if k in p:
                    cons = (cons + "; " if cons else "") + f"{k} {code(json.dumps(p[k]))}"
            req = "yes" if (p.get("required") or loc == "path") else "no"
            L.append(f"| {code(p.get('name', ''))} | {loc} | {ty} | {req} | {cons} | {self.d(p.get('description'), oid)} |")
        rb = op.get("requestBody")
        if isinstance(rb, dict):
            if "$ref" in rb:
                rb, _, _ = self.spec.resolve(rb["$ref"], base)
                rb = rb or {}
            for ct, cv in sorted((rb.get("content") or {}).items()):
                ty = self.type_cell((cv or {}).get("schema"), base, ("@op", base, oid), "requestBody", link)
                L.append(f"| body ({code(ct)}) | body | {ty} | {'yes' if rb.get('required') else 'no'} |  | {self.d(rb.get('description'), oid)} |")
        L += ["", "| Status | Type | Headers | Extensions | Description |", "| --- | --- | --- | --- | --- |"]
        for st, resp in (op.get("responses") or {}).items():
            rbase = base
            if isinstance(resp, dict) and "$ref" in resp:
                resp, rbase, _ = self.spec.resolve(resp["$ref"], base)
            if not isinstance(resp, dict):
                L.append(f"| {code(st)} | unresolved |  |  |  |")
                continue
            sch = resp.get("schema")
            if sch is None and isinstance(resp.get("content"), dict):
                sch = next((v.get("schema") for v in resp["content"].values() if isinstance(v, dict) and v.get("schema")), None)
            ty = self.type_cell(sch, rbase, ("@op", rbase, oid), "response" + re.sub(r"[^A-Za-z0-9]", "", str(st)), link) if sch is not None else "—"
            hd = ", ".join(code(h) for h in (resp.get("headers") or {}))
            ex = ", ".join(f"{k} {code(json.dumps(v, ensure_ascii=False))}" for k, v in sorted(resp.items()) if k.startswith("x-ms-"))
            L.append(f"| {code(st)} | {ty} | {hd} | {ex} | {self.d(resp.get('description'), oid)} |")
        L.append("")
        return "\n".join(L) + "\n", n_params

    # ---- discriminator の子（allOf で親を指す型）----
    def child_index(self):
        """allOf の親 → 子の索引。型の登録で新しいファイル（common-types や別ファイルの定義）が増えたら作り直す。"""
        files = set(os.path.join(self.spec.root, f) for f in self.files)
        files |= {k[0] for k in self.types}
        if self.children is not None and files <= self._child_files:
            return self.children
        self._child_files = files
        self.children = collections.defaultdict(list)
        for path in sorted(files):
            doc = self.spec.load(path) or {}
            defs = doc.get("definitions") or ((doc.get("components") or {}).get("schemas")) or {}
            pre = "/definitions/" if "definitions" in doc else "/components/schemas/"
            for name, dd in defs.items():
                for a in (dd.get("allOf") or []) if isinstance(dd, dict) else []:
                    if isinstance(a, dict) and "$ref" in a:
                        node, pth, ptr = self.spec.resolve(a["$ref"], path)
                        if node is not None:
                            self.children[(pth, ptr)].append((path, pre + name.replace("~", "~0").replace("/", "~1")))
        return self.children

    def render_type(self, k, link):
        t = self.types[k]
        s, base = t["schema"], t["file"]
        name = t["name"]
        L = [f"### `{name}`", ""]
        if not isinstance(s, dict):
            return "\n".join(L + ["- Schema: " + code(json.dumps(s)), ""]) + "\n"
        if s.get("description"):
            L += [self.d(s["description"], name), ""]
        if s.get("title"):
            L.append(f"- Title: {esc(s['title'])}")
        src = self.spec.rel(base)
        if not src.startswith(self.sp + "/"):
            L.append(f"- Defined in: {code(src)}")
        par = [x for x in (s.get("allOf") or []) if isinstance(x, dict)]
        if par:
            L.append("- allOf: " + ", ".join(self.type_cell(x, base, k, "allOf", link) for x in par))
        if s.get("discriminator"):
            L.append(f"- Discriminator: {code(s['discriminator'] if isinstance(s['discriminator'], str) else json.dumps(s['discriminator']))}")
        # 多相の子: 親が discriminator を持つ型の子、または x-ms-discriminator-value を持つ子（ExecutionActivity → CopyActivity の
        # ように、discriminator は祖先にだけある多段の階層）。ただの allOf の子（ProxyResource を継承する全リソース等）は辿らない
        kids = []
        for path, ptr in self.child_index().get(k, []):
            node, _, _ = self.spec.resolve("#" + ptr, path)
            if isinstance(node, dict) and (s.get("discriminator") or "x-ms-discriminator-value" in node):
                kids.append((path, ptr, node))
        if kids:
            ks = []
            for path, ptr, node in kids:
                kk = (path, ptr)
                if kk not in self.types:
                    self.types[kk] = {"name": ptr.split("/")[-1].replace("~1", "/").replace("~0", "~"), "schema": node,
                                      "file": path, "inline": False}
                    self.order.append(kk)
                    self.queue.append(kk)
                ks.append(link(kk))
            L.append("- Subtypes (allOf this type): " + ", ".join(ks))
        if "x-ms-discriminator-value" in s:
            L.append(f"- x-ms-discriminator-value: {code(s['x-ms-discriminator-value'])}")
        ty = s.get("type")
        if ty and ty != "object":
            L.append(f"- Type: {self.type_cell({kk: vv for kk, vv in s.items() if kk not in ('description', 'allOf', 'properties')}, base, k, 'value', link)}")
            cons = self.constraints(s)
            if cons:
                L.append(f"- Constraints: {cons}")
        else:
            for kx, v in sorted(s.items()):
                if kx.startswith("x-ms-") and kx not in ("x-ms-discriminator-value", "x-ms-enum"):
                    L.append(f"- {kx}: {code(json.dumps(v, ensure_ascii=False))}")
            if "additionalProperties" in s:
                L.append(f"- additionalProperties: {self.type_cell(s['additionalProperties'], base, k, 'additionalProperties', link) if isinstance(s['additionalProperties'], dict) else code(json.dumps(s['additionalProperties']))}")
        props = s.get("properties") or {}
        req = set(s.get("required") or [])
        if props:
            L += ["", "| Name | Type | Required | Read-only | Constraints | Description |", "| --- | --- | --- | --- | --- | --- |"]
            for pn, pv in props.items():
                pv = pv if isinstance(pv, dict) else {}
                pdesc = pv.get("description")
                rd = pv.get("readOnly")
                if "$ref" in pv and (pdesc is None or rd is None):
                    tgt, _, _ = self.spec.resolve(pv["$ref"], base)
                    if isinstance(tgt, dict):
                        rd = tgt.get("readOnly") if rd is None else rd
                cons = self.constraints({kk: vv for kk, vv in pv.items() if kk != "readOnly"})
                L.append(f"| {code(pn)} | {self.type_cell(pv, base, k, pn, link)} | {'yes' if pn in req else 'no'} | "
                         f"{'yes' if rd else 'no'} | {cons} | {self.d(pdesc, name)} |")
        e = s.get("x-ms-enum") if isinstance(s.get("x-ms-enum"), dict) else None
        if e and isinstance(e.get("values"), list):
            L += ["", "| Value | Name | Description |", "| --- | --- | --- |"]
            for v in e["values"]:
                if isinstance(v, dict):
                    L.append(f"| {code(json.dumps(v.get('value'), ensure_ascii=False) if not isinstance(v.get('value'), str) else v.get('value'))} | "
                             f"{esc(v.get('name') or '')} | {self.d(v.get('description'), name)} |")
        L.append("")
        return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec_root")
    ap.add_argument("data")
    ap.add_argument("out")
    ap.add_argument("--rest-fence", default="request-line", choices=["none", "request-line"])
    ap.add_argument("--skills", default="")
    ap.add_argument("--allow-existing", action="store_true", help="out が gen_* の共有ディレクトリのとき（gen_all が先に空を確認）")
    a = ap.parse_args()
    if not a.allow_existing:
        require_empty(a.out)
    want = set(x for x in a.skills.split(",") if x)
    spec = Spec(a.spec_root)
    prov = {r["spec_path"]: r for r in csv.DictReader(open(os.path.join(a.data, "rest_providers.tsv"), encoding="utf-8"), delimiter="\t")}
    ops = collections.defaultdict(list)
    for r in csv.DictReader(open(os.path.join(a.data, "rest_ops.tsv"), encoding="utf-8"), delimiter="\t"):
        ops[r["spec_path"]].append(r)
    owners = collections.defaultdict(list)
    for r in csv.DictReader(open(os.path.join(a.data, "assign_kind.tsv"), encoding="utf-8"), delimiter="\t"):
        if r["kind"] == "rest":
            owners[r["id"]] += [s for s in r["skill"].split(";") if s and s != "OUT"]
    slugs = {sp: slug_of(sp) for sp in prov}
    for sl, n in collections.Counter(slugs.values()).items():
        if n > 1:
            # 衝突したら、最も短い spec_path 以外は省略しない形（全セグメント）にする
            grp = sorted((sp for sp in slugs if slugs[sp] == sl), key=len)
            for sp in grp[1:]:
                parts = sp.split("/")
                slugs[sp] = "-".join(re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-") for t in [parts[0]] + parts[2:]) + \
                    ("-data-plane" if parts[1] == "data-plane" else "")
    dup = [s for s, n in collections.Counter(slugs.values()).items() if n > 1]
    if dup:
        sys.exit(f"slug collision: {dup}")
    rep = open(os.path.join(a.out, "rest_report.txt"), "w", encoding="utf-8")
    unit_tsv = open(os.path.join(a.out, "rest_units.tsv"), "w", encoding="utf-8")
    unit_tsv.write("spec_path\tskills\tslug\tn_ops\tn_types\tops_pages\ttypes_pages\tfence\n")
    audit_f = open(os.path.join(a.out, "rest_placeholder_audit.jsonl"), "w", encoding="utf-8")
    per_skill_rows = collections.defaultdict(list)
    tot = collections.Counter()
    no_fence = []
    for sp in sorted(prov):
        sk = [s for s in owners.get(sp, []) if not want or s in want]
        if not sk:
            continue
        rows = sorted(ops.get(sp, []), key=lambda r: r["operationId"].lower())
        P = prov[sp]
        if not rows:
            rep.write(f"SKIP no in-scope operations: {sp} (definitions {P['n_definitions']})\n")
            tot["units_no_ops"] += 1
            continue
        slug = slugs[sp]
        audit = []
        U = Unit(spec, sp, P, rows, audit, None)
        readme_p = os.path.join(spec.root, sp, "readme.md")
        has_readme = os.path.exists(readme_p)
        src = BLOB + sp + "/readme.md" if has_readme else TREE + sp
        stable_tag, prev_tag = P["stable_tag_or_version"], P["preview_tag_or_version"]
        blk = None
        if a.rest_fence == "readme" and P["rule"] == "readme":
            blk = readme_block(readme_p, stable_tag) or readme_block(readme_p, prev_tag)

        # 1) operation を描画（型を登録）。リンクは仮の印 \x00T<idx>\x00 にして、ページ割り当て後に置き換える
        idx = {}

        def link(k):
            if k not in idx:
                idx[k] = len(idx)
            return f"\x00T{idx[k]}\x00"
        op_items = []
        n_par = 0
        for r in rows:
            t, n = U.render_op(r, link)
            n_par += n
            op_items.append((r["operationId"], t))
        # 2) 型を到達順に描画（描画中に新しい型が増える）
        rendered = {}
        while True:
            while U.queue:
                k = U.queue.pop(0)
                if k in rendered:
                    continue
                rendered[k] = U.render_type(k, link)
            # 後から増えたファイルにある多相の子（親を描画した時点では索引に無かったもの）を拾い、親を描画し直す
            again = []
            for k in list(rendered):
                s_ = U.types[k]["schema"]
                for path, ptr in U.child_index().get(k, []):
                    node, _, _ = spec.resolve("#" + ptr, path)
                    if isinstance(node, dict) and isinstance(s_, dict) and (s_.get("discriminator") or "x-ms-discriminator-value" in node) \
                            and (path, ptr) not in U.types:
                        again.append(k)
                        break
            if not again:
                break
            for k in again:
                rendered[k] = U.render_type(k, link)
        # 検査: x-ms-discriminator-value を持つ定義で、allOf を辿った祖先が描画済みなのに自分が描画されていないものを数える
        for path in sorted(U._child_files | {os.path.join(spec.root, f) for f in U.files}):
            doc_ = spec.load(path) or {}
            defs_ = doc_.get("definitions") or {}
            for nm_, dd in defs_.items():
                if not isinstance(dd, dict) or "x-ms-discriminator-value" not in dd:
                    continue
                me = (path, "/definitions/" + nm_.replace("~", "~0").replace("/", "~1"))
                if me in rendered:
                    continue
                stack, seen_, hit = [(dd, path)], set(), False
                while stack and not hit:
                    cur, cp = stack.pop()
                    for a_ in cur.get("allOf") or []:
                        if isinstance(a_, dict) and "$ref" in a_:
                            node_, pth_, ptr_ = spec.resolve(a_["$ref"], cp)
                            if (pth_, ptr_) in rendered:
                                hit = True
                                break
                            if node_ is not None and (pth_, ptr_) not in seen_ and isinstance(node_, dict):
                                seen_.add((pth_, ptr_))
                                stack.append((node_, pth_))
                if hit:
                    rep.write(f"MISSING SUBTYPE {sp} {spec.rel(path)}#{nm_}\n")
                    tot["missing_subtypes"] += 1
        # 同名の型（別ファイル・inline）は表示名を一意にする
        names = collections.Counter(U.types[k]["name"].lower() for k in rendered)
        disp = {}
        for k in rendered:
            nm = U.types[k]["name"]
            if names[nm.lower()] > 1:
                rel = spec.rel(k[0])
                rel = rel[len(sp) + 1:] if rel.startswith(sp + "/") else rel
                disp[k] = f"{nm}` (`{rel}`)"
                dk = disp[k]
                rendered[k] = rendered[k].replace(f"### `{nm}`", f"### `{dk}", 1)
            else:
                disp[k] = nm
        order = sorted(rendered, key=lambda k: (U.types[k]["name"].lower(), spec.rel(k[0])))
        # ページの枠（frontmatter・使い方・fence・Notes の Source 行）の大きさを上限から先に引く。Notes にはページに出るファイルを 1 行ずつ
        # 並べるので、unit の全ファイル数で見積もる（上振れ側）
        nfiles = len({spec.rel(k[0]) for k in rendered} | set(U.files))
        rb = readme_block(os.path.join(spec.root, sp, "readme.md"), P["stable_tag_or_version"]) if P["rule"] == "readme" else None
        fr_l = 45 + nfiles + (len(rb[1].splitlines()) if rb else 6)
        fr_b = 4500 + 260 * nfiles + (len(rb[1]) + 400 if rb else 400)
        # 仮の印はリンクに置き換わると長くなるので、1 個 90 バイトとして詰める
        sz = lambda t: re.sub(r"\x00T\d+\x00", "x" * 90, t)  # noqa: E731
        op_text = dict(op_items)
        tpages = [[(k, rendered[k]) for k, _ in pg] for pg in pack([(k, sz(rendered[k])) for k in order], frame=(fr_l, fr_b))]
        opages = [[(k, op_text[k]) for k, _ in pg] for pg in pack([(k, sz(t)) for k, t in op_items], frame=(fr_l, fr_b))]
        # 3) アンカーと所属ページ
        where = {}
        for i, pg in enumerate(tpages, 1):
            A = Anchors()
            for k, t in pg:
                head = t.split("\n", 1)[0][4:]
                where[k] = (i, A.add(head.replace("`", "")))
        inv = {v: k for k, v in idx.items()}

        def fill(text, cur_types_page=None):
            def rep_(m):
                k = inv[int(m.group(1))]
                if k not in where:
                    return code(U.types[k]["name"])
                pg, anc = where[k]
                label = U.types[k]["name"]
                if cur_types_page is not None and pg > cur_types_page:
                    # 後ろのページの型はリンクにせず（PR の順のリンク閉包）、ページとアンカーを文字で示す。同じページに同名の型が
                    # 複数（spec ファイル違い）あるとページ名だけでは定義を特定できない（gen6 で 887 件）ため、アンカーまで書く
                    return f"{code(label)} (types-{pg}.md#{anc})"
                fn = f"types-{pg}.md"
                tgt = f"#{anc}" if cur_types_page == pg else f"{fn}#{anc}"
                return f"[{code(label)}]({tgt})"
            return re.sub(r"\x00T(\d+)\x00", rep_, text)

        base_dir = None
        notes_common = [
            f"- Source: {src} (commit {SPEC_SHA}, " + (f"stable tag `{stable_tag}`, " if stable_tag != "-" else "") +
            (f"preview tag `{prev_tag}`, " if prev_tag != "-" else "") + f"latest stable api-version `{P['latest_stable_api_version']}`, retrieved {RETRIEVED})",
            f"- Generated from the OpenAPI (Swagger) files of Azure/azure-rest-api-specs (MIT) by a script: operations, parameters "
            f"($ref resolved, including common-types), responses, types and x-ms-* extensions are copied from the spec. Descriptions are verbatim, "
            f"joined into one line, with Markdown control characters escaped. x-ms-examples are not included.",
            "- Version rule: all operations of the readme's stable tag, plus operations that exist only in a newer preview tag "
            "(marked preview-only). Operations that exist only in older api-versions are not listed.",
        ]
        if P["rule"] != "readme":
            notes_common.append("- This spec directory has no readme.md tag for these files; the newest stable / preview api-version directories were used.")
        usage_common = [
            f"Spec `{sp}` ({P['plane'].replace('-', ' ')}) of the Azure REST API specifications, commit `{SPEC_SHA[:12]}`.",
        ]
        hosts = set()
        secs = {}
        for f in U.files:
            dd = spec.load(os.path.join(spec.root, f)) or {}
            if dd.get("x-ms-parameterized-host"):
                hosts.add("x-ms-parameterized-host hostTemplate " + code(dd["x-ms-parameterized-host"].get("hostTemplate", "")))
            elif dd.get("host"):
                hosts.add("host " + code(dd["host"]) + (" basePath " + code(dd["basePath"]) if dd.get("basePath") else ""))
            for sn, sv in (dd.get("securityDefinitions") or {}).items():
                secs[sn] = sv
        if hosts:
            usage_common += ["", "- Hosts: " + "; ".join(sorted(hosts))]
        if secs:
            usage_common += ([""] if not hosts else []) + ["- Security definitions: " + "; ".join(
                f"{code(n)} ({esc(v.get('type', ''))}" + (f", {esc(v.get('in', ''))} {code(v.get('name', ''))}" if v.get("name") else "") +
                (f", scopes {', '.join(code(x) for x in (v.get('scopes') or {}))}" if v.get("scopes") else "") + ")"
                for n, v in sorted(secs.items()) if isinstance(v, dict))]

        def fence_lines(first_op_row):
            """operations ページ: 要求行（AWS の aws-* と同じ例外。AGENTS.md の文言に合わせる）。
            types ページ: ページの型の 1 つを OpenAPI ファイルから行番号付きで verbatim に抜く（AWS の shapes ページと同型）。"""
            if first_op_row is not None:
                if a.rest_fence != "request-line":
                    return []
                m_, p_, v_ = U.reqline[first_op_row["operationId"]]
                line = f"{m_} {p_}" + ((("&" if "?" in p_ else "?") + f"api-version={v_}") if v_ else "") + " HTTP/1.1"
                return ["Generated example (not in the official docs): the request line of "
                        f"`{first_op_row['operationId']}`, built from the OpenAPI path, method and `api-version` of the spec; no values or body.",
                        "", "```http", line, "```"]
            return []

        def type_snippet(pg):
            best = None
            for k, _ in pg:
                t_ = U.types[k]
                pre_ = "/definitions/" if k[1].startswith("/definitions/") else "/components/schemas/" if k[1].startswith("/components/schemas/") else None
                if t_["inline"] or not pre_:
                    continue
                sn = def_lines(k[0], k[1][len(pre_):].replace("~1", "/").replace("~0", "~"), t_["schema"],
                               "definitions" if pre_ == "/definitions/" else "schemas")
                if sn and (best is None or (sn[1] - sn[0]) < (best[1][1] - best[1][0])):
                    best = (k, sn)
                    if sn[1] - sn[0] <= 25:
                        break
            if not best:
                return []
            k, (a_, b_, lines) = best
            rel_ = spec.rel(k[0])
            return [f"Snippet taken from {BLOB}{rel_}#L{a_}-L{b_} (definition `{U.types[k]['name']}`, lines {a_}-{b_} of the OpenAPI file, verbatim):",
                    "", "```json"] + lines + ["```"]

        out_files = {}
        ntp, nop = len(tpages), len(opages)
        sp_files = sorted({spec.rel(k[0]) for k in rendered} | set(U.files))
        for i, pg in enumerate(tpages, 1):
            body = "".join(fill(t, i) for _, t in pg)
            first, last = U.types[pg[0][0]]["name"], U.types[pg[-1][0]]["name"]
            usage = usage_common + ["", f"Types (definitions) reached from the operations of this spec, `{first}` to `{last}`."
                                    " Links point to types on this page or earlier pages; types on later pages are named in plain text with their page and anchor (`types-N.md#anchor`)."]
            fl = type_snippet(pg)
            if fl:
                usage += [""] + fl
            else:
                no_fence.append(f"{sp} types-{i}.md")
            notes = notes_common[:1] + [f"- Source: {BLOB}{f} (commit {SPEC_SHA}, retrieved {RETRIEVED})" for f in sorted({spec.rel(k[0]) for k, _ in pg})] + notes_common[1:]
            rel = ["- [README](./README.md)"] + [f"- [types-{j}.md](./types-{j}.md)" for j in range(1, i)]
            out_files[f"types-{i}.md"] = page(src, f"REST types: {sp.split('/', 2)[-1] if '/' in sp else sp}" + (f" (part {i}/{ntp})" if ntp > 1 else ""),
                                              usage, [body], notes, rel)
        for i, pg in enumerate(opages, 1):
            body = "".join(fill(t) for _, t in pg)
            first_row = next(r for r in rows if r["operationId"] == pg[0][0])
            usage = usage_common + ["", f"Operations `{pg[0][0]}` to `{pg[-1][0]}`. Nested types link to the `types-N.md` pages of this spec."]
            fl = fence_lines(first_row)
            if fl:
                usage += [""] + fl
            prev = any(r["kind"] != "stable" for r in rows if r["operationId"] in {k for k, _ in pg})
            notes = list(notes_common)
            pfiles = sorted({r["file"] for r in rows if r["operationId"] in {k for k, _ in pg}})
            notes[1:1] = [f"- Source: {BLOB}{f} (commit {SPEC_SHA}, retrieved {RETRIEVED})" for f in pfiles]
            if any("?" in r["path"] for r in rows if r["operationId"] in {k for k, _ in pg}):
                notes.append("- Paths with a query part (for example `?comp=...`) are `x-ms-paths` keys of the spec and are shown as written there.")
            if prev:
                notes.append("- Preview-only operations are not in the stable tag and may change; their api-version is a preview version.")
            rel = ["- [README](./README.md)"] + [f"- [types-{j}.md](./types-{j}.md)" for j in range(1, ntp + 1)]
            out_files[f"operations-{i}.md"] = page(src, f"REST operations: {sp.split('/', 2)[-1] if '/' in sp else sp}" + (f" (part {i}/{nop})" if nop > 1 else ""),
                                                   usage, [body], notes, rel)
            if not fl:
                no_fence.append(f"{sp} operations-{i}.md")
        rd_rows = []
        for i, pg in enumerate(opages, 1):
            rd_rows.append((f"operations-{i}", f"Operations {code(pg[0][0])} to {code(pg[-1][0])} ({len(pg)})", f"operations-{i}.md"))
        for i, pg in enumerate(tpages, 1):
            rd_rows.append((f"types-{i}", f"Types {code(U.types[pg[0][0]]['name'])} to {code(U.types[pg[-1][0]]['name'])} ({len(pg)})", f"types-{i}.md"))
        out_files["README.md"] = readme(f"REST: {sp}", rd_rows)
        n_prev = sum(1 for r in rows if r["kind"] != "stable")
        for s in sk:
            d = os.path.join(a.out, s, "references", "rest", slug)
            for fn, t in out_files.items():
                write(os.path.join(d, fn), t)
            per_skill_rows[s].append((code(sp.split('/', 2)[-1] if '/' in sp else sp) + f" ({P['plane']})",
                                      f"{len(rows)} operations ({n_prev} preview), {len(rendered)} types; api-version "
                                      f"{code(P['latest_stable_api_version'])}" if P['latest_stable_api_version'] != '-' else
                                      f"{len(rows)} operations ({n_prev} preview), {len(rendered)} types; preview only",
                                      f"{slug}/README.md"))
        for where_, text in audit:
            for s in sk:
                audit_f.write(json.dumps({"skill": s, "unit": slug, "item": where_, "text": text}, ensure_ascii=False) + "\n")
        unit_tsv.write(f"{sp}\t{';'.join(sk)}\t{slug}\t{len(rows)}\t{len(rendered)}\t{nop}\t{ntp}\t"
                       f"{a.rest_fence}\n")
        tot["units"] += 1
        tot["ops"] += len(rows)
        tot["types"] += len(rendered)
        tot["params"] += n_par
        tot["ops_pages"] += nop * len(sk)
        tot["types_pages"] += ntp * len(sk)
    for s, rr in per_skill_rows.items():
        write(os.path.join(a.out, s, "references", "rest", "README.md"), readme("rest", sorted(rr, key=lambda x: x[2])))
    rep.write(f"TOTAL {dict(tot)}\n")
    rep.write(f"unresolved refs {sum(spec.unresolved.values())} distinct {len(spec.unresolved)}\n")
    for k, v in spec.unresolved.most_common():
        rep.write(f"  UNRESOLVED {v} {k}\n")
    rep.write(f"pages without a fence {len(no_fence)}\n")
    for x in no_fence:
        rep.write(f"  NOFENCE {x}\n")
    rep.close()
    print(f"rest: {dict(tot)} unresolved_refs={sum(spec.unresolved.values())} (distinct {len(spec.unresolved)}) pages_without_fence={len(no_fence)}")


if __name__ == "__main__":
    main()
