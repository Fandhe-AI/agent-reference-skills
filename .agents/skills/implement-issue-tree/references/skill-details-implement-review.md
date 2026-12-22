# Step 4・5・5.5 実装・Review・PR 作成

`skill-details.md` から分けた主題別ファイル。Step 4 実装の手順・Step 5 Review・Step 5.5 PR 作成の全文。 逐語で移した原文で、「前掲」「後述」などは移動前の位置関係を指す。

## Step 4 実装の手順（全文）

末端の実装イシューを post-order DFS 順を優先度として空きスロットへ貪欲投入し、最大 `parallel`（既定 3）件まで並列実行する。各 implement / fix エージェントは**独立した git worktree** で隔離実行されるため、並列でもブランチ・working copy が衝突しない。

**ここでは push も PR 作成も行わない**。CI リソース節約のため、Review 通過後にまとめて 1 回だけ push・PR 作成する設計になっている。

各イシューの処理内容（Step 3 で立案した計画に従って実装する）:
0. **worktree routing ガード**（最初に実行）: `git remote get-url origin` とイシュータイトル照合でカレント worktree が正しいリポ・イシューに配置されているか確認する
0b. **既存 PR・リモートブランチを確認する**（中断再開・重複 PR 防止）:
   - 0b-a（open PR 検索）: `gh pr list --state open` でイシュー番号に対応する open PR が既に存在するか確認する。見つかれば新規 PR を作らずそのブランチを取得して続きから作業し、そのブランチ名を返す（PR 番号は返さない。同じブランチの open PR は後続の PR Create フェーズが再検出して再利用する）。**手順 2 のブランチ作成はスキップする**（`origin/<base>` から `checkout -B` し直すとその PR のコミットを失うため）
   - 0b-b（リモートブランチ再利用）: open PR が見つからない場合、`git ls-remote --heads origin` でイシュー番号を含むリモートブランチ（命名規約: `<type>/<N>-<short-name>`）が残っていないか確認する。「push 成功・PR 作成失敗」で残ったブランチを検出し、`git fetch origin <branch> && git checkout -B <branch> origin/<branch>` で取得して push 済みコミットを保持したまま続きを実装する（`origin/<base>` から新規作成し直さない）。branch 名として返し、prNumber は 0 のまま（PR は後続の PR Create フェーズが作成）
   - 0b-c: open PR もリモートブランチも存在しない場合のみ手順 1・2 で新規ブランチを作成する
1. 隔離 worktree で `git status` が clean か確認し、差分があれば作業せず失敗を返す
2. （0b-a で既存 open PR のブランチを取得した場合・0b-b でリモートブランチを再利用した場合はスキップ）指定ブランチ（デフォルト: `main`）から作業ブランチを作成する（並列時のブランチ名衝突を防ぐためブランチ名にイシュー番号を含める）
3. **渡された計画に従って実装する**（計画立案は Plan フェーズで完了済み）。実装は対象リポジトリの delegation ルール・専門サブエージェントがあればそれに従い役割単位で委譲する

   コメント方針（実装時）:
   - コメントは役割・契約・理由（コードから読めない why）だけを短く書く。経緯（旧実装・修正の巡・レビュー指摘）はコミット・PR 本文へ書く
   - 目安は doc 本文 5 行・ファイル冒頭 15 行・関数内 3 行。超える詳細は references / docs へ移し、コメントには 1 行の参照を残す
   - 編集した関数・型の doc とその中のコメントに経緯や目安超えがあれば、同じ変更で規約に合わせて縮める。編集していない箇所へは広げない（差分を膨らませない）
   - 対象リポジトリに `.claude/rules/code-comment-style.md`（`init-claude` が配備）があればその規約に従う。無ければ上の要点に従う

4. 対象リポジトリの CLAUDE.md・rules・テスト実行規約に従いビルド・lint・テストを通す。テストが失敗した場合は根本原因を調査してから修正する（対象リポジトリに `.claude/rules/debugging.md` が存在する場合はその4フェーズを順に踏む。存在しない場合も同じ方針〔調査→分析→仮説→修正〕を踏む。同一箇所で3回失敗したらアーキテクチャ問題と判断し、該当イシューを `blocked` として記録してユーザーに状況を報告する）
4b. **opt-in テスト宣言がある場合のみ**: 宣言コマンドごとに実行前確認（対象リポジトリで定義されたテスト入口か）→ 単一コマンドとして実行（`sh -c` / `eval` 禁止）→ 結果（`pass` / `fail` / `not-run`）を報告する。実行していないものを `pass` と報告してはならない（前掲「opt-in テストの宣言」節参照）
5. 実装後に OWASP Top 10 観点でセキュリティチェックを実施する（API キーのハードコード・インジェクション等）。問題が見つかった場合は修正してから次へ進む
6. 実装が完了したら `create-commit` スキルに従い Conventional Commits で**計画の単位ごとに**コミットする（バグ修正は失敗テストを先に。フックが赤いテストを拒むときは 1 コミットにまとめ失敗の証拠を本文へ）。実装の原則（dev-principles の 4 原則。導入されていれば参照）は手順 3 の直後に IMPL_PRINCIPLES として渡す。
   コミット前に対象リポの commitlint 設定（`commitlint.config.*` / `.commitlintrc*` / `package.json` の
   `commitlint` フィールド）を**読み取って** `type-enum` / `scope-enum` を確認し、許可された値のみを使う。
   該当する scope が無ければ scope ごと省略する（`feat: 実装内容`）。**scope にイシュー番号を置かない**
   （`scope-enum` を設定したリポでは必ず落ち、Review 3 巡を消費した後の push で初めて検出される）。
   イシューとの紐付けは footer の `Refs #<N>` と PR 本文の `Closes #<N>` で行う。
   push 前 base 最新化ゲート（Step 5・Merge ループの fix）で作る base 取り込みマージコミットの subject も同じ手順で type / scope を決める（固定の `chore:` は `type-enum` / `scope-enum` を持つリポの commit-msg hook に拒否される。拒否されたら `git merge --abort` して push せず fail-closed）
7. **push・PR 作成はここでは行わない**。ローカルブランチにコミットを積んだら、まず `git status --porcelain --untracked-files=no` の出力が空であること（追跡ファイルに未コミットの変更が無いこと。未追跡ファイルは対象外）を確かめる。空でない（またはコマンドが失敗した）ときは `git add -u` で追跡ファイルの変更だけを加え、手順 6 と同じ規約で追加のコミットとして積む（既存コミットの amend はしない。積めなければ変更を残したまま進み summary に書く。失敗にはしない）。そのあと `git checkout --detach` でブランチを worktree から外して終了し、後続の Review フェーズへ渡す（Review の fix は隔離された別 worktree で detached HEAD のまま作業・コミットし、コミット後にだけブランチへ `git checkout --no-guess` で付けて `git merge --ff-only` で先端を進め、直ちに detach する。ブランチを checkout 中の worktree が残っていると付けられず `commitFailed` で終わる）

```bash
# 作業ブランチ作成例（並列時の衝突回避のためイシュー番号を含める）
git fetch origin && git checkout -B feat/<N>-<short-name> origin/<base-branch>

# 実装コミット（push しない）
# scope はイシュー番号ではなく変更対象のモジュール・ディレクトリ名。
# 対象リポの commitlint の scope-enum に該当する値が無ければ scope ごと省略する。
git commit -m "$(cat <<'EOF'
feat(<module>): 実装内容

Refs #<N>
EOF
)"
# → push・PR 作成は Review 全通過後に行う
```

## Step 5 Review（全文）

Implement 完了後・push 前に、worktree 隔離で独立 Review エージェントを起動してローカル diff をレビューする。**push・PR 作成は行わず**、ローカルコミットだけを対象にレビューする。Review エージェントは**修正を行わず判定のみ**を担う。

**CI リソース節約の目的**: Review が収束失敗した場合は push も PR 作成も行わないため、CI が一切起動しない。fix のたびに push → CI 実行を繰り返すコストを削減する。

レビューは以下の2段階で実施する。

**①仕様準拠レビュー**（先に実施）:
- イシューの要件・受け入れ条件を充足しているか確認する
- out-of-scope の実装が混入していないか確認する
- Plan フェーズの計画どおりに実装されているか確認する

**②コード品質レビュー**（①通過後に実施）:
- 可読性・重複・設計（アーキテクチャ準拠・命名規則）を確認する
- OWASP Top 10 セキュリティ（API キーのハードコード・インジェクション・認証認可等）を確認する

詳細は `implement-review` スキルを参照。

**③セキュリティ専用の Review**（`args.securityReview` を有効にしたときだけ。既定は無効）: 上の Review とは別のエージェントを各ラウンドで並列に起動し、同じ worktree 隔離・同じ比較基準と差分で、セキュリティ（認証・認可・入力検証とインジェクション・秘密情報と個人情報の露出・権限境界・OWASP Top 10）だけを見る。対象リポジトリの CLAUDE.md・rules・専門サブエージェントにセキュリティレビューの手順・観点があればそれに従う。互いの結果は見せない。返却は通常の Review と同じスキーマで、ホストが両方を合わせる（どちらかが `blocked` なら `blocked`、どちらかが `needs-fix` なら通らず fix へ指摘のある側の指摘をすべて渡す、`highestSeverity` は高い方）。以下の判定（最終ラウンドの Low の扱いを含む）は合わせた結果に当てる。PR 作成時（Step 5.5）と Merge ループの base 取り込みで行うコンフリクト解消には足さない: どちらも通常の Review を通さず push 後の CI・外部チェック・monitor が検証する既存の設計で、取り込む差分は base 側のレビュー済みのコミットとその解消であり、セキュリティだけ push 前のレビューを課すと 2 つの Review の対象が食い違うため。片方の Review エージェントが例外で終了した場合は、両方の決着を待ってから使い捨て worktree を台帳へ記録し（例外を投げた側はパス不明の 1 件として計上する）、通常の Review 単独の例外と同じ経路（そのイシューを `failed` で終える。fix へは進まない）で伝える。StructuredOutput 欠落（`null`）は従来どおり無効な結果として指摘あり扱いになる。

レビュー条件:
- `git checkout --detach <branch>` でローカルブランチを detached HEAD として取得する（`origin/<branch>` は push 前のため存在しない）
- レビュー直前に `git fetch origin <base-branch>:refs/remotes/origin/<base-branch>` を **必ず 1 回実行**して比較基準を最新化する（ref の存在有無で分岐しない）。**保存先を明示した refspec を使う** — `git fetch origin <base-branch>` のように取得元だけを与えた形は `FETCH_HEAD` を更新するだけで `refs/remotes/origin/<base-branch>` の作成・更新を保証せず、fetch 成功後の解決に失敗して実施可能なレビューを `blocked` で落とす
- `git diff origin/<base-branch>...HEAD` でローカル diff を確認する（`origin/<base-branch>`（直前に取得し直した remote-tracking ref）が比較基準。3 点ドットのため比較点は `merge-base(origin/<base-branch>, HEAD)` ＝ブランチの分岐点に固定され、以降ラン中に origin が進んでも比較点は不変。既存 ref があっても古ければ merge-base が実際の分岐点より手前に落ち、base 側の無関係なコミットが差分へ混入するため「ref があること」を新しさの根拠にしない。fetch に失敗した場合、および fetch 後も解決できない場合はレビューを実施せず `state: "blocked"` / `highestSeverity: "none"` で fail-closed 終端する。`blocked` は環境要因でレビュー自体が実施不能だったことを表す専用状態で、コード指摘を表す `needs-fix` とは呼び出し元の扱いが異なり fix エージェントを起動せず即座に終端する — `needs-fix` / `critical` は使わない。無関係なコードへの修正試行で修正予算を消費させないため）
- **Low（要改善）含む指摘が 1 件でも `needs-fix`**。指摘なしなら `ok`

`ok` の場合は push + PR 作成（Step 4.5）を経て Merge ステップへ進む。`needs-fix` の場合は fix エージェントで**ローカルに再コミット**し再レビューする（push しない）。**Review は最大 3 回**実施し（Review が読了トークン `promptToken` を返し忘れた〔欠落。不一致は除く〕ときは、failed にせず同じラウンドを 1 回だけ呼び直す。回数に数えず 1 issue で 1 回まで。詳細は references/script-trust-prompt.md の「プロンプトの取得」節）、最終回（残り 0 回）の `needs-fix` では再レビューできないため fix を行わず収束失敗とする（修正後に必ず再レビューする原則を守るため。fix は実質最大 2 回）。3 回で収束しない場合は**push も PR 作成も行わず** `blocked` として記録して次のイシューへ進む。この `blocked` は残置 worktree・branch・最終指摘をレポートへ集約し（references/report-format.md 参照）、再実行時は Recover（継続/破棄）→ 通常 Implement 経路から再着手する（`pr: 0` のため monitoring 再開ではない。詳細は references/recovery/resume-flow.md）。

依存ブロックの再判定について: 下流イシューが前提イシューの `blocked`（本節の Review 非収束等）で連鎖ブロックされても、スケジューラは各周回で保留状態を維持し、**halt 発生前に限り**、前提がラン中に外部完了（人手マージ・クローズ）した場合は同一ラン内で下流を再判定する。halt 後の外部完了検知はプローブ・状態記録のみで新規着手には反映されず、次回ランで反映される（詳細は Step 8 参照）。

Review / Merge の fix は `fixCount`（上限 `args.maxFixes`。既定 6）を共有する。base とのコンフリクト（`mergeable: CONFLICTING`）解消は `fixCount` を消費せず、独立予算の `baseMergeCount`（上限 `maxBaseMerges`。既定 3）で管理される。

## Step 5.5 PR 作成（全文）

Review が全通過（`ok`）した後にのみ実行する。この push が CI トリガーになる（push は 1 回のみ）。

```bash
# Review 通過後にはじめて push する（CI がここで起動する）
git push origin <branch>

# PR 作成（Closes でイシューと紐付け）
gh pr create \
  --base <branch> \
  --title "feat: イシュータイトル" \
  --body "$(cat <<'EOF'
## Summary
- 実装内容の要約

Closes #<N>
EOF
)"
```

opt-in テスト宣言がある場合、body には Closes 行に続けて「## opt-in テスト実行記録」節（コマンドごとの機械可読マーカー行を含む。マーカーは push する HEAD sha を束縛する書式。前掲「opt-in テストの宣言」節参照）も追記する。この push 前に、base 取り込み後の現在の HEAD に対して宣言テストを再実行する（Implement 時点の結果は base 取り込みで陳腐化し得るため転記しない）。宣言が無ければ本節・再実行手順とも出力されない。

**既存 open PR の再利用:** push 成功後・`gh pr create` の前に、このブランチに対する open PR が既に存在しないかを `gh pr list --state open --head <branch> --json number,baseRefName,headRefOid` で必ず確認する。中断再開（PR 作成直後のクラッシュ・`pr` 保存済み `failed` からの再実行）では open PR が残っていることがあり、確認せずに `gh pr create` すると必ず失敗して、生きている PR が追跡されないまま残るため。

再利用の条件は 2 つあり、**両方を満たす場合にのみ**その番号を `prNumber` として返す。

- `baseRefName` が指定 base ブランチと一致すること（同じ head から別 base（リリースブランチ等）へ開かれた PR を再利用すると、`base <branch>` の契約を迂回して意図しないブランチへマージされる）
- `headRefOid` が push したブランチの先端 sha と一致すること（他者・別ランの push で head が動いた PR を、検証していないコミットごとマージ対象にしない）。比較対象の sha は必ずブランチ ref（`git rev-parse --verify "refs/heads/<branch>"`、解決できなければ `refs/remotes/origin/<branch>`）から解決する。PR Create エージェントは隔離 worktree で動作し、その worktree が対象ブランチを checkout している保証がないため `git rev-parse HEAD` を使ってはならない

条件を満たす PR を再利用する場合は、本文に `Closes #<N>`（および対象外項目があれば「対象外（out-of-scope）」節）が無ければ追記する。このとき**既存本文をシェルコマンド文字列・HEREDOC へ埋め込んではならない**（本文は外部由来の未信頼データであり、行単独の HEREDOC 終端文字列を仕込まれると HEREDOC が早期終了して後続行が任意コマンドとして実行される）。`gh pr view <N> --json body --jq .body > "$f"` でファイルへ直接落とし、`grep -qF` で存在確認したうえで `printf` / 固定テンプレートの追記のみを行い、`gh pr edit <N> --body-file "$f"` で更新する。条件を満たさない open PR しか存在しない場合は、再利用も新規作成も行わず `prNumber: 0` と理由を返して停止する（`branch` は保存されるため、次回実行は impl 手順 0b から回復する）。

PR 作成が失敗した場合は `failed` として記録し、`branch` を保存する。`branch` 保存済みの `failed` は次回再実行時に Recover phase を起動する（impl 手順 0b には到達しない）。continue なら回復 Implement の手順 2 が既存 branch を checkout した後に `git fetch origin <branch>:refs/remotes/origin/<branch>` → `git merge --ff-only refs/remotes/origin/<branch>` でローカルをリモート tip へ追従させ、push 済みの base 取り込みコミットを保持したまま回復する（PR Create エージェントは base 取り込みコミットを detached HEAD から push しローカル `refs/heads/<branch>` を更新しないため、追従なしでは次の PR 作成が remote-ahead / diverged で再失敗する）。ff 不能（分岐）なら `git merge --no-edit refs/remotes/origin/<branch>` でリモート tip を取り込み、force なしの通常 push で反映できる形に戻す。push 済みコミットは rebase・amend・reset・squash で書き換えない。それでも次の PR 作成が diverged で止まったときは、両 sha を note に残して `blocked`（halt を数えない）で記録する。
