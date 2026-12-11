"""生成ページを secret_gate.py の STDIN 形式（`+++ b/<path>` と `+<line>`）にして標準出力へ流す。値は加工しない。
Usage: python3 -I secret_feed.py GEN_ROOT [GLOB=azure-*] | python3 -I secret_gate.py"""
import glob, os, sys
root = sys.argv[1]
pat = sys.argv[2] if len(sys.argv) > 2 else "azure-*"
out = sys.stdout
for p in sorted(glob.glob(os.path.join(root, pat, "**", "*.md"), recursive=True)):
    out.write(f"+++ b/{os.path.relpath(p, root)}\n@@ -0,0 +1 @@\n")
    with open(p, encoding="utf-8") as f:
        for l in f:
            out.write("+" + l if l.endswith("\n") else "+" + l + "\n")
