# サーバー側委譲・merge-guard hook・クライアント側自動マージの設計（導入）

本書は [automerge-design.md](../automerge-design.md)（索引）から分けた主題別ファイル。自動マージのサーバー側委譲と merge-guard hook を採らない理由、クライアント側自動マージの設計の項 1・2を置く。他のファイルの節を指すときはファイル名と節名で書く。

### 自動マージのサーバー側委譲と merge-guard hook（deny 専用・best-effort）

**クライアント側の自動マージは `autoMerge: true` + `externalChecks` 確定（全 App の信頼済み context 宣言込み）の opt-in ランでのみ実行する**（次節「クライアント側自動マージの設計」参照。opt-out 既定ではマージしない。auto-merge の予約（arm）は提供しない）。以下は hook ベースのマージ認可とクライアント側 arm を採らない理由である（opt-in のマージは monitor 出力のマージ経路からの分離と G0 サーバー側強制の実測で成立させる。次節参照）。「host が発行する grant（正規マージコマンド全文 = `expectedCommand`）を hook が完全一致で照合する allow 経路」では「未承認マージを許可しない証明可能な境界」を作れない。この基盤は `agent()` 単位のツール allowlist・credential 分離を提供せず、**未信頼のレビュー本文を読む monitor エージェントも merge-exec と同じ Bash・`gh` 認証・FS を共有する**。monitor は Bash を持ち通常のファイル作成も hook を通るため、`gh pr view` で HEAD を取得 → 任意 nonce で `grant-<pr>.json` を自作 → その `expectedCommand` を実行できる（**grant 偽造**）。この基盤には hook 専用の秘密注入経路がなく（`settings.json` の env はセッション全体 = subagent の Bash 含めて共有）、**hook が検証でき subagent が読めない鍵を持てない**ため、署名 / MAC による偽造防止も実装不能。よって偽造不能なマージ認可を hook で検証することは原理的に不可能である。

「agent ベースの precheck（autoMergeArmable）+ hook の `gh pr merge <n> --auto --squash` carve-out + 専用 arm エージェント」によるクライアント側 arm も、次の 3 点の欠陥があるため**採らない**:

1. **carve-out の認可欠陥**: hook の carve-out はランの `autoMerge` 設定・precheck 結果・agent の役割と一切結び付かず、共有 `gh` 認証を持つ**任意の subagent に任意 PR の arm を許可**してしまう。プロンプトインジェクションを受けた monitor 等が `autoMerge: false` の opt-out ランでも arm できる。
2. **precheck の自己申告**: `autoMergeArmable` は agent の構造化出力を認可根拠にしており、誤認・捏造で全フィールドが安全側の値になり得る。この基盤は host が `gh` を直接実行できないため、ホスト決定的コードによる実測はそもそも実装不可能。
3. **「予約のみ」前提の虚偽**: `gh pr merge --auto` は対象 PR が既に全要件を満たしていれば**即時マージ**する。「予約のみで即時マージしない」という hook コメント・arm プロンプトの前提は成立しない。

いずれも「権限分離できない基盤では、境界を実装できるまで自動マージを無効化する」という原則へ立ち返る根拠である。したがって:

- **クライアント側の自動マージは opt-in（`autoMerge: true` + `externalChecks` 確定 + 全 App の信頼済み required check context 宣言（`{"app", "context"}` の組。文字列だけの要素は起動時エラー、context の無い宣言は fail-closed））でのみ実行**: opt-out（既定）では新規マージ経路を開かない（recoveryOnly 機構により `ready` 到達時は回復専用経路へ固定。merge-exec は `gh pr merge` を出力しない）。opt-in 判定はホストの決定的コード（args パース）のみ。opt-in の実マージは「monitor 出力のマージ経路からの分離 + G0 サーバー側強制の実測」を前提とする（次節「クライアント側自動マージの設計」参照）。
- **grant / canary / branch-protection ランタイムゲート・precheck / arm / hook carve-out は用意しない**（grant と precheck 出力は偽造可能で allow の根拠にならず、carve-out は認可と結び付かない全 subagent への開放になる）。opt-in ランでもこれらは使わない。
- **merge-guard hook は deny 専用**（`server-side-auto-merge.md` の「merge-guard hook」）。**承認境界ではなく、迂回可能な best-effort の攻撃面削減**にすぎない。hook を導入したリポでは subagent の `gh pr merge` が deny されるため、opt-in のクライアント側マージと hook は併用できない。
- opt-out ランの PR はマージ可能状態の `blocked` で停止し、マージは **GitHub 上で人間が行う**か、`server-side-auto-merge.md` の**サーバー側 auto-merge workflow** が行う。

### クライアント側自動マージの設計（重要）

opt-in ランのクライアント側マージは、未信頼のレビュー本文を読む monitor の虚偽出力による未承認マージ誘導に対して次の 3 層で対処する:

1. **monitor 出力のマージ経路からの完全分離**: monitor が返す `ready` / `headSha` はマージ経路の入力に一切使われない。`ready` は merge-exec をいつ起動するかというタイミングにのみ影響し（虚偽 `ready` の効果は merge-exec の空振り 1 回に限られる）、`headSha` は診断用の記録にすぎない。merge-exec のプロンプトに渡るのはホスト導出の boolean（allowMerge）と args 由来の検証済み値のみである。
2. **merge-exec の自己取得再検証**（#603 第 6 弾以降、3 の G0 を含む検証の手順はプロンプトではなく `scripts/merge-gate.sh` が持ち、判定語を封筒で返す。ホストは `merged: true / reason: merged` の受理前に封筒を照合する。マージの実行は merge-exec がプロンプトのコマンド形で行う。`references/script-trust-state-merge-gate.md` の第 6 弾の節）: マージ判定に使う HEAD sha・チェック状態別件数・未解決スレッド件数・外部チェック起動は、未信頼テキスト（レビュー本文・Issue 本文・チェック名）を一切読まない merge-exec が `gh` の enum / 件数出力から自ら取得する。マージは自己取得 sha による `--match-head-commit` 付き squash merge のみ（照合とマージの間の push 競合や誤った sha の代入はサーバー側で拒否される）。
