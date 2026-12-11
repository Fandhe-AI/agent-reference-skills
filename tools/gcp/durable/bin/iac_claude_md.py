"""CLAUDE.md に gcp-iac の収録を反映する（clone のルートで 1 回だけ実行）。"""
import os, sys
os.chdir(sys.argv[1])
p = 'CLAUDE.md'
t = open(p, encoding='utf-8').read()
R = [
    ('## Current Skills (170)', '## Current Skills (171)'),
    ('gcp-gke, gcp-integration,', 'gcp-gke, gcp-iac, gcp-integration,'),
    ('残り（iac・bigquery 等）と波 3 は未収録で、',
     '続いて `gcp-iac`（Infrastructure Manager（deployment・revision・preview・deployment groups・Terraform バージョン・state・'
     'Cloud Build による Git 自動化）・Terraform on Google Cloud（`google` / `google-beta` provider・認証・Cloud Storage の state・'
     'import / bulk export・ベストプラクティス・CI/CD・ポリシー検証 `gcloud beta terraform vet`）・Config Connector（KRM）・'
     'fleet packages（`configdelivery`）・Deployment Manager の終了と DM Convert・Runtime Configurator。9 カテゴリ 94 ページの'
     '手書きガイドと gcloud 3 グループ（`infra-manager` / `deployment-manager` / `runtime-config`）・REST 3 API・IAM 4 サービスの'
     '機械生成。分割 PR #1155〜#1160 の 6 本 + 最終 PR）を収録済み。Config Controller と `gcloud container fleet packages` は `gcp-gke`、'
     'Terraform CLI・HCL 言語そのものは HashiCorp のドキュメントが正で、本スキルは Google Cloud 側の使い方のみ。Deployment Manager は '
     '2026-04-01 にサポート終了（docs の索引は 2026-03-31 と書き、両方を原文のまま残す）で、`gen_machine.py` の DM_DEP と '
     '`add_runnable.py` の WARN で生成ページの Notes に出す。公式ガイドの Terraform・Terratest・Kitchen-Terraform・Rego・'
     '`cloudbuild.yaml` の例の誤り（引用符付きの型制約 `type = "map"`、存在しない `stage()` / `terraform kitchen delete`、'
     '`$_REF` のスクリプトへの直接置換、fixture のパス）は HashiCorp・各ツールのタグ固定の README / ソースで確認して Adapted / '
     'Corrected で直した。`gcloud beta resource-config bulk-export --resource-format=terraform` はパース検査中に '
     'config-connector コンポーネントを自動インストールするため検査対象から外し、help に無い `--provider-source` は hidden フラグとして'
     '受け付けるため公式どおり残す。'
     '残り（bigquery 等）と波 3 は未収録で、'),
]
for old, new in R:
    assert t.count(old) == 1, old
    t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('ok')
