---
name: anthropic-claude-code-deploy
description: >
  Claude Code デプロイ 2.1.358。/eval-builder、Agent Proxy、
  Bedrock、Vertex AI(Agent Platform)、Claude Models on Google Cloud、Microsoft Foundry、Claude Platform on AWS、Claude apps/LLM gateway、
  GitHub Actions(claude-code-action)、GitLab CI/CD、GHES、Code Review(REVIEW.md)、PR Steward、Claude Approvals、/ship、/code-review、ultrareview、Slack→Claude Tag、customHeadersHelper、headless、devcontainer、self-hosted environments
user-invocable: false
---

# anthropic-claude-code-deploy

Claude Code (code.claude.com) を組織にデプロイする際のクラウドプラットフォーム連携・gateway・CI/CD・非対話実行環境のリファレンス。

Messages API を直接クラウドプラットフォームで呼ぶ場合は `anthropic-api-core` の platforms、CLI 本体の使い方・設定は `anthropic-claude-code`、権限・セキュリティ・エンタープライズ管理は `anthropic-claude-code-admin` を参照（本スキルはデプロイ経路、CI/CD 統合、GitHub PR エージェントの Claude Ship を担当）。

## 対象バージョン

出典は code.claude.com の各ページの `.md` twin と changelog（取得日 2026-12-23、Claude Code 2.1.357 時点。各ページ先頭コメントに `last verified` を記載）。2.1.341 より後の changelog 項目を基準に追従した。公式ドキュメントは版管理されないため旧版本文との diff ではなく、最新の twin とスキル本文の突き合わせ。ページ全文の再転記はしていない。2026-12-26 に `headless`・`github-actions`・`code-review-costs`・`code-review-pull-requests` の一部の項目を反映し 2.1.358 に合わせた（2.1.358 の変更は Windows の auto mode の判定で、本スキルの収録範囲外）。反映の深さは次の 3 区分 (どれにも入れていない公式ページは区分の後に記す)。

- **公式と突き合わせて更新**（該当節のみ）: cloud-platforms の全ページ（`claude-models-on-google-cloud-anthropic-managed` は新規）、`claude-apps-gateway` / `-config` / `-deploy`、`llm-gateway-protocol` / `-rollout`、`code-review` / `-local` / `-setup` / `-troubleshooting`、`eval-builder`（新規）、`self-hosted-environments` / `-deploy` / `-reference`、`self-hosted-agent-proxy` 系 8 ページ（新規、public beta・Linux。要点のみで、CA 作成スクリプト・systemd unit・egress ルールは公式ページ参照）。
- **変更点の追記のみ**（`last verified` は据え置き）: `code-review-costs`、`code-review-pull-requests`、`code-review-customize`、`github-enterprise-server`、`github-actions`、`slack`、`ultrareview`、`headless`、`cloud-environments`、`self-hosted-environments-configuration`、`self-hosted-environments-identity`。
- **未追従**: `claude-apps-gateway-on-aws` / `-on-gcp` / `-spend-limits`、`gateways`、`llm-gateway`、`llm-gateway-connect`、`code-review` 以外の CI ページ（`github-actions-cloud-providers`、`gitlab-ci-cd`）、`devcontainer`、`self-hosted-environments-quickstart` / `-testing`。

`claude-ship` カテゴリ（`claude-ship`、`pr-steward*`、`approvals*`、`ship-command*` の 15 ページ）は 2026-12-26 に要点をまとめて新規収録した。PR Steward と Claude Approvals は public beta（Team / Enterprise）。収録していないページは `claude-tag`（claude.com へ転送）。

## ディレクトリ構成

```text
skills/anthropic-claude-code-deploy/
  SKILL.md
  references/
    cloud-platforms/
      README.md
      amazon-bedrock.md
      claude-models-on-google-cloud-anthropic-managed.md
      claude-platform-on-aws.md
      google-vertex-ai.md
      microsoft-foundry.md
    apps-gateway/
      README.md
      claude-apps-gateway.md
      claude-apps-gateway-config.md
      claude-apps-gateway-deploy.md
      claude-apps-gateway-on-aws.md
      claude-apps-gateway-on-gcp.md
      claude-apps-gateway-spend-limits.md
    llm-gateway/
      README.md
      gateways.md
      llm-gateway.md
      llm-gateway-connect.md
      llm-gateway-protocol.md
      llm-gateway-rollout.md
    cicd/
      README.md
      code-review.md
      code-review-costs.md
      code-review-customize.md
      code-review-local.md
      code-review-pull-requests.md
      code-review-setup.md
      code-review-troubleshooting.md
      eval-builder.md
      github-actions.md
      github-actions-cloud-providers.md
      github-enterprise-server.md
      gitlab-ci-cd.md
      slack.md
      ultrareview.md
    claude-ship/
      README.md
      claude-ship.md
      pr-steward.md
      pr-steward-setup.md
      pr-steward-pull-requests.md
      pr-steward-security.md
      pr-steward-troubleshooting.md
      approvals.md
      approvals-setup.md
      approvals-pull-requests.md
      approvals-github-rules.md
      approvals-policy.md
      approvals-classifiers.md
      approvals-troubleshooting.md
      ship-command.md
      ship-command-troubleshooting.md
    headless-environments/
      README.md
      cloud-environments.md
      devcontainer.md
      headless.md
    self-hosted-environments/
      README.md
      self-hosted-agent-proxy.md
      self-hosted-agent-proxy-credentials.md
      self-hosted-agent-proxy-data.md
      self-hosted-agent-proxy-deploy.md
      self-hosted-agent-proxy-hooks.md
      self-hosted-agent-proxy-reference.md
      self-hosted-agent-proxy-setup.md
      self-hosted-agent-proxy-troubleshooting.md
      self-hosted-environments.md
      self-hosted-environments-configuration.md
      self-hosted-environments-deploy.md
      self-hosted-environments-identity.md
      self-hosted-environments-quickstart.md
      self-hosted-environments-reference.md
      self-hosted-environments-testing.md
  samples/
    README.md
    github-actions-workflow.md
    github-actions-bedrock-vertex.md
    gitlab-ci.md
    devcontainer.md
    code-review-automation.md
    code-review-plugin-workflow.md
    ultrareview-ci.md
    self-hosted-runner-quickstart.md
    self-hosted-runner-image.md
    self-hosted-runner-kubernetes.md
    self-hosted-runner-docker-compose.md
  scripts/
    README.md
    cloud-env-setup.md
    gateway-setup.md
    cicd-setup.md
    self-hosted-environments-setup.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md`（`samples/` `scripts/` は直下の README.md）を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| Amazon Bedrock / Google Cloud Agent Platform (Vertex AI) / Microsoft Foundry / Claude Platform on AWS / Claude Models on Google Cloud (Anthropic managed) 経由で Claude Code を実行する設定・認証・IAM を知りたい | cloud-platforms | [references/cloud-platforms/README.md](references/cloud-platforms/README.md) |
| Claude apps gateway（自己ホスト gateway）の設定・デプロイ・AWS/GCP 実例・spend limits を知りたい | apps-gateway | [references/apps-gateway/README.md](references/apps-gateway/README.md) |
| サードパーティ LLM gateway 経由のルーティング・接続・protocol・組織向けロールアウトを知りたい | llm-gateway | [references/llm-gateway/README.md](references/llm-gateway/README.md) |
| GitHub Actions（claude-code-action）/ GitHub Enterprise Server / GitLab CI/CD への統合を知りたい | cicd | [references/cicd/README.md](references/cicd/README.md) |
| Code Review の概要、Owner 向けセットアップ（GitHub App・review level・Review runs）、REVIEW.md / CLAUDE.md によるカスタマイズを知りたい | cicd | [references/cicd/README.md](references/cicd/README.md) |
| PR 上の Code Review findings の読み方・comment command（@claude review always 等）、コストと spend limit、トラブルシュートを知りたい | cicd | [references/cicd/README.md](references/cicd/README.md) |
| ローカル /code-review、/eval-builder による評価、ultrareview（claude ultrareview・--post・非対話実行）を知りたい | cicd | [references/cicd/README.md](references/cicd/README.md) |
| Claude Ship の設定、PR Steward（自動修正 push）の導入・操作・権限・トラブル対処を知りたい | claude-ship | [references/claude-ship/README.md](references/claude-ship/README.md) |
| Claude Approvals の `.claude/approvals.yml`・classifier・GitHub ルールとの関係・`/claude-approvals` を知りたい | claude-ship | [references/claude-ship/README.md](references/claude-ship/README.md) |
| `/ship` `/steward` で PR を開き・監視する手順とトラブル対処を知りたい | claude-ship | [references/claude-ship/README.md](references/claude-ship/README.md) |
| 終了した旧 Slack 連携（Claude Code in Slack）と Claude Tag への案内を知りたい | cicd | [references/cicd/README.md](references/cicd/README.md) |
| headless mode でのプログラム実行、cloud environments のペア環境設定、devcontainer 導入を知りたい | headless-environments | [references/headless-environments/README.md](references/headless-environments/README.md) |
| 自己ホストインフラで Claude Code cloud session を実行する runner 構成・identity 検証・本番デプロイ・end-to-end テスト・self-hosted Agent Proxy（認証情報・request hook）を知りたい | self-hosted-environments | [references/self-hosted-environments/README.md](references/self-hosted-environments/README.md) |
| 典型的な使い方を知りたい（GitHub Actions ワークフロー、Bedrock/Vertex OIDC 連携、GitLab CI/CD、devcontainer、code review 自動化・code-review plugin ワークフロー・ultrareview の CI 実行、self-hosted runner のクイックスタート/イメージ/Kubernetes/Docker Compose） | samples | [samples/README.md](samples/README.md) |
| クラウド環境変数・gateway・CI/CD・self-hosted environments のセットアップコマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
