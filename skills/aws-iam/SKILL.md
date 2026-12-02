---
name: aws-iam
description: >
  AWS (Amazon Web Services) の IAM・STS (AWS Security Token Service)・IAM Access Analyzer・Account Access (account-access)・CredentialBroker・IAM Toolbox。CreateRole・ListRoles・AssumeRole・GetSessionToken・GetCallerIdentity・AssumeRoleWithWebIdentity・AssumeRoleWithSAML、CreateAnalyzer・ValidatePolicy・CheckNoPublicAccess・GetRoleCredentials、IAM アクション(sts:*)・リソース型・condition key・アクセスレベル・ARN、データ型、boto3・AWS CLI コマンド名。
user-invocable: false
---

# aws-iam

AWS (Amazon Web Services) の IAM / STS 系スキル。収録は STS・IAM Access Analyzer・Account Access・CredentialBroker・IAM Toolbox などの一部のみ。

- 収録済み:
  - STS (`sts`): API operation 表（12 operation）とデータ型（Smithy モデル由来）、IAM アクション 18 件（アクション・説明・アクセスレベル・リソース型・condition key・operation と IAM アクションの対応・ポリシー例）
  - IAM Access Analyzer (`accessanalyzer`): operation 表（39 operation）とデータ型
  - Account Access (`account-access`): operation 表（11 operation）とデータ型
  - Account Access Runtime (`account-access-runtime`): operation 表（2 operation）とデータ型。IAM アクションの対応はすべて `not listed`（Service Authorization Reference に対応節が無い）
  - CredentialBroker (`credentialbroker`): operation 表（4 operation）とデータ型。IAM アクションの対応はすべて `not listed`
  - CredentialBroker Control (`credentialbroker-control`): operation 表（13 operation）とデータ型。IAM アクションの対応はすべて `not listed`
  - IAM Toolbox (Preview) (`iam-toolbox`): operation 表（2 operation）とデータ型。IAM アクションは `iam:` プレフィックス
  - IAM (`iam`): `operations-1.md`〜`operations-3.md` の operation 表（134 operation、`AcceptDelegationRequest`〜`PutUserPermissionsBoundary`）とデータ型。`operations-4.md` は未収録
- 未収録（今後追加）: IAM（`iam`）の残りの operation（`operations-4.md`）、IAM ポリシー文法、ポリシー評価ロジック、IAM ロール、IAM Identity Center、Organizations SCP
- IAM（`iam`）・Access Analyzer・Account Access・IAM Toolbox（`iam:` プレフィックス）の iam-actions ページ（アクション単位の説明・リソース型・condition key）は未収録。operation ページの `IAM actions` 行にアクション名のみ載る
- `aws-services-index`（AWS サービス名 → 担当スキルの逆引き）を別スキルとして追加予定

参照本文は英語（Smithy モデルおよび Service Authorization Reference からの生成物）。

## ディレクトリ構成

```text
skills/aws-iam/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      accessanalyzer/             # IAM Access Analyzer
        README.md                 # operation 一覧（39）
        operations-1.md
        shapes-1.md
      account-access/             # Account Access
        README.md                 # operation 一覧（11）
        operations-1.md
        shapes-1.md
      account-access-runtime/     # Account Access Runtime
        README.md                 # operation 一覧（2）
        operations-1.md
        shapes-1.md
      credentialbroker/           # CredentialBroker
        README.md                 # operation 一覧（4）
        operations-1.md
        shapes-1.md
      credentialbroker-control/   # CredentialBroker Control
        README.md                 # operation 一覧（13）
        operations-1.md
        shapes-1.md
      iam/                        # IAM（一部）
        README.md                 # operation 一覧（134）
        operations-1.md
        operations-2.md
        operations-3.md
        shapes-1.md
        shapes-2.md
      iam-toolbox/                # IAM Toolbox (Preview)
        README.md                 # operation 一覧（2）
        operations-1.md
        shapes-1.md
      sts/
        README.md                 # operation 一覧（12）
        operations-1.md           # operation の入力・出力・エラー・IAM アクション・boto3 / CLI 名
        shapes-1.md               # データ型・エラー型
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      sts.md                      # sts: プレフィックスのアクション・リソース型・condition key
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation の入力・出力・エラー → `references/api/<model>/README.md`（`sts` / `accessanalyzer` / `account-access` / `account-access-runtime` / `credentialbroker` / `credentialbroker-control` / `iam-toolbox` / `iam`）から `operations-N.md` のアンカーへ（`iam` は `operations-1.md`〜`operations-3.md` のみ）。型の定義は `shapes-N.md`
- IAM ポリシーに書くアクション名（`sts:AssumeRole` 等）・リソース ARN・condition key → `references/iam-actions/sts.md`
- ページ内の `Generated example (not in the official docs)` の要求行は、モデルの protocol と HTTP バインディングから組み立てたもので値を含まない。`Snippet taken from <URL>` は、その URL の公式ドキュメントから借りたポリシー例（verbatim）
- STS の operation はすべて IAM アクションを持つとは限らない。`not listed` はドキュメントが対応を記載していないことを示す

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| STS の API 一覧から operation（AssumeRole・GetCallerIdentity 等）を探したい | api | [references/api/README.md](references/api/README.md) |
| AssumeRole / GetSessionToken / AssumeRoleWithWebIdentity / AssumeRoleWithSAML の入力・出力・エラーを知りたい | api (sts) | [references/api/sts/README.md](references/api/sts/README.md) |
| Access Analyzer の operation（CreateAnalyzer・ValidatePolicy・CheckNoPublicAccess 等）の入力・出力・エラーを知りたい | api (accessanalyzer) | [references/api/accessanalyzer/README.md](references/api/accessanalyzer/README.md) |
| Account Access の operation を知りたい | api (account-access) | [references/api/account-access/README.md](references/api/account-access/README.md) |
| GetRoleCredentials など Account Access Runtime の operation を知りたい | api (account-access-runtime) | [references/api/account-access-runtime/README.md](references/api/account-access-runtime/README.md) |
| CredentialBroker の GetOAuthToken・GetApiKey 等の operation を知りたい | api (credentialbroker) | [references/api/credentialbroker/README.md](references/api/credentialbroker/README.md) |
| CredentialBroker Control の CreateCredentialProvider 等の operation とデータ型を知りたい | api (credentialbroker-control) | [references/api/credentialbroker-control/README.md](references/api/credentialbroker-control/README.md) |
| IAM Toolbox の GetRequestAuthorizationDetails・GetRequestAuthorizationPolicy を知りたい | api (iam-toolbox) | [references/api/iam-toolbox/README.md](references/api/iam-toolbox/README.md) |
| IAM の CreateRole・AttachRolePolicy・CreatePolicy・GetRole・ListRoles・PutRolePolicy 等の operation とデータ型を知りたい | api (iam) | [references/api/iam/README.md](references/api/iam/README.md) |
| operation の boto3 メソッド名・AWS CLI コマンド名を知りたい | api (sts) | [references/api/sts/README.md](references/api/sts/README.md) |
| STS のデータ型（Credentials・AssumedRoleUser 等）やエラー型を知りたい | api (sts) | [references/api/sts/README.md](references/api/sts/README.md) |
| ポリシーに書く `sts:*` アクションのアクセスレベル・リソース型・ARN を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |
| STS で使える condition key とその型を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |
| operation に必要な IAM アクションを知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/sts/service/2011-06-15/sts-2011-06-15.json`、`models/accessanalyzer/service/2019-11-01/accessanalyzer-2019-11-01.json`、`models/account-access/service/2018-05-10/account-access-2018-05-10.json`、`models/account-access-runtime/service/2018-05-10/account-access-runtime-2018-05-10.json`、`models/credentialbroker-control/service/2026-09-30/credentialbroker-control-2026-09-30.json`、`models/credentialbroker/service/2026-07-01/credentialbroker-2026-07-01.json`、`models/iam-toolbox/service/2018-05-10/iam-toolbox-2018-05-10.json`、`models/iam/service/2010-05-08/iam-2010-05-08.json`
- IAM アクション・リソース型・condition key・operation と IAM アクションの対応: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）。節は `list_accessanalyzer.html` と `list_account-access-manager.html`、`list_iam.html`（iam-toolbox）を使い、credentialbroker と credentialbroker-control は対応する節が無く、account-access-runtime は対応する節が無い。ポリシー例は IAM ユーザーガイドの該当ページ（取得 2026-12-01、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の各モデルの `service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の各モデルのページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/` と、`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例）は MIT-0
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、短縮、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
