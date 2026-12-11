"""az コア（拡張なし）のコマンド表をオフラインで列挙する（Azure Phase 0-9 / 0-11 の az 照合の正）。

Usage (venv の python で実行。HOME / AZURE_CONFIG_DIR / AZURE_EXTENSION_DIR は scratch 配下に向けておくこと):
  python -I az_dump.py OUT_TSV
ログイン・API 呼び出しはしない（コマンド表の読み込みのみ）。出力列: command, group(top), status, n_params
status は preview / experimental / deprecated / GA（コマンド自身またはグループ継承の情報）。"""
import sys
from azure.cli.core import get_default_cli
from azure.cli.core.file_util import create_invoker_and_load_cmds_and_args

cli = get_default_cli()
create_invoker_and_load_cmds_and_args(cli)
loader = cli.invocation.commands_loader
rows = []
for name, cmd in sorted(loader.command_table.items()):
    st = []
    if getattr(cmd, "preview_info", None): st.append("preview")
    if getattr(cmd, "experimental_info", None): st.append("experimental")
    if getattr(cmd, "deprecate_info", None): st.append("deprecated")
    rows.append([name, name.split()[0], "+".join(st) or "GA", str(len(cmd.arguments))])
with open(sys.argv[1], "w", encoding="utf-8") as f:
    f.write("command\tgroup\tstatus\tn_params\n")
    for r in rows: f.write("\t".join(r) + "\n")
print(f"commands={len(rows)} groups={len(set(r[1] for r in rows))} "
      f"preview={sum('preview' in r[2] for r in rows)} experimental={sum('experimental' in r[2] for r in rows)} "
      f"deprecated={sum('deprecated' in r[2] for r in rows)} params={sum(int(r[3]) for r in rows)}")
