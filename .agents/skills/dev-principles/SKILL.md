---
name: dev-principles
description: "設計・実装・レビューで使う開発原則の索引（pstack 由来・6 ツール中立に書き直し）。場面に合う原則だけを references から読み、判断に反映する。「原則を確認して」「設計の原則」「どの原則が当てはまる」で使用。計画は create-plan、実装は implement-issue、レビューは implement-review を参照。"
argument-hint: "[場面 | 原則名]"
user-invocable: true
model: sonnet
---

# dev-principles

設計・実装・レビューの判断に使う開発原則の索引。本文は群ごとの `references/` にあり、場面に合う原則の節だけを読む。

## 使い方

起動時に渡された文字列（場面や原則名）を引数とする。無ければ、いま行う作業の場面（設計・実装・レビュー・デバッグ等）を確かめる。

## フロー

1. 場面を特定する。何を決める・直す・確かめる作業かを 1 文にする。
2. 下の索引から、読む場面が合う原則を選ぶ。複数あってよい。採否が「採らない」の原則は根拠にしない。
3. `references/<群>.md` を全文では読まない。見出しを grep して、該当節だけを offset/limit で読む。
4. 規範を判断へ反映する。適用した原則の名前と、それで変えた判断を報告に書く。

## 原則の索引

採否の「条件付き」は、節の「採らない部分と理由」と適用条件を読んでから使う。

| 原則 | 群 | 採否 | 読む場面 | 参照 |
|------|----|------|---------|------|
| laziness-protocol | core | 採る | 抽象化・層を足したくなった。差分の大きさを評価する | `references/core.md#laziness-protocol` |
| foundational-thinking | core | 採る | ロジックの前に型・データ構造・作業順・共有状態を決める | `references/core.md#foundational-thinking` |
| redesign-from-first-principles | core | 採る | 既存の設計に新しい要件を取り込む | `references/core.md#redesign-from-first-principles` |
| attack-the-premise | core | 採る | 同じ前提の修正が同じゲートで 2 回落ちた | `references/core.md#attack-the-premise` |
| subtract-before-you-add | core | 条件付き | 追加・書き直しの順序を決める（削除を先に） | `references/core.md#subtract-before-you-add` |
| minimize-reader-load | core | 採る | 追いにくいコードを整える。層と可変状態を数える | `references/core.md#minimize-reader-load` |
| outcome-oriented-execution | core | 条件付き | 段階の境界がある計画済みの書き直し・移行 | `references/core.md#outcome-oriented-execution` |
| experience-first | core | 採る | プロダクト・利用者体験・機能範囲のトレードオフ | `references/core.md#experience-first` |
| exhaust-the-design-space | core | 条件付き | 前例の無い設計判断。2〜3 案を比べる | `references/core.md#exhaust-the-design-space` |
| build-the-lever | core | 条件付き | 自明でない作業。再実行できる道具で行う・証明する | `references/core.md#build-the-lever` |
| model-the-domain | architecture | 採る | 状態を持つロジック。分岐が増え続ける | `references/architecture.md#model-the-domain` |
| boundary-discipline | architecture | 条件付き | 検証・エラー処理・アダプタ。境界と純粋関数の分け方 | `references/architecture.md#boundary-discipline` |
| type-system-discipline | architecture | 条件付き | 型付きの範囲で型・署名を設計する | `references/architecture.md#type-system-discipline` |
| make-operations-idempotent | architecture | 採る | クラッシュ・再試行の中で走る操作を設計する | `references/architecture.md#make-operations-idempotent` |
| migrate-callers-then-delete-legacy-apis | architecture | 条件付き | 内部 API を置き換える。旧 API を同じ波で消す | `references/architecture.md#migrate-callers-then-delete-legacy-apis` |
| separate-before-serializing-shared-state | architecture | 採る | 並行する書き手が同じファイル・ブランチ・キーに書く | `references/architecture.md#separate-before-serializing-shared-state` |
| prove-it-works | verification | 採る | 作業を終えて完了を宣言する前。実物で確かめる | `references/verification.md#prove-it-works` |
| fix-root-causes | verification | 採る | デバッグ。症状から最初に誤った場所へ遡る | `references/verification.md#fix-root-causes` |
| sequence-verifiable-units | verification | 採る | 一括の編集・移行。コミットと PR の積み方 | `references/verification.md#sequence-verifiable-units` |
| test-behavior-not-implementation | verification | 採る | テストを書く・変える・残す | `references/verification.md#test-behavior-not-implementation` |
| explain-the-number | verification | 条件付き | 計測した数値を信じる・報告する・それで動く前 | `references/verification.md#explain-the-number` |
| guard-the-context-window | delegation | 採る | 大きな出力・長いファイル・分散の計画で context が埋まる | `references/delegation.md#guard-the-context-window` |
| never-block-on-the-human | delegation | 条件付き | 承認済みの範囲内で、元に戻せる判断を確認すべきか迷った | `references/delegation.md#never-block-on-the-human` |
| encode-lessons-in-structure | meta | 条件付き | 同じ指示・訂正を 2 回目に書こうとしている | `references/meta.md#encode-lessons-in-structure` |

## 規約との関係

対象リポジトリの規約（CLAUDE.md・AGENTS.md 等）があれば、それを優先する。原則は、承認フロー・完了の検証・セキュリティの確認・フック回避の禁止を緩める根拠にしない。

## 検証

- 報告に、適用した原則の名前と、それで変えた判断があるか。
- 採否が「採らない」の原則や、「採らない部分」を根拠にしていないか。

## 注意事項

- 原則は判断の材料であり、機械的な規則ではない。迷ったら、対象リポジトリの規約のうち厳しい側に合わせる。
- 出典の文章は翻訳・改変したもので、原典の全文ではない。原典の URL は各節の「原典」にある。

## sandbox 環境での実行

このスキルは sandbox 環境で実行できる。ネットワーク越しの操作を行わず、ユーザー指定の引数を含めてワークスペース外への書き込みも行わない。

## 出典

出典と MIT ライセンスの全文: `references/third-party-notices.md`
