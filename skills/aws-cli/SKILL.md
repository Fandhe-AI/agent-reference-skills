---
name: aws-cli
description: >
  AWS (Amazon Web Services) の AWS CLI v2 wait サブコマンド (waiter) リファレンス。ec2 instance-running/volume-available/vpc-available・ecs・eks・elb・cloudformation stack-create-complete・cloudfront
  distribution-deployed・acm certificate-validated・cloudwatch alarm-exists・dynamodb table-exists・dms
  replication-task-running のポーリング間隔・最大試行回数・Synopsis・Options・Examples。acm-pca・amp・appconfig・cloudcontrol・deploy・docdb・dsql・ds。
user-invocable: false
---

# aws-cli

AWS (Amazon Web Services) の AWS CLI v2 スキル。**現時点で収録しているのは 45 サービスの `aws <service> wait` サブコマンド（waiter）のみ**。

- 収録済み: abuse-signal / account-access / acm / acm-pca / agent-registry-control / amp / appconfig / arc-region-switch / b2bi / bedrock-agentcore-control / cloudcontrol / cloudformation / cloudfront / cloudwatch / codeguru-reviewer / continuum / credentialbroker-control / deploy / dms / docdb / ds / dsql / dynamodb / ec2 / ecr / ecr-public / ecs / eks / elasticache / elasticbeanstalk / elb / elb-proxy / elbv2 / emr / eventsv2 / glacier / iam / imagebuilder / inspector2 / interconnect / kinesis / lambda / lambda-core / lambda-web / lexv2-models の `wait` コマンド（各ページの全 waiter。dms は `dms-1.md`・`dms-2.md`、ec2 は `ec2-1.md`〜`ec2-7.md` で全 waiter）
- 未収録（今後追加）: 残りのサービスの `wait`（後続 unit）、設定・認証・SSO・出力形式・ページネーション・`--query`・高レベルコマンド（`aws s3` / `aws configure` 等）のガイド
- `references/cli-waiters/README.md` は現時点で上記 45 サービスだけを載せる部分索引

参照本文は英語（AWS CLI v2 command reference からの生成物）。

## ディレクトリ構成

```text
skills/aws-cli/
  SKILL.md
  LICENSE.md                        # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    cli-waiters/                    # 機械生成: aws <service> wait
      README.md                     # 索引（45 サービス）
      abuse-signal.md
      account-access.md
      acm.md
      acm-pca.md
      agent-registry-control.md
      amp.md
      appconfig.md
      arc-region-switch.md
      b2bi.md
      bedrock-agentcore-control.md
      cloudcontrol.md
      cloudformation.md
      cloudfront.md
      cloudwatch.md
      codeguru-reviewer.md
      continuum.md
      credentialbroker-control.md
      deploy.md
      dms-1.md
      dms-2.md
      docdb.md
      ds.md
      dsql.md
      dynamodb.md
      ec2-1.md
      ec2-2.md
      ec2-3.md
      ec2-4.md
      ec2-5.md
      ec2-6.md
      ec2-7.md
      ecr.md
      ecr-public.md
      ecs.md
      eks.md
      elasticache.md
      elasticbeanstalk.md
      elb.md
      elb-proxy.md
      elbv2.md
      emr.md
      eventsv2.md
      glacier.md
      iam.md
      imagebuilder.md
      inspector2.md
      interconnect.md
      kinesis.md
      lambda.md
      lambda-core.md
      lambda-web.md
      lexv2-models.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- 各ページの `## Signature / Usage` に waiter ごとの説明（ポーリング間隔・最大試行回数・失敗時の終了コード 255）と Synopsis・Examples・Output、`## Options / Props` に waiter ごとのオプションがある
- ページは AWS CLI v2 command reference の Markdown twin（取得 2026-12-02）の転記。Global Options と、全コマンドに共通する `--cli-input-json` / `--generate-cli-skeleton` 等は省いている（各ページの Notes のとおり）
- botocore 1.44.15 の `waiters-2.json` は照合だけに使い、ページには値を載せていない
- API operation 本体は別スキルの担当: CloudFormation・Cloud Control API は aws-cloudformation、DynamoDB は aws-dynamodb、IAM は aws-iam、lambda / lambda-web / lambda-core は aws-lambda

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| CloudFormation のスタック・変更セットの完了を待ちたい（`aws cloudformation wait stack-create-complete` 等） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| CloudFront のディストリビューション配置・invalidation の完了を待ちたい（`aws cloudfront wait distribution-deployed` 等） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| ACM 証明書の検証、ACM PCA の証明書発行を待ちたい（`aws acm wait certificate-validated` 等） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| CloudWatch アラームの存在を待ちたい（`aws cloudwatch wait alarm-exists` 等） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| Prometheus (amp) の workspace・scraper の状態を待ちたい（`aws amp wait workspace-active` 等） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| Bedrock AgentCore control のリソース状態を待ちたい（`aws bedrock-agentcore-control wait`）| cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| AppConfig のデプロイ完了を待ちたい（`aws appconfig wait deployment-complete` 等） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| Cloud Control API のリソース要求の成功を待ちたい（`aws cloudcontrol wait resource-request-success`） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| DynamoDB のテーブル作成・削除、export / import の完了を待ちたい（`aws dynamodb wait table-exists` / `table-not-exists` / `export-completed` / `import-completed` 等） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| EC2 のインスタンス・AMI・NAT ゲートウェイ等の状態を待ちたい（`aws ec2 wait instance-running` / `instance-stopped` / `image-available` / `nat-gateway-available` 等。bundle / conversion / export task・customer-gateway・`image-*` は `ec2-1.md`、`instance-*` は `ec2-2.md`、internet-gateway・key-pair・nat-gateway・network-interface・password-data・`secondary-network-acl-*` は `ec2-3.md`、`secondary-network-create-complete` / `secondary-network-delete-complete`・`secondary-subnet-*`・`security-group-exists`・`security-group-vpc-association-*`・`snapshot-completed` / `snapshot-imported` は `ec2-4.md`、`spot-instance-request-fulfilled`・`store-image-task-complete`・`subnet-available`・`system-status-ok`・`virtual-edge-network-gateway-create-complete` / `virtual-edge-network-gateway-delete-complete`・`virtual-edge-network-gateway-route-table-create-complete`・`virtual-edge-network-gateway-route-table-association-*` は `ec2-5.md`、`virtual-edge-network-gateway-route-table-delete-complete`・`virtual-edge-network-route-server-peer-*`・`volume-*`・`vpc-available` / `vpc-exists`・`vpc-peering-connection-deleted` は `ec2-6.md`、`vpc-peering-connection-exists`・`vpn-connection-available` / `vpn-connection-deleted` は `ec2-7.md`） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| コンテナ（ecs / eks / ecr / ecr-public）の状態を待ちたい（`aws ecs wait services-stable` / `tasks-running`、`aws eks wait cluster-active` / `nodegroup-active`、`aws ecr wait image-scan-complete`） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| ロードバランサー（elb / elbv2 / elb-proxy）の状態を待ちたい（`aws elbv2 wait load-balancer-available` / `target-in-service`、`aws elb wait instance-in-service`、`aws elb-proxy wait proxy-active`） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| ElastiCache / Elastic Beanstalk の状態を待ちたい（`aws elasticache wait replication-group-available` / `cache-cluster-available`、`aws elasticbeanstalk wait environment-updated`） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| DMS のレプリケーションタスクの状態を待ちたい（`aws dms wait replication-task-ready` 等。`replication-task-ready` / `replication-task-running` / `replication-task-stopped` / `test-connection-succeeds` は `dms-2.md`、その他は `dms-1.md`） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| DocumentDB のインスタンス状態を待ちたい（`aws docdb wait db-instance-available` 等） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| CodeDeploy (deploy) のデプロイ成功を待ちたい（`aws deploy wait deployment-successful`） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| `dsql` のクラスター・ストリームの状態を待ちたい（`aws dsql wait cluster-active` 等） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| IAM のロール等の存在、Lambda 関数の作成・更新の完了を待ちたい（`aws iam wait role-exists` / `instance-profile-exists`、`aws lambda wait function-active-v2` / `function-updated-v2`、`aws lambda-web wait web-function-active`、`aws lambda-core wait runtime-version-active` 等） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| EMR・Kinesis・Lex V2 の状態を待ちたい（`aws emr wait cluster-running` / `step-complete`、`aws kinesis wait stream-exists`、`aws lexv2-models wait bot-locale-built` 等） | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |
| abuse-signal / account-access / agent-registry-control / arc-region-switch / b2bi / codeguru-reviewer / continuum / credentialbroker-control / ds / eventsv2 / glacier / imagebuilder / inspector2 / interconnect の wait を知りたい | cli-waiters | [references/cli-waiters/README.md](references/cli-waiters/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日を記載）:

- waiter の説明・Synopsis・Options・Examples: AWS CLI v2 command reference の `aws <service> wait` ページ（`https://docs.aws.amazon.com/cli/latest/reference/`、Markdown twin、取得 2026-12-02、CC BY-SA 4.0 / コードは MIT-0）
- waiter の照合: `boto/botocore` 1.44.15 の `waiters-2.json`（Apache-2.0）。照合のみでページに値は載せていない

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（コマンド例）は MIT-0
- botocore は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）

改変内容: 抜粋、トピック単位のページへの再構成、共通オプションと Global Options の省略、Markdown への変換。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
