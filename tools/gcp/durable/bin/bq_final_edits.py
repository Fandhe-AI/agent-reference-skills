"""gcp-bigquery / gcp-knowledge-catalog 最終 PR: 姉妹スキル・索引 SKILL.md・CLAUDE.md の更新（clone のルートで 1 回だけ実行）。"""
import os, sys
os.chdir(sys.argv[1])
BQ = '`gcp-bigquery`（予定）'
E = {
    'skills/gcp-observability/SKILL.md': [
        ('- `gcp-bigquery`（予定）— sink の宛先', '- `gcp-bigquery` — sink の宛先'),
        ('- Pub/Sub・BigQuery 側の設定（予定スキル）、', '- Pub/Sub 側の設定（`gcp-messaging-workflows`）・BigQuery 側の設定（`gcp-bigquery`）、')],
    'skills/gcp-observability/references/observability-storage-analytics/log-analytics.md': [
        ('BigQuery itself belongs to `gcp-bigquery` (planned).', 'BigQuery itself belongs to the `gcp-bigquery` skill.')],
    'skills/gcp-observability/references/observability-storage-analytics/storage-overview.md': [
        ('the `gcp-bigquery` skill (planned) covers BigQuery datasets themselves.', 'the `gcp-bigquery` skill covers BigQuery datasets themselves.')],
    'skills/gcp-observability/references/logging-buckets-views/log-analytics-upgrade-and-linked-datasets.md': [
        ('BigQuery datasets are covered by `gcp-bigquery` (planned).', 'BigQuery datasets are covered by the `gcp-bigquery` skill.')],
    'skills/gcp-devops/SKILL.md': [('- `gcp-bigquery`（予定）— BigQuery', '- `gcp-bigquery` — BigQuery')],
    'skills/gcp-messaging-workflows/SKILL.md': [('- `gcp-bigquery`（予定）— Pub/Sub の export 先', '- `gcp-bigquery` — Pub/Sub の export 先')],
    'skills/gcp-messaging-workflows/references/pubsub-export-subscriptions/bigquery.md': [
        ('it belongs to the planned `gcp-bigquery`.', 'it belongs to the `gcp-bigquery` skill.')],
    'skills/gcp-security/SKILL.md': [('- `gcp-bigquery`（予定）— BigQuery', '- `gcp-bigquery` — BigQuery')],
    'skills/gcp-security/references/vpc-service-controls-concepts/access-level-design.md': [
        ('BigQuery is in `gcp-bigquery` (planned).', 'BigQuery is in the `gcp-bigquery` skill.')],
    'skills/gcp-integration/SKILL.md': [('- `gcp-bigquery`（予定）— コネクタ', '- `gcp-bigquery` — コネクタ')],
    'skills/gcp-databases-nosql/SKILL.md': [
        ('- BigQuery は `gcp-bigquery`（予定）が担当。', '- BigQuery は `gcp-bigquery` が担当。'),
        ('- BigQuery — `gcp-bigquery`（予定）', '- BigQuery — `gcp-bigquery`')],
    'skills/gcp-security-compliance/SKILL.md': [('- `gcp-bigquery`（予定）— BigQuery。', '- `gcp-bigquery` — BigQuery。')],
    'skills/gcp-databases-relational/SKILL.md': [
        ('BigQuery は `gcp-bigquery`（予定）が担当。', 'BigQuery は `gcp-bigquery` が担当。'),
        ('- BigQuery — `gcp-bigquery`（予定）', '- BigQuery — `gcp-bigquery`')],
    'skills/gcp-services-index/SKILL.md': [
        ('深層スキル 26 件（', '深層スキル 27 件（'),
        ('`gcp-iac` / `gcp-bigquery` / `gcp-agent-platform`', '`gcp-iac` / `gcp-bigquery` / `gcp-knowledge-catalog` / `gcp-agent-platform`'),
        ('・`gcp-devops`・`gcp-iac` が収録済みで', '・`gcp-devops`・`gcp-iac`・`gcp-bigquery`・`gcp-knowledge-catalog` が収録済みで'),
        ('      gcp-integration.md\n', '      gcp-integration.md\n      gcp-knowledge-catalog.md\n')],
}
for p, pairs in E.items():
    s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a, s.count(a))
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s)
# CLAUDE.md
p = 'CLAUDE.md'; t = open(p, encoding='utf-8').read()
R = [
    ('## Current Skills (171)', '## Current Skills (173)'),
    ('gcp-cli, gcp-client-libraries,', 'gcp-bigquery, gcp-cli, gcp-client-libraries,'),
    ('gcp-iac, gcp-integration,', 'gcp-iac, gcp-integration, gcp-knowledge-catalog,'),
    ('残り（bigquery 等）と波 3 は未収録で、',
     '続いてデータ分析を 2 スキルに分けて収録済み: `gcp-bigquery`（BigQuery のデータセット・テーブル・パーティション / クラスタリング・クエリ・'
     'スクリプト / ルーティン・読み込み・Storage Write / Read API・Data Transfer Service・エクスポート / continuous queries・外部テーブル・'
     'Lakehouse（旧 BigLake）/ Iceberg / Omni・検索インデックス・sharing（旧 Analytics Hub）・行 / 列レベルのセキュリティ・CMEK / VPC Service Controls・'
     '予約・移行と SQL 変換・BigQuery ML・生成 AI / ベクトル検索・Dataform・Gemini in BigQuery。22 カテゴリの手書きガイド、'
     'GoogleSQL の関数・構文・INFORMATION_SCHEMA・BigQuery ML の SQL・GQL・legacy SQL・bq CLI・Dataform CLI の 8 群 276 ページの機械変換'
     '（`_/tools/gcp/gen_sqlref.py`。レビュー指摘の訂正は生成物でなく同ファイルの SQL_FIXES に書き、本文の変更は Notes に Corrected / Added として残す）、'
     'gcloud 3 グループ（`biglake` / `bq` / `data-catalog`）・REST 9 API・IAM 16 サービスの機械生成。分割 PR #1172〜#1224 の 51 本 + 最終 PR）と '
     '`gcp-knowledge-catalog`（Knowledge Catalog（旧 Dataplex Universal Catalog）の entries / aspects・メタデータ import / export・検索・'
     'business glossary / data products / data domains・データ品質 / profiling・context enrichment / insights・Data Catalog からの移行と Data Lineage。'
     '8 カテゴリの手書きガイドと gcloud 2 グループ（`dataplex` / `datalineage`）・REST 2 API・IAM 2 サービスの機械生成。分割 PR #1162〜#1171 の 10 本 + '
     'BigQuery と共通の最終 PR）。Data Catalog はメタデータ検索・カタログ機能が 2026-06-01 に停止したが、BigQuery の列レベルのアクセス制御・'
     'データマスキングに使う Policy Tag Manager は継続して `datacatalog.googleapis.com` で提供されるため、`datacatalog` の機械生成は `gcp-bigquery` に置く。'
     'legacy SQL は GoogleSQL への移行の参照として収録し、公式例の誤り（`LIMIT` とウィンドウの範囲、`NOT IN` と `NULL`、ワイルドカードの制約等）は '
     'SQL_FIXES で直した。#1218 以降の `gen_machine.py` の変更（REST のパラメータ表を `## Options / Props` へ移す、例を HTTP の要求行にする等）は、'
     '他の収録済み gcp-* スキルと `gcp-knowledge-catalog` の REST / rest-schemas にはまだ反映していない。'
     '残り（agent-platform 等）と波 3 は未収録で、'),
]
for old, new in R:
    assert t.count(old) == 1, (old, t.count(old))
    t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('ok', len(E))
