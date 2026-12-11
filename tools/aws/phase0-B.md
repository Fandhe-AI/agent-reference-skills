# AWS Phase 0 — part B の結果（2026-12-01）

API モデル・Service Authorization Reference（SAR）・機械生成の可否・サービス → スキルの割り当て・検査スクリプト・GCP 実績からの見積もり。
数値はすべて下記のコマンド出力から転記した（`A=$R/_/tools/aws`、`S=<scratchpad>/aws`）。part A の項目（docs の llms.txt / twin・SDK 出典・導入確認・境界スキル）は扱わない。

## 1. API モデル（0-5）

- 出典: `https://github.com/aws/api-models-aws`（`git clone --depth 1` → `$S/api-models-aws`、`du -sh` で 192M）
- pin: commit `5f67801665323ce243c208079783ed895324e99a`（2026-11-30T06:18:54Z）
- 形式: Smithy 2.0 JSON AST。`models/<id>/service/<version>/<id>-<version>.json` に 1 ファイル 1 サービス
- operation の定義: サービスの `operations` と、`resources` を再帰的にたどった `operations` / `collectionOperations` / lifecycle（create / put / read / update / delete / list）で到達できるもの。全 operation 形状 20,434 件のうち到達不能は healthlake の 5 件のみ（`$A/tools/doc_stats.py` の出力 `'operation_shapes': 20434, ... 'reachable_ops': 20429` と `unreachable operation shapes by model {'healthlake': 5}`）

```text
$ python3 -I $A/tools/models.py $S/api-models-aws $S/pip/bc/botocore/data $A/services.tsv $A/cli_commands_v2.txt
services 452 operations 20429 no-cli 3
```

- サービスあたりの operation 数（`estimate.py` の出力）: `[AWS] ops per service: min 1 median 29 max 861; top5 [('ec2', 861), ('sagemaker', 453), ('connect', 405), ('quicksight', 327), ('glue', 318)]`。`resources` を持つサービスは 136 件（`services with resources 136`）
- `$A/services.tsv` の列: `id sdkId title ops shapes cli arnNamespace endpointPrefix sigv4 cfnName version file`（452 行）。IAM prefix は `$A/iam_prefix.tsv`（3 章）
- CLI 名前空間: botocore のディレクトリ名（`serviceId == sdkId` で対応付け）に awscli のリネーム（`s3→s3api`・`codedeploy→deploy`・`config→configservice`）と CLI v2 だけのリネーム `eventbridgev2→eventsv2`（CLI v2 リファレンスで確認）を適用した。CLI v2 リファレンスの索引（AWS CLI 2.42.7、トップレベル 461 件、`$A/cli_commands_v2.txt`）で全件を検証した:

```text
$ python3 -I $A/tools/cli_all.py $S/api-models-aws $S/b/cli/svc $A/cli_compare.tsv
{'ns_model': 449, 'model_cmds': 20332, 'ref': 20190, 'ref_only': 197, 'model_only': 290, 'ns_with_ref_only': 101, 'ns_no_model': 12} of which wait 85
```

  - CLI を持たないモデル 3 件: `cloudwatch-events`（eventbridge と同じ旧名モデル）・`sagemaker-runtime-http2`・`transcribe-streaming`
  - model-only 290 件のうち 288 件はモデルで `smithy.api#deprecated` の operation（aws-cli v2 の `clidriver.py` が deprecated を `_UNDOCUMENTED` にするため、呼べるがリファレンスに載らない。例: lambda `invoke-async`）。残る 2 件（`rds modify-option-group`・`signin create-o-auth2-token-with-token-exchange`）は未調査
  - 生成ページでは deprecated の CLI コマンドに「deprecated; callable but not listed in the CLI reference」を付けた
  - boto3 のメソッド名（`xform_name` を botocore 1.44.15 の `_xform_cache` ごと再実装）は SAR の SDK メソッド名と全件一致した:

```text
$ python3 -I $A/tools/xform_check.py ...
match 20339 mismatch 0
```

## 2. 機械生成の可否（最重要）

**判定: 可能。operation 表（Request / Response のメンバー・型・必須・制約・説明、Errors、入れ子の型は別ページの表、ページネーション、冪等性、CLI コマンド名、boto3 メソッド名、IAM action）はモデル（+ SAR JSON）だけから生成できる。全 452 サービスの生成は 23 秒（`exit=0 elapsed=23s services=452`）、リポジトリ設定の markdownlint は 3,428 ファイル中 5 件（MD037、errata 扱い）。**

試作: `$A/tools/gen_ops.py`（`page` / `measure`）。sqs（小）・dynamodb / s3（大）を生成した。

```text
$ python3 -I gen_ops.py page $S/api-models-aws $A/data/sar $S/gen-sample/skills/aws-app-integration sqs   # 他 2 件も同様
s3: ops=115 shapes=269 files=14 lines=6719 bytes=1113303
dynamodb: ops=62 shapes=217 files=9 lines=4573 bytes=472643
sqs: ops=23 shapes=42 files=4 lines=1071 bytes=133409
```

ページ構成（GCP の REST ページの先例に合わせた）: `references/api/<id>/README.md`（operation 索引）・`operations-N.md`・`shapes-N.md`（1 ファイル 450 行上限）。H2 は `## Signature / Usage` → `## Options / Props` → `## Notes` → `## Related`。fence は (1) モデルの `smithy.api#examples` の JSON（公式の例）、無ければ (2) モデルの protocol と HTTP バインディングから組んだ要求行を「Generated example (not in the official docs)」と明記して置く（awsJson は `X-Amz-Target`、awsQuery / ec2Query は `Action=…&Version=…` の form body、REST は `smithy.api#http` の method と URI、Smithy RPC v2 CBOR だけのモデル 5 件は `POST /service/<Service>/operation/<Op>` と `Smithy-Protocol: rpc-v2-cbor`）。全 operation ページ 1,446 件で fence の無いページは 0（`pages without fence: 0 of 1446`。rpcv2Cbor の分岐を足す前は eventbridgev2 の 2 ページに fence が無かった）。Notes の `- Source:` はモデルファイルの GitHub URL（pin SHA・取得日付き）。

抜粋（`$S/gen-sample/skills/aws-app-integration/references/api/sqs/operations-1.md`）:

````markdown
Generated example (not in the official docs): the request line of `AddPermission`, built from the model's protocol and HTTP binding.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonSQS.AddPermission
```
...
### `DeleteMessage`

- Deletes the specified message from the specified queue. To select the message to delete, use the `ReceiptHandle` of the message (not the `MessageId` which you receive when you send the message). ...
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.DeleteMessage`
- CLI: `aws sqs delete-message`
- boto3: `delete_message`
- IAM actions: `sqs:DeleteMessage`

Request (`DeleteMessageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the Amazon SQS queue from which messages are deleted. Queue URLs and names are case-sensitive. |
| `ReceiptHandle` | string | yes |  | The receipt handle associated with the message to delete. |

Response: none

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidIdFormat`](shapes-1.md#invalididformat), ...
````

REST 系（s3 `GetObject`）では `In` 列に `uri` / `query response-cache-control` / `header If-Match` が出る（`smithy.api#httpLabel` / `httpQuery` / `httpHeader`）。

全件の測定（全 452 サービス、OUT を含む）:

```text
$ python3 -I gen_ops.py measure $S/api-models-aws $A/data/sar .../measure_full.tsv
measure_full ops=20429 shapes=46130 files=2957 lines=1190665 bytes=89631476      # awk で TSV を合計
$ python3 -I gen_ops.py measure ... --first-sentence      # 説明を最初の 1 文に切る縮退案
measure_short ops=20429 shapes=46130 files=2957 lines=1190665 bytes=66125998
```

対象内（割り当てが OUT 以外）の内訳は 6 章の表。operation ページ + README 455,698 行 / 42.2MB、shapes ページ 450,365 行 / 27.7MB。

全件生成 + lint（`$S/gen-all`、リポジトリの `.markdownlint.jsonc` を複写）:

```text
$ npx -y markdownlint-cli2 "skills/aws-all/**/*.md"      # 1 回目
Summary: 405 issues in 26 files      (MD055 389 / MD010 6 / MD037 5 / MD052 4 / MD046 1)
$ ...（pattern の制御文字と "][" をエスケープして再生成）
Summary: 5 issues in 3 files         (MD037 5: database-migration-service / kendra / ssm の説明文中の ** と _)
$ ...（fence を http 要求行にし rpcv2Cbor を足して全 452 件を再生成した後、$A/lint-gen-all.txt）
Linting: 3428 files
Summary: 5 issues in 3 files
```

ドキュメント文字列の癖（件数は `$A/tools/doc_stats.py` の出力 `$A/doc_stats.txt`）:

| 癖 | 規模（全モデルの集計） | 対処 |
|---|---|---|
| `smithy.api#documentation` が HTML | 文書 67,284 件中、HTML タグを含むもの 60,625 件 | `HTMLParser` で Markdown 化（段落・リスト・`<code>`・`<a>`）。コードスパン内の余白を詰める |
| `@required` | メンバー 303,580 件中 71,717 件 | Required 列 yes / no。`smithy.api#default` は Constraints 列 |
| deprecated | メンバー 380 件・到達可能 operation 289 件 | 説明の先頭に Deprecated。CLI はリファレンス非掲載を明記 |
| examples | 到達可能 operation 2,718 件（13%）のみ | 例があるページは JSON fence、無いページは Generated 明記の要求行 |
| pattern 内の制御文字（JSON の `\t` `\n` をデコードした実文字） | pattern 13 件。これが表を壊し MD055 389 件・MD010 6 件を出した | エスケープ表記に戻す（修正済み） |
| 説明中の `_1`・`500 * 2`・`[:port][/path]` | MD037 / MD052 | コードスパン外の `_` `*` `][` をエスケープ（修正済み）。残り 5 件は GCP の REST_ERRATA 相当で個別に直す |
| 長い説明（s3 は 1,113,303 B / 6,719 行 = 165.7 B/行） | s3 は 6,719 行で 1.1MB | **PR は 340KB の方が先に効く**（s3 では 340,000 / 165.7 = 2,052 行で上限）。6 章の PR 数は bytes 側で数えた |
| README の説明を 120 字で切るとリンクの途中で切れる | sqs 等 | `check_skills.py` のリンク検査で検出 → 最初の 1 文・リンクはテキスト化してから切るよう修正 |

## 3. IAM action（Service Authorization Reference）

- **機械可読の出典がある**: `https://servicereference.us-east-1.amazonaws.com/`（サービス一覧 JSON、470 件）→ 各 `https://servicereference.us-east-1.amazonaws.com/v1/<prefix>/<prefix>.json`。docs の「Programmatic access to service reference information」（SAR の llms.txt に掲載）で案内されている。保存先 `$A/data/sar/*.json`（470 件・18MB）、`$A/sar_root.json`
- 形式: JSON（`Version` v1.5）。`Actions`（Name・`Annotations.Properties` の IsList / IsPermissionManagement / IsTaggingOnly / IsWrite・Resources・ActionConditionKeys・SupportedBy）、`Resources`（Name・ARNFormats・ConditionKeys）、`ConditionKeys`（Name・Types）、`Operations`（Name・AuthorizedActions・SDK の boto3 メソッド）。**説明文が無い**（action / condition key の Description）。Dependent actions は JSON・HTML・md のどれにも無い
- 説明文は Markdown twin: `https://docs.aws.amazon.com/service-authorization/latest/reference/full.md`（`ls -la` で 20299008 バイト、`$A/data/sar_full.md`）と `list_<prefix>.md`（llms.txt に 485 件。470 prefix のうち 465 prefix が持つ。apigateway 2・aws-marketplace 11・ses 4 等は 1 prefix が複数ページ）。正規 URL は `list_<prefix>.html`（旧 `list_amazonsqs.html` は `list_sqs.html` へ 301）
- 取得のレート: SAR JSON は並列 1 で 20 件・2 で 40 件・4 で 80 件・8 で 330 件がすべて 200（`$A/ratelimit-sar.tsv` を awk で集計: `1 200 20` / `2 200 40` / `4 200 80` / `8 200 330`）。CLI リファレンス 461 ページも同じ段階で 429 / 503 なし（`$A/ratelimit-cli.tsv`、`safe parallelism (no 429/503/conn error): 8`）。いずれも「試した最大 8 並列で誤りなし」であって上限ではない
- JSON と md の突合（名前集合）:

```text
$ python3 -I $A/tools/sar_md.py compare $A/data/sar_full.md $A/data/sar
md prefixes 465 {'actions_json': 23413, 'actions_md': 23222, 'resources_json': 2454, 'resources_md': 2441, 'condkeys_json': 2678, 'condkeys_md': 2671, 'operations_json': 19019, 'operations_md': 18844, 'actions_no_desc': 0, ... 'json_only_prefix': 5, ...}
$ python3 -I $A/tools/access_check.py $A/data/sar_full.md $A/data/sar
{'match': 23222, 'json_only': 253}
```

  - md の名前は JSON の部分集合（md にだけある名前は 0）。JSON にだけある action は 253 件（docs 未追従）、prefix は 5 件（aws-catalog / backup-external / credentialbroker / elasticfilesystem-endpoint / s3files-endpoint）
  - Access level は JSON の annotations から導出でき、md の 23,222 件と全件一致した
- 出典の分担（決定案）: 名前・ARN 形式・condition key の型・operation → action の対応は JSON、説明文は md。md に無い action は説明 `—`
- operation → IAM action の対応: `{'mapped': 19517, 'entry_without_actions': 750, 'no_entry': 162} total 20429`（95.5%）
- 試作: `$A/tools/gen_iam.py`（`references/iam-actions/<prefix>.md` + README）

```text
$ python3 -I gen_iam.py page $A/data/sar $A/data/sar_full.md $A/data/sar_llms.txt <skill root> sqs dynamodb s3
sqs actions 20 lines 93 bytes 5648
dynamodb actions 85 lines 228 bytes 23881
s3 actions 183 lines 516 bytes 79231
$ python3 -I gen_iam.py measure ...
measured 470 prefixes; llms.txt pages 485 prefixes with page 465
（全 470 prefix 合計: actions 23,475・71,654 行・6.5MB）
```

  fence は SAR 自身の ARN 形式を text で置く（`queue: arn:${Partition}:sqs:${Region}:${Account}:${QueueName}`）。計画の「iam-actions は IAM docs のポリシー例を Snippet taken from で借用」案より、出典そのもののデータで済む。

## 4. 割り当て（0-5）

`$A/tools/service_map.py`（データのみ。`M` = モデル ID 452 件、`S` = モデルに対応付かない SAR prefix 110 件、`P_OWNER` = 複数モデルが共有する prefix の担当、`Q` = 要確認、`L` = 縮退候補）。検査は `$A/tools/check_assign.py`（`check_operations.py maps` から呼ぶ）。

```text
$ python3 -I check_operations.py maps $A/services.tsv $A/iam_prefix.tsv $A/data/sar
models 452 assigned 452 orphans 0 [] extra 0 []
RESOLVED appconfig ['OUT', 'aws-governance-ops'] -> aws-governance-ops
RESOLVED rds ['aws-databases-other', 'aws-rds-aurora'] -> aws-rds-aurora
sar prefixes 470 owned 470 orphans 0 [] conflicts 0 in S and via model 0 [] S not in SAR 0 []
operations in-scope 15504 OUT 4925 total 20429 | services in-scope 339 OUT 113
legacy (L) ops 626 services 19
needs confirmation (Q) entries 76
exit=0
$ python3 -c "import service_map as m; print('Q', len(m.Q), 'new-service entries', sum(v.startswith('新サービス') for v in m.Q.values()))"
Q 76 new-service entries 36
$ python3 -I -c "...; m.a('aws-s3','sqs')"      # 重複の検出
AssertionError: ('sqs', 'aws-app-integration', 'aws-s3')
```

- IAM prefix の対応付け（`iam_prefix.py`）: `methods {'sdk': 445, 'none': 4, 'sigv4': 3} sar prefixes 470 unmatched sar prefixes 110`。`rds:` は docdb / neptune と共有、`appconfig:` は appconfigcloudextension と共有のため `P_OWNER` で決めた
- 議論の余地があるもの（提案）:

| サービス | 提案 | 理由 |
|---|---|---|
| Aurora / Aurora DSQL（`rds` / `dsql`） | aws-rds-aurora | 計画どおり。DSQL は DynamoDB 系ではない |
| Step Functions（`sfn`） | aws-app-integration | 計画どおり |
| Organizations（`organizations`・`mpa`） | aws-governance-ops | SCP / RCP の文法・評価は aws-iam（距離線） |
| SageMaker（`sagemaker*` 12 モデル、うち `sagemaker` 453 ops） | aws-ml-services | 12 モデルで機械生成 12.1 PR（`[AWS] sagemaker* models 12: 36220 lines 2.6MB -> ... = 12.1 machine PRs`）。aws-ml-services（33.1 PR）の分割候補 |
| CloudFront Functions / Lambda@Edge | cloudfront は aws-networking。Lambda@Edge は aws-lambda のガイドのみ | Lambda@Edge 専用のモデルは無く、operation は lambda / cloudfront |
| ECR（`ecr` / `ecr-public`） | aws-containers | aws-eks から距離線 |
| Secrets Manager | aws-security | Parameter Store は `ssm` → aws-governance-ops |
| EventBridge Scheduler / Pipes | aws-app-integration | eventbridge と同居 |
| Bedrock AgentCore（control 175 + data 82 ops） | aws-bedrock | aws-bedrock を分割する場合の候補 |
| EC2 の VPC 系 operation | モデル上は `ec2`。aws-ec2-compute が持ち、aws-networking は VPC のガイドだけ | 1 サービス = 1 スキル。GCP の gcp-load-balancing が機械生成を持たず gcp-compute を参照した先例 |
| SES（`ses` / `sesv2` / `mailmanager` / `pinpoint-email`） | aws-app-integration | コンソール分類は Business Applications。開発用途が多い |
| DMS / DRS / EVS / Oracle Database@AWS | databases-other / storage-other / ec2-compute / databases-other | Migration として OUT も可 |
| Kinesis Video Streams・Deadline Cloud | OUT（Media） | aws-analytics に入れる案もある |
| Amazon Location Service（`location` / `geo-*`） | OUT | 計画に記載なし。GCP で Maps Platform を対象外にした先例 |
| Amazon Q Business（`qbusiness` / `qapps`） | aws-ml-services に仮置き | Business Apps として OUT も可 |
| 新サービス（documentation trait だけで判断） | lambda-core / lambda-microvms / lambda-web → aws-lambda、agent-registry 系・nova-act → aws-bedrock、continuum / securityagent / network-security-manager → aws-security、cloudwatchomni / aiops → aws-observability、devops-agent / uxc / abuse-signal / supportauthz → aws-governance-ops、apiportal → aws-apis-graphql、credentialbroker 系 / account-access 系 / signin / iam-toolbox → aws-iam、interconnect / elb-proxy / route53globalresolver → ネットワーク系、opensearchmemory → aws-analytics、appmonetization / rtbfabric / cloudextensions / appconfigcloudextension → OUT | 公式ガイドでの確認は未実施（`Q` に全件） |

- 縮退候補（`L`、19 サービス・626 ops・対象内の生成 14,873 行 / 1.1MB）: cloudwatch-events・elasticsearch-service・codestar-connections・waf / waf-regional（Classic）・Lex V1 2 件・inspector（Classic）・pinpoint-email・kinesis-analytics（v1）・machine-learning・cognito-sync・cloudhsm（Classic）・simpledbv2・auto-scaling-plans・data-pipeline・cloud9・codecommit・applicationcostprofiler。量が小さいので削る効果も小さい
- 出力: `$A/assign.tsv`（`kind name skill ops legacy confirm`。model 452 行 + prefix 470 行）

## 5. 検査スクリプト（0-8・0-9）

- `$A/tools/check_skills.py`（`check_gcp_skills.py` の AWS 版）: frontmatter 3 キー・`name` の規則とディレクトリ名一致・description 400 字・先頭 `AWS (Amazon Web Services) の`・禁止 lead word（計画の 19 語。prefix 直後の語も対象）・個別ページの `source: https://`・fence ≥ 1・H2 のテンプレート順・スキルルート外リンク・リンク切れ
- `$A/tools/check_operations.py`（`check_gcp_coverage.py` の AWS 版）: `maps`（割り当て）・`skill`（担当モデルの全 operation の `### \`Op\`` 見出しと担当 prefix の全 action の iam-actions 表の行）・`index`（`aws-services-index/references/services/<id>.md` が 452 件あるか）

試作 3 スキル（`$S/gen-sample/skills/`、aws-app-integration の SKILL.md に故意の誤り 4 種）での実行:

```text
$ python3 -I check_skills.py $G 'aws-*' --expect-prefix 'AWS (Amazon Web Services) の'
NG aws-app-integration: frontmatter キー ['description', 'model', 'name', 'user-invocable']
NG aws-app-integration: description の先頭が 'AWS (Amazon Web Services) の' でない
NG aws-app-integration: 禁止 lead word Queue
NG aws-app-integration/SKILL.md: ルート外リンク ../aws-s3/SKILL.md
skills checked: 3 pages: 29 findings: 4
exit=1
$ python3 -I check_operations.py skill $S/api-models-aws $A/data/sar $G aws-s3 --only s3,s3-object-lambda,s3express
aws-s3: operations 115 missing=0 [] | iam actions 237 missing=0 []
$ ... aws-dynamodb --only dynamodb
aws-dynamodb: operations 62 missing=0 [] | iam actions 85 missing=0 []
$ ... aws-app-integration --only sqs
aws-app-integration: operations 23 missing=0 [] | iam actions 20 missing=0 []
$ ... aws-dynamodb            # --only なし（dax を生成していない）
aws-dynamodb: operations 87 missing=23 ['dax:CreateCluster', ...] | iam actions 115 missing=30 ['dax:BatchGetItem', ...]
exit(no --only)=1
$ python3 -I check_operations.py index $A/services.tsv $G
index pages missing 452 of 452 [...]
exit=1
$ npx -y markdownlint-cli2 "skills/aws-*/**/*.md"      # 試作 3 スキル
Summary: 0 issues in 0 files
```

（初回の `check_skills.py` は README 索引の説明がリンクの途中で切れているのを「リンク切れ https:」として検出し、生成器を直した。）

モデル照合の対象外領域の一覧（取得 2026-12-01、`$A/tools/enum_nonmodel.py $S/b/enum`）:

| 領域 | 一覧の出典 | 件数 |
|---|---|---|
| CLI の手書きコマンド（モデルの無い名前空間） | CLI v2 リファレンス索引 `https://docs.aws.amazon.com/cli/latest/reference/` と各 `<ns>/index.html` | 12 名前空間: agent-toolkit 9・cli-dev 0・configure 11・ddb 2・history 2・importexport 6・login 0・logout 0・s3 9（cp / ls / mb / mv / presign / rb / rm / sync / website）・sdb 10・signup 0・update 0 |
| CLI の手書きコマンド（モデルのある名前空間の customization） | 同上を `cli_all.py` で全件突合 | ref_only 197 件 / 101 名前空間（うち `wait` 85。例: `cloudformation deploy` / `package`、`eks update-kubeconfig` / `get-token`、`ecr get-login-password`、`deploy push`、`emr create-cluster`、`dynamodb wizard`） |
| CloudFormation リソース型 | resource specification `https://d1uauaxba7bl26.cloudfront.net/latest/gzip/CloudFormationResourceSpecification.json`（gzip）と TemplateReference の llms.txt | spec 273.0.0: resource types 2,129・property types 10,726・名前空間 323。TemplateReference llms.txt: リンク 331・`AWS_<Service>` ページ 271 |
| CDK コンストラクト | npm `aws-cdk-lib` 2.278.0 の tarball 内 `.jsii.gz`（jsii アセンブリ） | types 23,390（interface 19,196 / class 3,541 / enum 653）、`Cfn*`（L1）14,447、Cfn 以外の class 1,560、サブモジュール 361 |
| SDK 共通機能 | AWS SDKs and Tools Reference Guide の llms.txt `https://docs.aws.amazon.com/sdkref/latest/guide/llms.txt` | ページ 48、`feature-*` 26（認証情報プロバイダー 7・リトライ・ページネーション・リージョン・エンドポイント・IMDS 等） |

注意: CFN spec 273.0.0 の 323 名前空間と TemplateReference の 271 ページは一致しない（spec は registry schema とは別系統の旧形式）。CFN の照合元を spec にするか schema（`CloudformationSchema.zip`）にするかは未確定（下の未解決事項）。

## 6. 見積もり（GCP 実績から）

GCP の実績（`python3 -I $A/tools/estimate.py $A $R/skills $S/gen-all/skills/aws-all/references/api`、出力 `$A/estimate.txt`）:

```text
$ gh pr list --repo Fandhe-AI/agent-reference-skills --state merged --search "gcp- in:title" --limit 1000 --json ...   → 726 件（#717〜#1483）
$ gh pr list ... --search "merged:>=2026-11-01" --json ...,files   → 942 件。skills/gcp-* を変更した 729 件と比べ、タイトル検索の取りこぼし 8 件（#1105 #1118 #1119 #1315 #1332 #1480 #1481 #1482）、タイトルだけ一致 5 件 → 和集合 734 件を使う
[GCP] merged PRs 734 {'mixed': 65, 'hand': 200, 'machine': 464, 'other': 5} span 2026-11-14 15:00 .. 2026-11-30 16:55 = 16.1 days -> 45.6 PRs/day
[GCP] hand: PRs 200 additions sum 638376 mean 3192 median 3708 max 4636
[GCP] machine: PRs 464 additions sum 1392863 mean 3002 median 3528 max 4706
[GCP] mixed: PRs 65 additions sum 89854 mean 1382 median 1626 max 4003
[GCP] skills 36 content hand 641990 lines 38.4MB, machine 1463841 lines 88.1MB; hand lines/skill median 15012 mean 17833; machine bytes/line 60.2
[GCP] sample hand n=15 rounds [1, 1, 2, 2, 2, 3, 3, 4, 4, 5, 6, 7, 8, 9, 66] median 4 mean 8.20 | threads median 10 mean 27.33
[GCP] sample machine n=15 rounds [1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 12, 20] median 2 mean 3.53 | threads median 2 mean 3.53
[GCP] per skill (36 skills): PRs min 3 median 22 max 97 top [('gcp-compute', 97), ('gcp-foundation', 62), ('gcp-bigquery', 59), ('gcp-agent-platform', 59)]; days (first created .. last merged) min 0.0 median 8.6 max 16.1
[GCP] per skill, single-skill PRs only (36 skills): days min 0.0 median 0.2 max 11.8
[GCP] round-weighted throughput = (200x4 + 464x2 + 65x3.0) / 16.1 = 119.6 rounds/day
```

- 定義: hand / machine は、PR が変更した `skills/gcp-*/` 配下のファイルのうち機械生成ディレクトリ（`gcloud` / `rest` / `rest-schemas` / `iam` / `commands` / SQL リファレンス等）が 80% 以上なら machine、20% 以下なら hand。**ラウンド = その PR に付いた codex のレビュー（author `github-actions`）の件数**（push ごとに 1 回）。指摘 = bot が開いた review thread 数。抽出は hand 15 件・machine 15 件を seed 20261201 で無作為抽出（`$A/data/gh/sample.txt`）
- スキルあたり: PR は中央値 22 件（3〜97 件。複数スキルにまたがる PR は各スキルに重複計上）。経過日数（そのスキルに触れた最初の PR 作成〜最後の merge）は中央値 8.6 日だが、後から全スキルに入る生成修正の反映 PR で伸びる。そのスキルだけを変更した PR に限ると中央値 0.2 日・最大 11.8 日（上の `per skill` 2 行）

AWS の規模（対象内）:

```text
[AWS] skills 32 (model-owning 26); in-scope generated ops+shapes 906063 lines 69.9MB (first-sentence 50.6MB), iam-actions 53259 lines 4.9MB, legacy share 14873 lines 1.1MB
[AWS] hand guides = 32 skills x GCP median 15012 = 480384 lines (~28.8MB at GCP hand 59.8 B/line)
[AWS] generated in-scope split: operations+README 455698 lines 42.2MB, shapes 450365 lines 27.7MB
[AWS] wave 1+2 model-owning skills 17: generated 495379 lines 40.6MB
```

PR 数の算定: 1 PR の実効量 = GCP の実績平均（hand 3,192 行 / machine 3,002 行）。bytes は 340KB × 実績平均 / 4,500（hand 241KB / machine 227KB）。PR 数 = max(行数 / 実効行数, bytes / 実効 bytes)。期間 = ラウンド総数 / GCP の 119.6 ラウンド/日（GCP と同じ並行運用を仮定）。ガイドの PR 数は 4 案で共通（150.5 本）。

| 案 | 内容 | 総行数 | PR 数 | ラウンド（中央値: hand 4 / machine 2） | ラウンド（平均: hand 8.2 / machine 3.53） | 期間（中央値 / 平均） |
|---|---|---|---|---|---|---|
| (a) 計画どおり | operation / IAM 表も researcher が API Reference から手書き転記（手書きの転記量 = 生成量と仮定） | 1,439,706 | 150.5 + 310.1 = 460.6 | 1,843 | 3,777 | 15.4 / 16.6 日 |
| (b) 機械生成 | operation / IAM ページを生成、ガイドは手書き | 1,439,706 | 150.5 + 329.8 = 480.3 | 1,262 | 2,399 | 10.5 / 10.5 日 |
| (c) b + 説明 1 文 + 旧モデル除外 | bytes だけ減る（行数は表の行なので減らない） | 1,424,833 | 150.5 + 314.6 = 465.1 | 1,231 | 2,346 | 10.3 / 10.3 日 |
| (d) b − shapes ページ | 入れ子の型は名前だけ（表を作らない） | 989,341 | 150.5 + 207.6 = 358.1 | 1,017 | 1,968 | 8.5 / 8.6 日 |

算定の内訳（中央値、`$A/estimate.txt`）:

```text
(a: plan as written, operation/IAM tables transcribed by researchers) guides: max(lines 480384/3192=151, bytes 28.8MB/241KB=119) = 151 PRs x 4 rounds
    ops+iam (hand): max(lines 959322/3192=301, bytes 74.8MB/241KB=310) = 310 PRs x 4 rounds
    total lines 1439706, PRs 460.6 (= 150.5 + 310.1), rounds 1843, duration 1843/119.6 = 15.4 days at GCP throughput
(b: operation/IAM pages machine-generated) guides: max(lines 480384/3192=151, bytes 28.8MB/241KB=119) = 151 PRs x 4 rounds
    ops+iam (machine): max(lines 959322/3002=320, bytes 74.8MB/227KB=330) = 330 PRs x 2 rounds
    total lines 1439706, PRs 480.3 (= 150.5 + 329.8), rounds 1262, duration 1262/119.6 = 10.5 days at GCP throughput
(c: b + first-sentence descriptions + legacy models dropped) guides: max(lines 480384/3192=151, bytes 28.8MB/241KB=119) = 151 PRs x 4 rounds
    ops+iam (machine): max(lines 944449/3002=315, bytes 54.6MB/227KB=241) = 315 PRs x 2 rounds
    total lines 1424833, PRs 465.1 (= 150.5 + 314.6), rounds 1231, duration 1231/119.6 = 10.3 days at GCP throughput
(d: b without shapes pages (nested types by name only)) guides: max(lines 480384/3192=151, bytes 28.8MB/241KB=119) = 151 PRs x 4 rounds
    ops+iam (machine): max(lines 508957/3002=170, bytes 47.1MB/227KB=208) = 208 PRs x 2 rounds
    total lines 989341, PRs 358.1 (= 150.5 + 207.6), rounds 1017, duration 1017/119.6 = 8.5 days at GCP throughput
```

平均での感度（`ROUNDS=mean python3 estimate.py ...`、`$A/estimate_mean.txt`）:

```text
[GCP] ROUNDS=mean -> hand 8.20 machine 3.53
    total lines 1439706, PRs 460.6 (= 150.5 + 310.1), rounds 3777, duration 3777/227.7 = 16.6 days at GCP throughput
    total lines 1439706, PRs 480.3 (= 150.5 + 329.8), rounds 2399, duration 2399/227.7 = 10.5 days at GCP throughput
    total lines 1424833, PRs 465.1 (= 150.5 + 314.6), rounds 2346, duration 2346/227.7 = 10.3 days at GCP throughput
    total lines 989341, PRs 358.1 (= 150.5 + 207.6), rounds 1968, duration 1968/227.7 = 8.6 days at GCP throughput
```

読み方:

- ラウンドの分布は裾が重い（hand は中央値 4・平均 8.2、外れ値 #1241 の 66）。平均で置くとラウンド総数は約 2 倍になるが、スループット（ラウンド/日）も同じ統計で求めているため期間はほぼ変わらない。期間の差が出るのは hand と machine の比率が GCP と違う (a) だけ
- AWS の機械生成量（対象内 959,322 行 / 74.8MB）は GCP の実績（1,463,841 行 / 88.1MB）より小さい。スキル別では aws-analytics 47.4 PR・aws-security 34.4・aws-ml-services 33.1・aws-ec2-compute 30.8（下表）で、gcp-compute（97 PR）・gcp-foundation（62 PR）以下
- (a) は PR 数は (b) とほぼ同じだが、959,322 行の表の転記と照合を researcher に任せる。GCP の手書き PR のラウンド（指摘中央値 10）は散文ガイドの実績で、表の転記での値は未測定。機械生成（中央値 2、指摘中央値 2）の約 2 倍の往復
- ガイドの行数はスキルあたり GCP の中央値（15,012 行）を仮定した。AWS のガイドの実量は part A の twin 測定で置き換える
- 「期間」は GCP と同じ並行度・運用を前提にした目安で、レビューの待ち時間やネットワーク・認証の中断は含まない

スキル別の生成量（対象内。PR 数は機械生成分のみ、max(行 / 3,002, bytes / 226,807)。集計は `$A/per_skill.md`）:

| skill | services | ops | IAM prefixes | ops+shapes 行 | MB | iam 行 | MB | PR |
|---|---|---|---|---|---|---|---|---|
| （OUT） | 113 | 4925 | 131 | 284602 | 19.7 | 18395 | 1.62 | 100.9 |
| aws-analytics | 32 | 2156 | 34 | 135633 | 9.3 | 6710 | 0.60 | 47.4 |
| aws-security | 32 | 1428 | 30 | 93731 | 7.4 | 4782 | 0.44 | 34.4 |
| aws-ml-services | 35 | 1437 | 21 | 91865 | 7.1 | 4470 | 0.43 | 33.1 |
| aws-ec2-compute | 17 | 1455 | 16 | 81142 | 6.5 | 4235 | 0.46 | 30.8 |
| aws-governance-ops | 39 | 1343 | 44 | 69936 | 5.1 | 5329 | 0.45 | 25.1 |
| aws-networking | 22 | 1035 | 27 | 51088 | 4.0 | 3695 | 0.33 | 19.3 |
| aws-bedrock | 12 | 599 | 8 | 50509 | 3.5 | 1923 | 0.20 | 17.5 |
| aws-databases-other | 16 | 707 | 12 | 39632 | 3.0 | 1925 | 0.18 | 14.2 |
| aws-app-integration | 18 | 721 | 13 | 39603 | 2.9 | 2059 | 0.18 | 13.9 |
| aws-observability | 16 | 655 | 17 | 35506 | 2.8 | 2389 | 0.20 | 13.2 |
| aws-storage-other | 13 | 647 | 15 | 32659 | 2.7 | 2274 | 0.19 | 12.9 |
| aws-devtools-cicd | 15 | 610 | 23 | 32431 | 2.3 | 2886 | 0.27 | 11.8 |
| aws-s3 | 5 | 320 | 7 | 16508 | 1.9 | 1126 | 0.14 | 9.1 |
| aws-iam | 14 | 419 | 14 | 18706 | 1.7 | 1913 | 0.18 | 8.3 |
| aws-cost-billing | 20 | 321 | 26 | 24614 | 1.7 | 2038 | 0.14 | 8.9 |
| aws-containers | 5 | 267 | 7 | 18247 | 1.6 | 1033 | 0.09 | 7.4 |
| aws-rds-aurora | 4 | 204 | 5 | 12074 | 1.3 | 760 | 0.07 | 5.9 |
| aws-cognito | 3 | 193 | 3 | 9211 | 1.0 | 548 | 0.05 | 4.8 |
| aws-apis-graphql | 5 | 350 | 4 | 14513 | 1.0 | 921 | 0.08 | 5.1 |
| aws-lambda | 4 | 157 | 1 | 9601 | 0.8 | 404 | 0.04 | 3.7 |
| aws-cloudformation | 2 | 100 | 1 | 6031 | 0.6 | 278 | 0.03 | 2.6 |
| aws-dynamodb | 3 | 87 | 2 | 6155 | 0.6 | 327 | 0.03 | 2.6 |
| aws-eks | 2 | 71 | 3 | 5233 | 0.4 | 337 | 0.03 | 1.9 |
| aws-well-architected | 1 | 112 | 1 | 5516 | 0.3 | 286 | 0.03 | 1.9 |
| aws-amplify | 3 | 96 | 4 | 5205 | 0.3 | 534 | 0.05 | 1.9 |
| aws-sam | 1 | 14 | 1 | 714 | 0.1 | 77 | 0.00 | 0.3 |

## 7. 提案する決定

1. operation 表と iam-actions は機械生成（案 b。PR の重さで足りなければ案 d）。計画の「operation の正本は API Reference + `api-models-aws`」は、正本をモデル（pin SHA）にし、API Reference（docs）の URL は Notes の参照にとどめる形へ改める
2. iam-actions の出典は SAR JSON（名前・ARN・型・operation 対応）+ `full.md`（説明）。fence は SAR の ARN 形式（計画の「ポリシー例を借用」は不要）
3. 機械生成ページの fence は「モデルの examples（公式）」→ 無ければ「Generated example (not in the official docs)」の要求行。GCP の機械生成ページに同じ形の先例がある: `grep -rl 'Generated example (not in the official docs)' $R/skills/gcp-*` は 343 ファイル（すべて `references/iam/`）、REST ページは「Generated from the Discovery entry of `…` (not in the official docs)」の curl 例。ただし brief の「verbatim か Snippet taken from <URL> のみ」とは異なるため、8 章で確認事項にする
4. 分割 PR は bytes（340KB）で詰める（対象内の生成は 74.8MB / 959,322 行 = 78 B/行で、340KB は 4,359 行に当たり 4,500 行より先に効く）
5. 割り当ては `service_map.py` の案（6 章の表）。分割候補は aws-analytics（47.4 PR）・aws-security（34.4）・aws-ml-services（33.1、うち sagemaker* 12 モデルで 12.1）・aws-ec2-compute（30.8）
6. CLI のコマンド名は operation 表の 1 列とし（計画どおり）、手書き対象は「モデルの無い 12 名前空間」と「customization 197 件（`wait` 85 を含む）」に限定する。照合は `cli_all.py` の ref_only で行う

## 8. 未解決・ユーザー確認事項

- 割り当ての要確認 76 件（`service_map.Q`）。特に OUT 寄りの判断（Location・Kinesis Video・Deadline・Q Business・SES・DMS/DRS/EVS/ODB）と、新サービス 36 件（`Q` のうち理由が「新サービス」で始まるもの。公式ガイドでの確認は未実施。part A の docs 索引で裏付けたい）
- **fence の規則からの逸脱**: 例を持たない operation（到達可能 20,429 件中 2,718 件以外）のページの fence は公式の原文ではなく、モデルから組んだ要求行（「Generated example (not in the official docs)」と明記）。brief / 計画の「verbatim か Snippet taken from <URL> のみ」には当たらない。GCP の iam / REST の生成ページの先例（上記 343 ファイル等）に倣ってよいか、代わりに docs の API Reference の例を「Snippet taken from」で借りるか（ページ数が増え、取得が要る）
- 案 (a)〜(d) のどれで進めるか。特に shapes ページを作らない案 (d) は、入れ子の型の中身を引けなくなる代わりに PR を 122.2 本減らす（480.3 → 358.1）
- CloudFormation の照合元: resource specification（273.0.0、323 名前空間）か registry schema か。TemplateReference の llms.txt（271 名前空間ページ）との差が未説明
- CLI の model-only 2 件（`rds modify-option-group`・`signin create-o-auth2-token-with-token-exchange`）の理由は未調査
- MD037 の残り 5 件（database-migration-service / kendra / ssm の説明文）の直し方（errata 表を作るか）
- 期間の見積もりは GCP と同じ並行運用（45.6 PR/日・119.6 ラウンド/日）を仮定している。ガイドの量は part A の twin 測定で置き換える

## 9. 作成したファイル

`$A`（永続）:

- `services.tsv`・`cli_commands_v2.txt`・`iam_prefix.tsv`・`assign.tsv`・`measure_full.tsv`・`measure_short.tsv`・`iam_measure.tsv`・`cli_compare.tsv`・`estimate.txt`・`lint-gen-all.txt`・`check_skills_run.txt`・`check_operations_run.txt`・`check_assign_run.txt`・`ratelimit-sar.tsv`・`ratelimit-cli.tsv`・`sar_root.json`
- `data/sar/*.json`（470）・`data/sar_full.md`・`data/sar_llms.txt`・`data/cli_v2_removals.py.txt`・`data/botocore_xform_cache.py.txt`・`data/gh/`（gcp の PR 一覧・抽出 30 件の GraphQL 応答）
- `doc_stats.txt`・`estimate_mean.txt`・`per_skill.md`（集計表）
- `tools/`: `doc_stats.py`・`models.py`・`iam_prefix.py`・`sar_md.py`・`access_check.py`・`op_iam_coverage.py`・`xform_check.py`・`cli_spot.py`・`cli_all.py`・`gen_ops.py`・`gen_iam.py`・`service_map.py`・`check_assign.py`・`check_skills.py`・`check_operations.py`・`enum_nonmodel.py`・`estimate.py`・`fetch_list.py`

`$S`（scratchpad）: `api-models-aws/`・`pip/`（botocore 1.44.15 / awscli 1.46.3）・`b/`（CLI リファレンス 461 ページ・SAR の html / md・CLI v2 の removals.py / CHANGELOG・enum/ の CFN spec・TemplateReference llms.txt・sdkref llms.txt・aws-cdk-lib 2.278.0 の `.jsii.gz`）・`gen-sample/`（試作 3 スキル `skills/`、古い試作 `aws-proto/`、sts の確認用 `q/`）・`b/m2`・`b/m3`・`b/m4`（measure 用の空ディレクトリ等）・`gen-all/`（全 452 サービスの生成物・lint 出力）・`gh/`

その他: `/tmp/x`（リダイレクトの誤りで作成したファイル、`ls -la` で 5697 バイト。削除禁止のため残置）。`$A/tools/fetch_list.py` は Write の結果が「updated」だった（同名ファイルを上書きした可能性。part A のスクリプトは `a_*.py` 接頭辞で、`a_fetch_urls.py` は別に存在する）。
