"""secret_gate.py の許可リスト（data/secret_allow.tsv）のうち人の確認が要る値を、値を出さずに一覧にする（2026-12-02）。
各ヒットについて、生成ページの行・鍵名・形（英大文字→A、小文字→a、数字→9、16 字まで）・長さ・そのページ自身の出典ファイルで
同じ値が現れる行（azurerm は website/docs の原本、az は docs-cli の YAML）と GitHub の blob URL を書く。値は出力しない。
secret_shapes.py は全出典の部分一致で候補を作るため、短い値は無関係なファイルで「見つかる」ことがある。ここではページ自身の出典だけを見る。
Usage: python3 -I secret_review.py GEN_ROOT ALLOW_TSV N_OLD AZURERM_DOCS DOCSCLI_LATEST > review.tsv"""
import glob, hashlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import secret_gate as G
gen, allow, n_old, rmdocs, cli = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5]
rows = [l.rstrip("\n").split("\t") for l in open(allow, encoding="utf-8")][1:]
old = {r[0] for r in rows[:n_old]}
G._ALLOW_HASH.clear()
shape = lambda v: re.sub(r"[A-Z]", "A", re.sub(r"[a-z]", "a", re.sub(r"[0-9]", "9", v)))[:16]
RM = "https://github.com/hashicorp/terraform-provider-azurerm/blob/78bd7e69c273b4017d85e135a61445218ea1935c/website/docs/"
CLI = "https://github.com/MicrosoftDocs/azure-docs-cli/blob/e3f9c4ae51ac3f475479deb861b387b115ef43ae/docs-ref-autogen/Latest-version/latest/"
cli_files = None
out = []
for p in sorted(glob.glob(os.path.join(gen, "azure-*", "**", "*.md"), recursive=True)):
    t = open(p, encoding="utf-8").read()
    src = re.search(r"^source:\s*(\S+)", t, re.M)
    for ln, l in enumerate(t.split("\n"), 1):
        if not [r for r, ok in G.scan_line(l) if not ok]:
            continue
        hits = [(n, G.strip(v)) for n, v in G.keys(l)] + [("conn:" + m.group(1), m.group(2)) for m in G.CONN.finditer(l)]
        for name, v in hits:
            h = hashlib.sha256(v.encode()).hexdigest()
            where = "-"
            if "/references/azurerm/" in p and src:
                rel = src.group(1).split("/website/docs/", 1)[1]
                lines = open(os.path.join(rmdocs, rel), encoding="utf-8").read().split("\n")
                at = [i + 1 for i, x in enumerate(lines) if v in x]
                where = ",".join(RM + rel + f"#L{i}" for i in at[:3]) or "NOT IN OWN SOURCE"
            elif "/references/cli/" in p:
                if cli_files is None:
                    cli_files = {q: open(q, encoding="utf-8", errors="ignore").read()
                                 for q in glob.glob(os.path.join(cli, "**", "*.yml"), recursive=True)}
                # ページの見出しのコマンド名と同じ YAML（uid の並び）に限る
                cmds = set(re.findall(r"^### (az [a-z0-9 -]+)", t, re.M))
                found = []
                for q, txt in cli_files.items():
                    if v in txt and any(f"name: {c}\n" in txt for c in cmds):
                        i = txt.find(v)
                        found.append(CLI + os.path.relpath(q, cli) + f"#L{txt[:i].count(chr(10)) + 1}")
                where = ",".join(found[:3]) or "NOT IN OWN SOURCE"
            out.append((("old" if h in old else "new"), os.path.relpath(p, gen) + f":{ln}", name, shape(v), str(len(v)), h[:12], where))
print("set\tpage:line\tkey\tshape\tlen\tsha256[:12]\tsource line (own source file)")
for r in sorted(set(out), key=lambda r: (r[0] != "new", -int(r[4]), r[1])):
    print("\t".join(r))
