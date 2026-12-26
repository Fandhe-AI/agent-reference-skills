# aws-lambda: ディレクトリ構成

SKILL.md から分けたディレクトリツリー（原文のまま）。

```text
skills/aws-lambda/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      <model>/                    # lambda（99）/ lambda-core（22）/ lambda-microvms（24）/ lambda-web（20）
        README.md                 # operation 一覧
        operations-N.md           # operation の入力・出力・エラー・IAM アクション・boto3 / CLI 名
        shapes-N.md               # データ型・エラー型
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      lambda.md                   # lambda: プレフィックスのアクション・リソース型・condition key
    overview/                     # 手書きガイド: 概要・クォータ・セキュリティ（README + 8）
    core-concepts/                # 手書きガイド: 仕組み・ライフサイクル・入門・サンプル（README + 10）
    programming-languages/        # 手書きガイド: Node.js / TypeScript / Python / .NET / Rust（README + 39）
    lambda-runtimes/              # 手書きガイド: ランタイム一覧・更新・非推奨（README + 6）
    customer-managed-runtimes/    # 手書きガイド: ランタイムイメージ・Runtime API・runtime / version / alias（README + 18）
    configuring-event-functions/  # 手書きガイド: 関数の設定（README + 26）
    invoking-event-functions/     # 手書きガイド: 同期・非同期呼び出し・ESM・関数 URL（README + 16）
    event-function-scaling/       # 手書きガイド: 同時実行・スケーリング（README + 4）
    monitoring-and-debugging/     # 手書きガイド: メトリクス・ログ・CloudTrail・X-Ray・Insights・デバッグ（README + 18）
    integrating-other-services/   # 手書きガイド: Kafka / MSK・API Gateway・DocumentDB・DynamoDB / Kinesis Streams・MQ・RDS・S3・SQS・SNS・Secrets Manager 等（README + 72）
    durable-functions/            # 手書きガイド: durable functions の概要・作成・設定・権限・暗号化・SDK・呼び出し・リトライ・一時停止・監視（README + 24）
    snapstart/                    # 手書きガイド: SnapStart の有効化・一意性・runtime hooks・監視・ベストプラクティス（README + 8）
    tenant-isolation/             # 手書きガイド: tenant isolation の有効化・呼び出し・コード内の tenant ID・監視（README + 6）
    managed-instances/            # 手書きガイド: Lambda Managed Instances（capacity provider・スケーリング・ログ・クォータ・トラブルシューティング・GPU 等）（README + 36）
    extensions/                   # 手書きガイド: Layers・Lambda Extensions・Extensions API・Telemetry API・Logs API（README + 17）
    troubleshooting/              # 手書きガイド: 設定・デプロイ・呼び出し・実行・ESM・ネットワークのトラブルシューティング・ベストプラクティス・サンプル（README + 8）
    development-tools/            # 手書きガイド: ローカル開発・IaC・CDK・GitHub Actions・Powertools・ワークフロー・テスト（README + 8）
    permissions/                  # 手書きガイド: 実行ロール・identity-based / resource-based ポリシー・クロスアカウント・ABAC・リソースと条件キー（README + 14）
    web-functions/                # 手書きガイド: Web Functions の仕組み・revision・endpoint・作成・デプロイ・ネットワーク・スケーリング・権限・暗号化・監視・CloudTrail・サンプル・テスト・トラブルシューティング（README + 28）
    microvms/                     # 手書きガイド: MicroVMs の仕組み・image・起動・ネットワーク・セキュリティ・暗号化・監視・連携（README + 16）
    security-governance-and-compliance/  # 手書きガイド: データ保護・暗号化・IAM・ガバナンス・コード署名・公開エンドポイント（README + 20）
    lambda-edge/                  # 手書きガイド: Lambda@Edge（CloudFront Developer Guide）の trigger・権限・関数の作成 / 削除・event structure・例・制限（README + 18）
```
