---
name: aws-bedrock
description: >
  AWS (Amazon Web Services) の Bedrock API・operation・データ型・エラー型。bedrock(ListFoundationModels)・nova-act(CreateAct)・bedrock-runtime(Converse・InvokeModel)・agent-registry-control・agent-registry・agent-discovery・bedrock-agent-runtime(InvokeAgent・RetrieveAndGenerate)・bedrock-agent(CreateAgent)・bedrock-agentcore-control・bedrock-agentcore(InvokeAgentRuntime)・bedrock-data-automation(-runtime)・IAM・boto3・CLI名
user-invocable: false
---

# aws-bedrock

AWS (Amazon Web Services) の Amazon Bedrock 系スキル。全 12 モデルの全 operation とデータ型・エラー型、および IAM アクションを収録する。各 operation に HTTP の要求行・CLI 名（CLI reference に載るもののみ）・boto3 メソッド名・IAM アクションの行がある。

- 収録済み: `bedrock`（Amazon Bedrock）の全 operation とデータ型・エラー型。IAM アクションは `bedrock:` 接頭辞
- 収録済み: `bedrock-runtime`（Amazon Bedrock Runtime）の全 operation とデータ型・エラー型。IAM アクションは `bedrock:` 接頭辞
- 収録済み: `agent-registry-control`・`agent-registry`・`agent-discovery` の全 operation とデータ型・エラー型
- 収録済み: `bedrock-agent-runtime`（Agents for Amazon Bedrock Runtime）の全 operation とデータ型・エラー型。IAM アクションは `bedrock:` 接頭辞
- 収録済み: `bedrock-agent`（Agents for Amazon Bedrock）の全 operation とデータ型・エラー型
- 収録済み: `bedrock-agentcore-control`（Amazon Bedrock AgentCore Control）の全 operation と全データ型。IAM アクションは `bedrock-agentcore:` 接頭辞
- 収録済み: `bedrock-agentcore`（Amazon Bedrock AgentCore）の全 operation と全データ型。IAM アクションは `bedrock-agentcore:` 接頭辞だが、Service Authorization Reference に載らない operation もある
- 収録済み: `bedrock-data-automation`・`bedrock-data-automation-runtime` の全 operation とデータ型・エラー型。IAM アクションは `bedrock:` 接頭辞
- 収録済み: `nova-act`（Nova Act Service）の全 operation（`operations-1.md`）とデータ型・エラー型（`shapes-1.md`）
- 収録済み: IAM アクション（`references/iam-actions/`、prefix ごとのページ）
- 未収録: 手書きガイド

参照本文は英語（Smithy モデル・Service Authorization Reference からの生成物）。

## ディレクトリ構成

```text
skills/aws-bedrock/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      agent-discovery/            # README.md + operations-1.md + shapes-1.md
      agent-registry/             # 同上
      agent-registry-control/     # README.md + operations-1.md + shapes-1.md・shapes-2.md
      bedrock/                    # README.md + operations-1.md〜operations-3.md + shapes-1.md〜shapes-3.md
      bedrock-agent/              # README.md + operations-1.md・operations-2.md + shapes-1.md〜shapes-3.md
      bedrock-agent-runtime/      # README.md + operations-1.md + shapes-1.md〜shapes-3.md
      bedrock-agentcore/          # README.md + operations-1.md・operations-2.md + shapes-1.md〜shapes-4.md
      bedrock-agentcore-control/  # README.md + operations-1.md〜operations-4.md + shapes-1.md〜shapes-5.md
      bedrock-data-automation/    # README.md + operations-1.md + shapes-1.md
      bedrock-data-automation-runtime/  # 同上
      bedrock-runtime/            # README.md + operations-1.md + shapes-1.md・shapes-2.md
      nova-act/                   # README.md + operations-1.md + shapes-1.md
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md                   # prefix → ページの索引
      <prefix>.md                 # bedrock・bedrock-agentcore は -1.md・-2.md に分割
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation → 各モデルの README で名前を探し、Path 列の `operations-N.md` を開く。operation 名の見出しで引ける
- `bedrock` の型は `shapes-1.md`〜`shapes-3.md` を `### <型名>` で grep して引く
- IAM アクション・リソース型・condition key → `references/iam-actions/README.md` から prefix ごとのページへ（`bedrock`・`bedrock-agentcore` は 2 分割）
- データ型・エラー型 → 同 README の Data types 行から `shapes-N.md` へ。型は `### <型名>` 見出しで引ける（複数ある場合は grep）

## タスク → カテゴリ マッピング

| タスク | カテゴリ | README |
| --- | --- | --- |
| モデルの一覧、どのモデルに operation があるかを探す | API モデル一覧 | `references/api/README.md` |
| Amazon Bedrock のモデル作成・管理・ファインチューニング・評価に関わる操作（`CreateGuardrail`・`ListFoundationModels` 等）とデータ型を探す | `bedrock` | `references/api/bedrock/README.md` |
| モデル推論の実行（`InvokeModel`・`Converse`）、トークン数（`CountTokens`）、非同期推論（`StartAsyncInvoke`・`GetAsyncInvoke`）、guardrail の適用（`ApplyGuardrail`）とデータ型を探す | `bedrock-runtime` | `references/api/bedrock-runtime/README.md` |
| registry・registry record・publisher の作成、更新、承認申請、タグ付け（`CreateRegistry`・`CreateRegistryRecord`） | `agent-registry-control` | `references/api/agent-registry-control/README.md` |
| 承認済み record の一覧、検索、取得（`SearchDiscoverableRegistryRecords`） | `agent-registry` | `references/api/agent-registry/README.md` |
| 公開 record の検索（`SearchPublicRecords`） | `agent-discovery` | `references/api/agent-discovery/README.md` |
| エージェント・Knowledge Base の実行時 API（`InvokeAgent`・`Retrieve`・`RetrieveAndGenerate`・`InvokeFlow`）とデータ型を探す | `bedrock-agent-runtime` | `references/api/bedrock-agent-runtime/README.md` |
| agent・action group・knowledge base・data source・flow の作成・更新・準備・取り込み（`CreateAgent`・`CreateKnowledgeBase`・`StartIngestionJob`・`CreateFlow`）とデータ型を探す | `bedrock-agent` | `references/api/bedrock-agent/README.md` |
| AgentCore Runtime・gateway・memory・browser の作成・取得・更新・削除（`CreateAgentRuntime`・`UpdateGateway`・`GetMemory`）とデータ型を探す | `bedrock-agentcore-control` | `references/api/bedrock-agentcore-control/README.md` |
| Amazon Bedrock AgentCore（data plane）の全 operation とデータ型を探す（`InvokeAgentRuntime`・`CreateEvent`・`Evaluate`・`StartBrowserSession` 等） | `bedrock-agentcore` | `references/api/bedrock-agentcore/README.md` |
| Data Automation for Amazon Bedrock の Blueprint・Data Automation Project・Library の作成・取得・一覧・更新（`CreateBlueprint`・`CreateDataAutomationProject`）とデータ型を探す | `bedrock-data-automation` | `references/api/bedrock-data-automation/README.md` |
| データ自動化の同期・非同期実行と状態取得（`InvokeDataAutomation`・`InvokeDataAutomationAsync`・`GetDataAutomationStatus`）とデータ型を探す | `bedrock-data-automation-runtime` | `references/api/bedrock-data-automation-runtime/README.md` |
| Nova Act Service の workflow・session・act の操作（`CreateWorkflowRun`・`CreateAct`・`InvokeActStep`）とデータ型を探す | `nova-act` | `references/api/nova-act/README.md` |
| `bedrock:`・`bedrock-agentcore:`・`bedrock-mantle:`・`bedrock-websearch:`・`aws-external-anthropic:`・`agent-registry:`・`agent-discovery:`・`nova-act:` の IAM アクション・リソース型・condition key と operation の対応 | iam-actions | `references/iam-actions/README.md` |

## 他スキルとの使い分け

- IAM ポリシー・ロール本体 → `aws-iam`
- サービス名から担当スキルを逆引き → `aws-services-index`
- Claude on Amazon Bedrock の利用 → `anthropic-models-sdks`
- Claude Code を Bedrock 経由で使う → `anthropic-claude-code-deploy`
- Bedrock provider の AI SDK 利用 → `vercel-ai-sdk`
- Google Cloud の Agent Platform / Agent Registry → `gcp-agent-platform`
- Cloudflare の AI 基盤 → `cloudflare-ai`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`agent-discovery` 2022-07-26・`agent-registry` 2025-12-01・`agent-registry-control` 2025-12-01・`bedrock` 2023-04-20・`bedrock-agent` 2023-06-05・`bedrock-agent-runtime` 2023-07-26・`bedrock-agentcore` 2024-02-28・`bedrock-agentcore-control` 2023-06-05・`bedrock-data-automation` 2023-07-26・`bedrock-data-automation-runtime` 2024-06-13・`bedrock-runtime` 2023-09-30・`nova-act` 2025-08-22）
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_agent-discovery.html`・`list_agent-registry.html`・`list_aws-external-anthropic.html`・`list_bedrock.html`・`list_bedrock-agentcore.html`・`list_bedrock-mantle.html`・`list_bedrock-websearch.html`・`list_nova-act.html`。`references/iam-actions/` も同じ）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- 手書きガイド: 未収録
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の `<model>/<version>/service-2.json`（版は上記と同じ）から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）の各モデル名のページ（上記 12 モデル）に載るコマンドのみ
- 最新版との照合: 2026-12-26 に `aws/api-models-aws` の commit `2db75858fb10` の tree と Service Authorization Reference の `full.md`（同日取得）を比較し、担当モデル・prefix に差分なし（ページの版表記・pin は取得元のまま）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行と `references/iam-actions/`）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例、ガイドのコード例）は MIT-0。`references/iam-actions/` の `bedrock-websearch.md`（Amazon Bedrock User Guide）と `aws-external-anthropic.md`（Claude Platform on AWS User Guide）のほか、`agent-discovery.md` 以外の全ページのポリシー例が該当する（転記元と取得日は各ページの Notes の `Source:` 行）。`agent-discovery.md` は公式の例が見つからず、`## Notes` に理由を記載。全モデルの shapes ページには Smithy モデル抜粋の fence があり（`Snippet taken from`）、Apache-2.0 の対象
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、`Snippet taken from` による転記、ページへの再構成、Markdown 表への変換（Smithy モデルの変換を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
