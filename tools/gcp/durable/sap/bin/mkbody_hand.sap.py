#!/usr/bin/env python3
"""手書き部分 PR の本文を作る。使い方: mkbody_hand.py <skill> <plan.json> <idx> <out.md>
plan の files からカテゴリ別ページ数を数え、共通の方針・検証結果を添える。"""
import sys, json, collections
skill, plan, idx, out = sys.argv[1], json.load(open(sys.argv[2])), int(sys.argv[3]), sys.argv[4]
ent = next(p for p in plan if p['idx'] == idx); N = len(plan)
SAP = {'gcp-sap', 'gcp-sap-apps'}
DESC = {
    'gcp-sap': 'SAP の基盤（SAP HANA・SAP NetWeaver・Pacemaker HA（SLES / RHEL）・Google Cloud\'s Agent for SAP（Backint / disk snapshot / 監視）・SAP 認定マシンタイプ・Bare Metal Solution for SAP・Oracle / ASE / MaxDB / Db2・RISE with SAP・運用とサポート）',
    'gcp-sap-apps': 'SAP のアプリケーション側（ABAP SDK for Google Cloud（on-premises or any cloud / SAP BTP edition）・Vertex AI SDK for ABAP（Agent Platform SDK for ABAP）・BigQuery Connector for SAP・SAP Datasphere / SAP Data Services との連携・Google SecOps for SAP と UDM マッピング）',
    'gcp-bigquery': 'データウェアハウス BigQuery（データセット・テーブル・パーティション / クラスタリング・ロード / Storage Write API / Storage Read API・エクスポート・クエリと性能・BigQuery ML・生成 AI / ベクトル検索・Lakehouse（BigLake）/ Iceberg / Omni・Analytics Hub・Data Transfer Service・行 / 列レベルのセキュリティとデータマスキング・reservations / editions・Dataform・Gemini in BigQuery）',
    'gcp-knowledge-catalog': 'Knowledge Catalog（旧 Dataplex Universal Catalog: entries / aspects・メタデータの import / export・検索・business glossary・data products / data domains・data quality / data profiling・data lineage・Data Catalog からの移行）',
    'gcp-iac': 'Infrastructure as Code（Infrastructure Manager・Terraform on Google Cloud・ポリシー検証・Config Connector・fleet packages・Deployment Manager のサポート終了と移行・Runtime Configurator）',
    'gcp-devops': 'CI/CD・成果物管理・ソース管理・アプリケーション管理（Cloud Build・Artifact Registry・Cloud Deploy・Secure Source Manager・Developer Connect・App Hub・Application Design Center・App Lifecycle Manager・App Optimize・Workload Manager）',
    'gcp-run': 'Cloud Run（services / jobs / worker pools）・Cloud Run functions（旧 Cloud Functions）・App Engine・Cloud Tasks・Cloud Scheduler・Cloud Workstations',
    'gcp-databases-relational': 'Cloud SQL（MySQL / PostgreSQL / SQL Server）・AlloyDB for PostgreSQL・Spanner・Database Migration Service・Database Center',
    'gcp-databases-nosql': 'Firestore（Native / Datastore モード・MongoDB 互換）・Bigtable・Memorystore（Valkey / Redis / Redis Cluster / Memcached）',
    'gcp-gke': 'GKE（Autopilot / Standard）・Backup for GKE・fleet / GKE Enterprise・Config Sync / Policy Controller・Cloud Service Mesh・GKE Multi-Cloud / attached clusters・Google Distributed Cloud software only（VMware / bare metal）',
    'gcp-networking': 'VPC・Cloud NGFW / firewall policies・Cloud DNS・Cloud NAT・Cloud Router・Cloud VPN・Cloud Interconnect・Network Connectivity Center・Private Service Connect・Network Intelligence Center・Cloud IDS / packet mirroring・Secure Web Proxy・Service Directory・Cloud Service Mesh のサービスルーティング・Distributed Cloud connected のネットワーク',
    'gcp-load-balancing': 'Cloud Load Balancing（Application / Network Load Balancer）・backend services・NEG・URL map とトラフィック管理・SSL 証明書 / SSL policies / mTLS・Cloud CDN・Media CDN・Service Extensions',
    'gcp-compute': 'Compute Engine（VM・マシンファミリー・MIG・ディスク / Hyperdisk・スナップショット / イメージ・予約 / CUD・GPU・sole-tenant）・Cloud TPU・Batch・VM Manager（OS Config）・Confidential Computing・Bare Metal Solution・Cluster Director・Oracle Database@Google Cloud',
    'gcp-observability': 'Cloud Logging（Log Router・sink・log bucket / log view・Logs Explorer・log-based metrics・Audit Logs）・Cloud Monitoring（指標・alerting policy・通知・ダッシュボード・PromQL / MQL・uptime check / synthetic monitor・SLO）・Managed Service for Prometheus・Ops Agent・OpenTelemetry / Telemetry API・Cloud Trace・Cloud Profiler・Error Reporting・Observability Analytics・Service Health',
    'gcp-storage':'Cloud Storage・Cloud Storage FUSE・Storage Transfer Service・Transfer Appliance・Filestore・Managed Lustre / Parallelstore・NetApp Volumes・Backup and DR',
    'gcp-security': 'Cloud KMS（Cloud HSM / Cloud EKM / Autokey / CMEK）・Secret Manager・Parameter Manager・Certificate Manager・Certificate Authority Service・IAP・Chrome Enterprise Premium・Access Context Manager・VPC Service Controls・Cloud Armor・Binary Authorization・Artifact Analysis・Assured OSS・Identity Platform・Web Risk',
    'gcp-integration': 'Application Integration（triggers・tasks・data mapping / Data Transformer・variables・error handling・authentication profiles・run-as 認可の変更・CMEK・VPC Service Controls・execution logs）・Integration Connectors（接続・custom connectors・event subscriptions・private / public connectivity）・Data Connectors の IAM ロール',
    'gcp-messaging-workflows': 'Pub/Sub（topic / subscription・push / pull・exactly-once・ordering・dead-letter・export / import・SMT・スキーマ）・Eventarc（Standard / Advanced）・Workflows・Managed Service for Apache Kafka（Kafka Connect・Schema Registry）',
    'gcp-data-pipelines': 'データパイプライン基盤（Dataflow（Apache Beam・pipeline options・Flex Template / classic template・Data Pipelines・managed I/O・Streaming Engine・autoscaling・worker）・Managed Service for Apache Spark（旧 Dataproc: クラスタ・ジョブ・workflow template・Serverless for Apache Spark）・Managed Airflow（旧 Cloud Composer: 環境・DAG・operator）・Orchestration Pipelines・Cloud Data Fusion・Datastream・Dataproc Metastore）',
    'gcp-agent-platform-ml': 'Agent Platform（旧 Vertex AI）の ML 運用側（custom training・hyperparameter tuning / Vizier・Managed Training Clusters・Ray on Agent Platform・endpoint / batch inference・Model Registry・Model Monitoring・Pipelines（KFP）・Feature Store・ML Metadata / Experiments / TensorBoard・AutoML 表形式・Workbench・Colab Enterprise・Agent Platform SDK for Python）',
    'gcp-ai-apis': 'AI API（Speech-to-Text・Text-to-Speech・Cloud Translation・Natural Language・Cloud Vision（OCR・Product Search）・Video Intelligence・Document AI・Vertex AI Vision（現 Agent Platform Vision）・AI Commerce Search（旧 Retail Search、Retail API）・Talent Solution（Cloud Job Discovery））',
    'gcp-dialogflow': 'Dialogflow CX / ES（Conversational Agents の flows / pages / intents・playbooks・fulfillment / webhook・integrations / 音声・テストとセキュリティ）・Agent Assist（生成 AI 機能・会話データ・UI modules）',
    'gcp-media-apis': 'メディア API（Transcoder API・Live Stream API・Video Stitcher API）',
    'gcp-sdp-fraud-defense': 'Sensitive Data Protection（旧 Cloud DLP: inspection・infoTypes・de-identification・job triggers・discovery / data profiles・risk analysis）と Fraud Defense（旧 reCAPTCHA Enterprise: keys・assessments・account defender / WAF）',
    'gcp-security-compliance': 'Security Command Center（脅威検出・Security Health Analytics・Web Security Scanner・Security posture）・Model Armor・AI Protection・Assured Workloads・Access Approval / Access Transparency / Key Access Justifications・Audit Manager・Compliance Manager・Sovereign Controls by Partners',
}
DATE = {'gcp-bigquery': '2026-11-19', 'gcp-knowledge-catalog': '2026-11-19', 'gcp-databases-relational': '2026-11-16', 'gcp-databases-nosql': '2026-11-16', 'gcp-gke': '2026-11-16', 'gcp-compute': '2026-11-17', 'gcp-networking': '2026-11-17', 'gcp-load-balancing': '2026-11-17', 'gcp-security': '2026-11-18', 'gcp-security-compliance': '2026-11-18', 'gcp-observability': '2026-11-18', 'gcp-messaging-workflows': '2026-11-18', 'gcp-integration': '2026-11-18', 'gcp-devops': '2026-11-19', 'gcp-iac': '2026-11-19', 'gcp-data-pipelines': '2026-11-28', 'gcp-agent-platform-ml': '2026-11-28', 'gcp-ai-apis': '2026-11-28', 'gcp-dialogflow': '2026-11-28', 'gcp-media-apis': '2026-11-28', 'gcp-sdp-fraud-defense': '2026-11-28', 'gcp-sap': '2026-11-30', 'gcp-sap-apps': '2026-11-30'}.get(skill, '2026-11-15')
cnt = collections.Counter()
for f in ent['files']:
    if f == 'SKILL.md': continue
    p = f.split('/')
    key = p[1] if p[0] == 'references' else p[0]
    if not f.endswith('README.md'): cnt[key] += 1
lines = []
if 'SKILL.md' in ent['files']:
    extra = '・SQL リファレンスの機械変換カテゴリ（`googlesql-syntax/` `googlesql-functions/` `bigqueryml-sql/` `graph-gql/` `information-schema/` `legacy-sql/` `bq-cli/` `dataform-cli/`）' if skill == 'gcp-bigquery' else ''
    if skill in SAP:
        lines.append('- `SKILL.md`（部分版。未投入の手書きカテゴリは後続 PR で投入し、最後の PR で完全版に置き換える。本スキルは手書きのみで機械生成カテゴリを持たない）')
    else:
        lines.append(f'- `SKILL.md`（部分版。機械生成カテゴリ `references/gcloud/` `iam/` `rest/` `rest-schemas/`{extra}と未投入の手書きカテゴリは後続 PR で投入し、最後の PR で完全版に置き換える）')
for k in cnt:
    where = k if k in ('samples', 'scripts') else f'references/{k}'
    lines.append(f'- `{where}/`（{cnt[k]} ページ）')
body = f"""## Summary

新スキル `{skill}`（Google Cloud の {DESC[skill]}）の第 {idx} 部（{idx}/{N}）。公式ガイド由来の手書きリファレンス。

{chr(10).join(lines)}

カテゴリは PR をまたがないよう分割しているため、各カテゴリの README 索引と `## Related` のリンクは本 PR 単体で閉じる。SKILL.md から未投入カテゴリへの導線は、分割 PR で順次投入される。

## 方針

- 出典: docs.cloud.google.com の Markdown twin（取得 {DATE}、CC BY 4.0 / コード例 Apache 2.0）。gcloud のフラグは同梱の Google Cloud CLI 593.0.0 の help で照合{'（`bq` のフラグは同梱の bq の help で照合）' if skill == 'gcp-bigquery' else ''}
- 公式のコード例は verbatim。誤り・危険な例はコード側を直し、フェンス直前に `Adapted (not in the official docs): …`、`## Notes` に `Corrected from the official docs:` を置く
- 公式ページ同士の食い違いは本文を書き換えず `Source inconsistency:` を Notes に記す
- 公開アクセス・破壊的操作・元に戻せない操作には Notes に警告を置く

## Test plan

- [x] `npx -y markdownlint-cli2` 0 件
- [x] ページ構造検査（H2 の順序・`source:`・Adapted 行と Notes の対応・相対リンク・README 索引と実ファイルの一致）0 件
- [x] 公式例の事前点検（読み取り専用の点検 → 修正）と、構文検査（`bash -n`・Python / Node.js・YAML / JSON）
- [x] 網羅照合（gcloud コマンド・REST method id・IAM role の欠落 0、完成形で実施）
- [x] 受入確認の質問セット 5 問（完成形で回答し、採点基準を全て満たす）

🤖 Generated with [Claude Code](https://claude.com/claude-code)
"""
if skill == 'gcp-iac':
    body = body.replace("- [x] 公式例の事前点検（読み取り専用の点検 → 修正）と、構文検査（`bash -n`・Python / Node.js・YAML / JSON）\n",
        "- [x] 公式例の監査と事前点検（3 群ずつの監査 → 修正、点検 → 修正）。手書きページの gcloud 例を認証情報なしの gcloud 593.0.0 で解析検査\n"
        "- [x] 構文検査: bash フェンス 381 件を `bash -n`、JSON / YAML フェンス 80 件をパーサーで検査（0 件）。HCL・Rego は実行環境が無く目視のみ\n"
        "- [x] コードフェンスの出所照合（公式ページ・gcloud help・Discovery と機械照合し、一致しないフェンスは全て直前に Adapted 行あり）\n")
    body = body.replace("- [x] 受入確認の質問セット 5 問（完成形で回答し、採点基準を全て満たす）\n", "")
if skill in ('gcp-networking', 'gcp-load-balancing'):
    body = body.replace("- [x] 公式例の事前点検（読み取り専用の点検 → 修正）と、構文検査（`bash -n`・Python / Node.js・YAML / JSON）\n",
        "- [x] 公式例の監査（2 スキル 30 カテゴリを 8 群に分けた読み取り専用監査 → 修正）と、手書きページの gcloud 例を認証情報なしの gcloud 593.0.0 で解析検査\n"
        "- [x] コードフェンスの出所照合（公式ページ・gcloud help・Discovery と機械照合し、一致しないフェンスは全て直前に Adapted 行あり）\n")
    body = body.replace("- [x] 受入確認の質問セット 5 問（完成形で回答し、採点基準を全て満たす）\n", "")
    if skill == 'gcp-load-balancing':
        body = body.replace("- [x] 網羅照合（gcloud コマンド・REST method id・IAM role の欠落 0、完成形で実施）\n", "")
        body = body.replace("機械生成カテゴリ `references/gcloud/` `iam/` `rest/` `rest-schemas/` と未投入の手書きカテゴリ", "未投入のカテゴリ")
if skill == 'gcp-databases-nosql':
    body = body.replace("- [x] 公式例の事前点検（読み取り専用の点検 → 修正）と、構文検査（`bash -n`・Python / Node.js・YAML / JSON）\n",
        "- [x] 公式例の監査（カテゴリ群ごとに点検 → 修正）と、手書きページの全 gcloud 例を認証情報なしの gcloud 593.0.0 で解析検査（プレースホルダーは仮の値に置き換え、意図的に原文のまま残した 1 件を除き認証の手前まで到達）\n")
    body = body.replace("- [x] 受入確認の質問セット 5 問（完成形で回答し、採点基準を全て満たす）\n", "")
if skill == 'gcp-gke':
    body = body.replace("- [x] 公式例の事前点検（読み取り専用の点検 → 修正）と、構文検査（`bash -n`・Python / Node.js・YAML / JSON）\n",
        "- [x] 公式例の監査（カテゴリ群ごとに 5 本の読み取り専用監査 → 修正）と、手書きページの gcloud 例を認証情報なしの gcloud 593.0.0 で解析検査\n")
    body = body.replace("- [x] 受入確認の質問セット 5 問（完成形で回答し、採点基準を全て満たす）\n",
        "- [x] 受入確認の質問セット 5 問（完成形だけで回答し、必須要素 44/45。残る 1 件は回答者の読み違いで、スキルの記述は正しいことを確認）\n")
if skill == 'gcp-compute':
    body = body.replace("- [x] 公式例の事前点検（読み取り専用の点検 → 修正）と、構文検査（`bash -n`・Python / Node.js・YAML / JSON）\n",
        "- [x] 公式例の監査（カテゴリ群ごとに 6 本の読み取り専用監査 → 修正）と事前点検（2 班 50 件 → 修正）、手書きページの gcloud 例を認証情報なしの gcloud 593.0.0 で解析検査、`bash -n`・JSON・YAML の構文検査\n- [x] 公式例と一字一句一致しないフェンス 39 件は全てフェンス直前に Adapted 行があることを機械照合\n")
    body = body.replace("- [x] 受入確認の質問セット 5 問（完成形で回答し、採点基準を全て満たす）\n",
        "- [x] 受入確認の質問セット 5 問（完成形だけで回答し、必須要素 49/49）\n")
if skill == 'gcp-messaging-workflows':
    body = body.replace("- [x] 公式例の事前点検（読み取り専用の点検 → 修正）と、構文検査（`bash -n`・Python / Node.js・YAML / JSON）\n",
        "- [x] 公式例の監査（22 カテゴリを 9 群に分けた監査 → 修正）と、手書きページの gcloud 例を認証情報なしの gcloud 593.0.0 で解析検査（プレースホルダー由来の失敗は仮の値で再確認）、JSON / YAML フェンスの構文検査\n"
        "- [x] コードフェンスの出所照合（公式ページ・gcloud help と機械照合し、どこにも一致しないフェンスは全て直前に Adapted 行あり）\n"
        "- [x] `source:` と Notes のアンカー付き URL を公式ページの HTML の `id` と照合\n")
    body = body.replace("- [x] 受入確認の質問セット 5 問（完成形で回答し、採点基準を全て満たす）\n", "")
if skill == 'gcp-integration':
    body = body.replace("- [x] 公式例の事前点検（読み取り専用の点検 → 修正）と、構文検査（`bash -n`・Python / Node.js・YAML / JSON）\n",
        "- [x] 公式例の監査（3 カテゴリをそれぞれ監査 → 修正）と、手書きページの gcloud 例を認証情報なしの gcloud 593.0.0 で解析検査、JSON / YAML フェンスの構文検査、REST のパス・フィールド・列挙値を Discovery document と照合\n"
        "- [x] コードフェンスの出所照合（公式ページ・gcloud help と機械照合し、どこにも一致しないフェンスは全て直前に Adapted 行あり）\n"
        "- [x] `source:` と Notes のアンカー付き URL を公式ページの HTML の `id` と照合\n")
    body = body.replace("- [x] 受入確認の質問セット 5 問（完成形で回答し、採点基準を全て満たす）\n", "")
if skill == 'gcp-data-pipelines':
    # 2026-11-28 の PR 前検査で実際に走らせた検査だけを書く（受入確認の質問セットは未実施）
    body = body.replace("- [x] ページ構造検査（H2 の順序・`source:`・Adapted 行と Notes の対応・相対リンク・README 索引と実ファイルの一致）0 件\n",
        "- [x] ページ構造検査（frontmatter・`source:`・フェンスの有無・ルート外リンク、H1 / H2 の順序・Adapted 行のあるページに Notes の Corrected / Adapted 行があること・README 索引と実ファイルの一致）0 件、相対リンクとアンカーの到達確認 1,263 件で切れ 0（完成形で実施）\n")
    body = body.replace("- [x] 公式例の事前点検（読み取り専用の点検 → 修正）と、構文検査（`bash -n`・Python / Node.js・YAML / JSON）\n",
        "- [x] コードフェンスの出所照合（手書き 21 カテゴリのフェンス 815 件を公式 twin・gcloud 593.0.0 の help と機械照合。一致しないフェンスは全て直前に Adapted 行あり（79 件）。引用ブロック内の 2 件は照合器が `> ` を外さないための誤検出で、本文との一致を目視で確認）\n"
        "- [x] JSON / YAML フェンス 90 件をパーサーで構文検査（0 件）\n"
        "- [x] 手書きページの gcloud 例 328 件を認証情報なしの gcloud 593.0.0 のパーサーだけで検査（実行・API 送信なし）。OK 289・SKIP 3、ERR 36 はすべてプレースホルダーの値の型（choice・整数・`gs://`・日時・dict・版の書式）、ローカルファイルの不在、プロセス置換（Notes に記載）\n")
    body = body.replace("- [x] 受入確認の質問セット 5 問（完成形で回答し、採点基準を全て満たす）\n", "")
if skill == 'gcp-agent-platform-ml':
    # 2026-11-28 の監査 A〜E 後の検証と PR 前検査で実際に走らせた検査だけを書く（受入確認の質問セットは未実施）
    body = body.replace("- [x] ページ構造検査（H2 の順序・`source:`・Adapted 行と Notes の対応・相対リンク・README 索引と実ファイルの一致）0 件\n",
        "- [x] ページ構造検査（frontmatter・`source:`・フェンスの有無・ルート外リンク、H1 / H2 の順序・Adapted 行のあるページに Notes の Corrected / Adapted 行があること・README 索引と実ファイルの一致）0 件、相対リンクとアンカーの到達確認 613 件で切れ 0（完成形で実施）\n")
    body = body.replace("- [x] 公式例の事前点検（読み取り専用の点検 → 修正）と、構文検査（`bash -n`・Python / Node.js・YAML / JSON）\n",
        "- [x] コードフェンスの出所照合（手書き 15 カテゴリのフェンス 420 件を公式 twin・gcloud 593.0.0 の help と機械照合。一致しないフェンスは全て直前に Adapted 行あり（59 件）。引用ブロック内の 1 件は照合器が `> ` を外さないための誤検出で、本文との一致を目視で確認）\n"
        "- [x] JSON / YAML フェンス 42 件をパーサーで構文検査（0 件）\n"
        "- [x] 手書きページの gcloud 例 91 件を認証情報なしの gcloud 593.0.0 のパーサーだけで検査（実行・API 送信なし）。OK 64・SKIP 9（auth / init / config / components）、ERR 18 はすべてプレースホルダーの値の型（`REPLICA_COUNT` 等の整数・choice・dict・期間の書式）\n")
    body = body.replace("- [x] 受入確認の質問セット 5 問（完成形で回答し、採点基準を全て満たす）\n", "")
if skill in ('gcp-ai-apis', 'gcp-dialogflow', 'gcp-media-apis', 'gcp-sdp-fraud-defense'):
    # 2026-11-28 の監査（24 群）・スイープ・PR 前検査で実際に走らせた検査だけを書く（受入確認の質問セットは未実施）
    _t = {'gcp-ai-apis': {'cats': 20, 'fences': 452, 'adapted': 72, 'miss': '', 'fv': 106, 'pc': '23 件', 'pcd': 'OK 17・SKIP 6（auth / init）', 'links': '相対リンクとアンカーの到達確認 1,354 件で、手書きページの切れ 0（完成形では機械生成の `rest/videointelligence` から `rest-schemas` へのアンカー 5 件が切れる。分割 PR の REST ページはこのリンクを持たないため現れず、最終 PR までに生成器を直す）'}, 'gcp-dialogflow': {'cats': 11, 'fences': 332, 'adapted': 30, 'miss': '。引用ブロック内の 1 件は照合器が `> ` を外さないための誤検出で、本文との一致を目視で確認', 'fv': 78, 'pc': '15 件', 'pcd': 'OK 15', 'links': '相対リンクとアンカーの到達確認 1,490 件で切れ 0'}, 'gcp-media-apis': {'cats': 10, 'fences': 222, 'adapted': 10, 'miss': '', 'fv': 26, 'pc': '26 件', 'pcd': 'OK 18・SKIP 8（auth / init / config）', 'links': '相対リンクとアンカーの到達確認 221 件で切れ 0'}, 'gcp-sdp-fraud-defense': {'cats': 14, 'fences': 278, 'adapted': 27, 'miss': '', 'fv': 52, 'pc': '25 件', 'pcd': 'OK 13・SKIP 1（config）、ERR 11 はプレースホルダーの値（`--integration-type=INTEGRATION_TYPE` の choice 7 件、`gcloud RESOURCE_TYPE` 2 件、シェル変数 `$project_id` 1 件）と、行末のパイプを照合器が分けられない 1 件', 'links': '相対リンクとアンカーの到達確認 430 件で切れ 0'}}[skill]
    body = body.replace("- [x] ページ構造検査（H2 の順序・`source:`・Adapted 行と Notes の対応・相対リンク・README 索引と実ファイルの一致）0 件\n",
        "- [x] ページ構造検査（frontmatter・`source:`・フェンスの有無・ルート外リンク、H1 / H2 の順序・Adapted 行のあるページに Notes の Corrected / Adapted 行があること・README 索引と実ファイルの一致）0 件、" + _t['links'] + "（完成形で実施）\n")
    body = body.replace("- [x] 公式例の事前点検（読み取り専用の点検 → 修正）と、構文検査（`bash -n`・Python / Node.js・YAML / JSON）\n",
        f"- [x] コードフェンスの出所照合（手書き {_t['cats']} カテゴリのフェンス {_t['fences']} 件を公式 twin・gcloud 593.0.0 の help と機械照合。一致しないフェンスは全て直前に Adapted 行あり（{_t['adapted']} 件）{_t['miss']}）\n"
        f"- [x] JSON / YAML フェンス {_t['fv']} 件をパーサーで構文検査（0 件）\n"
        f"- [x] 手書きページの gcloud 例 {_t['pc']}を認証情報なしの gcloud 593.0.0 のパーサーだけで検査（実行・API 送信なし）。{_t['pcd']}\n")
    body = body.replace("- [x] 受入確認の質問セット 5 問（完成形で回答し、採点基準を全て満たす）\n", "")
if skill == 'gcp-bigquery':
    body = body.replace("- [x] 受入確認の質問セット 5 問（完成形で回答し、採点基準を全て満たす）\n",
        "- [x] 受入確認の質問セット 5 問（完成形だけで回答し、必須要素 60/60。Q2 はスケジュールクエリの権限の記述を補ったあと新しい回答者で再回答）\n")
if skill == 'gcp-knowledge-catalog':
    body = body.replace("- [x] 受入確認の質問セット 5 問（完成形で回答し、採点基準を全て満たす）\n",
        "- [x] 受入確認の質問セット 5 問（完成形だけで回答し、必須要素 55/55）\n")
if skill in SAP:
    import re as _re
    tp = """## Test plan

- [x] `npx -y markdownlint-cli2` 0 件（`_/` 配下の原本を scratchpad にコピーして実施）
- [x] ページ構造・fence の機械検査 0 件（全 fence が twin と verbatim 一致、gcloud help 593.0.0 からの借用は help と一致、それ以外は直前に `Adapted (not in the official docs)` 行。H2 の順序・`source:`・250 行上限・README 索引と実ファイルの一致）
- [x] gcloud コマンドとフラグを help 593.0.0 と照合（不明・非推奨フラグ 0）
- [x] 読み取り専用の事前点検（手順の欠落・分割ページ間の名前の食い違い・SLES / RHEL と BTP / on-premises の統合・版や OS の条件・安全性・古い記述）→ 指摘の修正 → 再検査
- [x] 秘密情報パターンの検査（件数のみ。該当はコード上の変数名・sudoers の NOPASSWD・Secret Manager のシークレット名・公式例の仮パスワードで、実値なし）

🤖 Generated with [Claude Code](https://claude.com/claude-code)
"""
    body = _re.sub(r'## Test plan\n.*\Z', tp, body, flags=_re.S)
    body = body.replace('- 出典: docs.cloud.google.com の Markdown twin', '- 出典: docs.cloud.google.com の Markdown twin（SAP のガイド。SAP Note は番号とリンクのみで内容は要約しない）')
    body = body.replace('- 公開アクセス・破壊的操作・元に戻せない操作には Notes に警告を置く', '- 公開アクセス・破壊的操作・元に戻せない操作には Notes に警告を置く（本番 SAP システム・クラスタを変更するコマンドは非本番での検証を案内）\n- SLES / RHEL の対ページは 1 組に統合し、OS ごとに異なるコマンドは `### SLES` / `### RHEL` に分け、OS の差は Notes の表にまとめる。BTP / on-premises の ABAP SDK ページも同様に統合し、版の条件を本文に置く\n- twin がプロンプト（`#` root / `$` ユーザー / `>` `<sid>adm`）付きで書くコマンドは本文を変えず `console` の fence にする\n- Deployment Manager の手順は収録せず、終了の告知と gcp-iac への案内のみ')
open(out, 'w').write(body)
print(out)
