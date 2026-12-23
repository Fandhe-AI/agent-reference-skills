---
name: anthropic-prompt-eval
description: >
  Claude API (platform.claude.com) のプロンプトエンジニアリング・評価リファレンス。
  prompt engineering, XML タグ, few-shot, system prompts,
  モデル別プロンプティング（Opus 5.6 / Sonnet 5.6 / Fable 5.2 / Fable 5.1 / Fable 5 / Opus 5.5 / Opus 5 / Sonnet 5.5 / Sonnet 5 / Haiku 5.5）。
  evals, grading（LLM-graded 等）, jailbreak・prompt leak 対策, hallucination 低減,
  classification, ticket routing, commerce agent 等ユースケース実装。
user-invocable: false
---

# anthropic-prompt-eval

Claude API (platform.claude.com) — プロンプトエンジニアリング技法とモデル別プロンプティング差異、
評価設計・グレーディング・ガードレール、代表的なユースケース実装ガイドをカバーする公式リファレンス。

対象: 取得日 2026-12-23 時点の platform.claude.com/docs（モデル別ガイドは Fable 5.2 〜 Haiku 5.5、Opus 5.6 / Sonnet 5.6 を含む。system prompts は各モデルページの `## <date>` 見出しを再確認済みで最新は Opus 5.6 / Sonnet 5.6 の 2026-12-21）。prompt-engineering と test-evaluate は `.md` twin と本文比較済み。use-cases の各ガイドは要約収録で、コード例・モデル ID・差分のあった記述のみ照合（本文全体の照合はしていない）。`use-cases/classification.md` は原典が取得できず未更新（2026-08-07 時点のまま）。

Messages API・structured outputs・streaming など API 呼び出し自体の詳細は `anthropic-api-core` の領域。

## ディレクトリ構成

```text
skills/anthropic-prompt-eval/
  SKILL.md
  references/
    prompt-engineering/
      README.md
      overview.md
      claude-prompting-best-practices.md
      prompting-claude-fable-5-2.md
      prompting-claude-fable-5-1.md
      prompting-claude-fable-5.md
      prompting-claude-opus-5-6.md
      prompting-claude-opus-5-5.md
      prompting-claude-opus-5.md
      prompting-claude-opus-4-8.md
      prompting-claude-sonnet-5-6.md
      prompting-claude-sonnet-5-5.md
      prompting-claude-sonnet-5.md
      prompting-claude-haiku-5-5.md
    test-evaluate/
      README.md
      develop-tests.md
      handle-streaming-refusals.md
      increase-consistency.md
      mitigate-jailbreaks.md
      reduce-hallucinations.md
      reduce-latency.md
      reduce-prompt-leak.md
    use-cases/
      README.md
      overview.md
      classification.md
      commerce-agents.md
      content-moderation.md
      customer-support-chat.md
      legal-summarization.md
      system-prompts.md
      ticket-routing.md
  samples/
    README.md
    prompt-template-structure.md
    classification-prompt.md
    rag-summarization-prompt.md
    guardrails-prompts.md
    eval-rubric-workflow.md
    model-specific-prompting.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md`（`samples/` は直下の README.md）を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| プロンプト設計の基本技法（明確さ・例示・XML タグ・thinking・agentic systems）を知りたい | prompt-engineering | [references/prompt-engineering/README.md](references/prompt-engineering/README.md) |
| Fable 5.2 / Fable 5.1 / Fable 5 / Opus 5.6 / Opus 5.5 / Opus 5 / Opus 4.8 / Sonnet 5.6 / Sonnet 5.5 / Sonnet 5 / Haiku 5.5 のモデル別プロンプティング差異・移行方法を知りたい | prompt-engineering | [references/prompt-engineering/README.md](references/prompt-engineering/README.md) |
| 成功基準の定義・評価（evals）の構築・code-graded / LLM-graded の使い分けを知りたい | test-evaluate | [references/test-evaluate/README.md](references/test-evaluate/README.md) |
| streaming refusals の検知と復旧（stop_details・fallback・Haiku 5.5 の制約）・出力一貫性の向上・jailbreak / prompt injection / hallucination / prompt leak / latency への対策を知りたい | test-evaluate | [references/test-evaluate/README.md](references/test-evaluate/README.md) |
| classification・content moderation・customer support chat・legal summarization・ticket routing の実装ガイドを知りたい。commerce agent（shopping / merchant agent の blueprint）を知りたい | use-cases | [references/use-cases/README.md](references/use-cases/README.md) |
| モデル別のリリースノート（claude.ai / iOS / Android）のシステムプロンプトを知りたい | use-cases | [references/use-cases/README.md](references/use-cases/README.md) |
| 典型的な使い方を知りたい（プロンプトテンプレート構成, classification + eval, 要約, ガードレール, eval rubric, モデル別調整例） | samples | [samples/README.md](samples/README.md) |
