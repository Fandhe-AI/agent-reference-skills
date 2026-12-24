"""生成ページを secret_gate.py の STDIN 形式（`+++ b/<path>` と `+<line>`）にして標準出力へ流す。値は加工しない。
Usage: python3 -I secret_feed.py GEN_ROOT [GLOB=azure-*] | python3 -I secret_gate.py"""
import glob, os, sys
root = sys.argv[1]
pat = sys.argv[2] if len(sys.argv) > 2 else "azure-*"
out = sys.stdout


def stop(e):
    sys.exit(f"secret_feed: cannot read a directory ({type(e).__name__})")  # glob は読めないディレクトリを黙って飛ばす


for _ in os.walk(root, onerror=stop):
    pass
pages = sorted(glob.glob(os.path.join(root, pat, "**", "*.md"), recursive=True))
if not pages:
    sys.exit(f"secret_feed: no .md under {root}/{pat}")  # 空の入力をゲートが「検出なし」にしないよう、失敗で終わる
for p in pages:
    with open(p, encoding="utf-8", newline="\n") as f:
        lines = f.readlines()
    # 行数はゲートが見出しと追加行を分けるのに使うので、正しい値を書く
    out.write(f"+++ b/{os.path.relpath(p, root)}\n@@ -0,0 +1,{len(lines)} @@\n")
    for l in lines:
        out.write("+" + l if l.endswith("\n") else "+" + l + "\n")
