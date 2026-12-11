"""guide_check_unit.py の表の行の照合（_table_row_ok、ユーザー決定 2026-12-06 / PR #1915）の自己テスト。

原文どおりのセルの表の行は通り、捏造したセル・`<br>` 以降の捏造・表の外の捏造は従来どおり報告されることを確かめる。
引数を省くと同じディレクトリの guide_check_unit.py を検査する。Usage: python3 -I guide_check_unit_table_selftest.py [<script>]
"""
import importlib.util, os, sys
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "guide_check_unit.py")
spec = importlib.util.spec_from_file_location("g", path)
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
src = ("### Options\n`--force`\nForce project files to be overwritten.\n`action`\nValues: `CREATE` \\| `READ`\n"
       "`--endpoint`\nDefault: `http://127.0.0.1.3001`\n| Option | Description |\n")
pool = "\n".join(g._norm(x) for x in src.split("\n"))
page = ("---\nsource: https://x/y.html\n---\n\n# t\n\n## Options / Props\n\n| Option | Description |\n| --- | --- |\n"
        "| `--force` | Force project files to be overwritten. |\n"
        "| `action` | Values: `CREATE` \\| `READ` |\n"
        "| `--endpoint` | Default: `http://127.0.0.1:3001` |\n"
        "| `--force` | Force project files to be overwritten.<br>This sentence is fabricated by an editor. |\n"
        "| `--fabricated` | Force project files to be overwritten. |\n"
        "| `--force` | Completely made-up description text. |\n"
        "Force project files to be overwritten. Plus fabricated prose outside a table.\n"
        "\n## Notes\n\n- Corrected from the official docs: the source says \"http://127.0.0.1.3001\"; x.\n")
m = g.prose_misses(page, pool)
for x in m:
    print("MISS", x)
expect = 4 if hasattr(g, "_table_row_ok") else 7
print("misses", len(m), "expected", expect, "OK" if len(m) == expect else "FAIL")
sys.exit(0 if len(m) == expect else 1)
