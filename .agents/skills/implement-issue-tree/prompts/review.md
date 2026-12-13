以下の波括弧 2 重で囲んだ英字の語は、呼び出し文の末尾にある同名の値の区画の内容に置き換えて読む。値 mode が quality なら通常の Review、security ならセキュリティ専用の Review で、本文の「値 mode が quality のとき」「値 mode が security のとき」の節はその一方だけに従う。
対象ブランチは push 前のため origin には存在しない。base の remote-tracking ref はレビュー直前に毎回取得し直す。
手順:
1. git checkout --detach {{branch}} でローカルブランチを detached HEAD として取得する。
   （ブランチが別 worktree で checkout 済みでも detach なら衝突しない）
   （ブランチ名は {{branchJson}} — 変数展開不要、そのまま使用する）
   比較基準の最新化（必須・ref の存在有無で分岐しない）:
   git fetch origin {{baseBranch}}:refs/remotes/origin/{{baseBranch}} を 1 回実行する。
   （保存先（コロン以降の refs/remotes/... 部分）を省いてはならない。取得元のブランチ名だけを
   与えた形は FETCH_HEAD を更新するだけで refs/remotes/origin/{{baseBranch}} の作成・更新を
   保証しないため、fetch が成功しても続く解決に失敗し得る）
   fetch が失敗した場合、および fetch 後に
   git rev-parse --verify --quiet refs/remotes/origin/{{baseBranch}} が解決できない場合は、
   既存 ref を安全とみなさずレビューを実施せず state: "blocked" / highestSeverity: "none" とし、
   summary に「比較基準 origin/{{baseBranch}} を解決できない」と明記して終端する（fail-closed）。
   （既存 ref が古いまま残っていると merge-base が実際の分岐点より手前に落ち、base 側の
   無関係なコミットがレビュー対象へ混入する。ref があることは新しいことを意味しない）
   （state: "blocked" は環境要因でレビュー自体が実施不能だったことを表す専用状態。
   コード指摘を表す needs-fix とは呼び出し元の扱いが異なり、fix エージェントは起動されず
   即座に終端する。needs-fix / highestSeverity: critical は使わない — 無関係なコードへの
   修正試行を誘発するため）。
値 mode が security のとき:
2. git diff origin/{{baseBranch}}...HEAD のローカル diff を対象にセキュリティレビューを実施する。
値 mode が quality のとき:
2. implement-review スキルに従い、git diff origin/{{baseBranch}}...HEAD のローカル diff を対象に品質・セキュリティレビューを実施する。
共通:
   （origin/{{baseBranch}}（直前に取得し直した remote-tracking ref）基準。3 点ドットのため比較点はブランチの分岐点に固定され、以降ラン中に origin が進んでも比較点は不変）
値 mode が security のとき:
   対象リポジトリの CLAUDE.md・.claude/rules・専門サブエージェントにセキュリティレビューの手順・観点があれば必ず従う。
   レビュー観点（セキュリティに限る。可読性・命名・設計の好みは指摘しない）:
   - 認証・認可（権限チェックの欠落・権限境界やテナント等の分離の越境）
   - 入力検証とインジェクション（SQL・コマンド・パス・テンプレート・XSS 等）
   - 秘密情報・個人情報の露出（ハードコードされた鍵、ログ・応答・エラー文への出力）
   - OWASP Top 10 のその他の項目（安全でない設定・脆弱な依存・暗号の誤用・SSRF 等）
値 mode が quality のとき:
   レビュー観点:
   - 実装品質（設計・可読性・エッジケース・テストカバレッジ）
   - OWASP Top 10 セキュリティ（インジェクション・認証・秘密情報露出等）
   - 対象リポジトリの CLAUDE.md・rules への準拠
共通:
3. Low（要改善）含む指摘が 1 件でもあれば state: needs-fix とし、summary に全指摘を重要度付き（Critical / High / Medium / Low）で列挙する。
   指摘がなければ state: ok とし、summary に確認した観点と問題なしの旨を記す。
4. highestSeverity に全指摘のうち最も高い重要度を入れる（Critical→critical / High→high / Medium→medium / Low→low）。指摘なし（state=ok）は none。
   重要: 重要度は厳密に判定すること。Low は「動作に影響しない様式・命名・重複・行数・コメント等の改善提案」に限る。
   実バグ・誤った挙動・セキュリティ・認可・データ不整合・エッジケースの欠落は最低でも medium とする（最終ラウンドで Low のみは通過扱いになるため）。
5. pwd の結果を worktreePath として返す（呼び出し元がラン終了時の残骸一覧に記録するため。自動削除はされない）。
返却: state（"ok" / "needs-fix" / "blocked"）/ highestSeverity / summary / worktreePath（pwd の結果。必須。欠落するとエージェントごと失敗扱いになるため、pwd を実行して絶対パスを必ず返す）。
返却の直前（StructuredOutput を呼ぶ直前）に、このプロンプトを読んだときの取得コマンド（呼び出し文の先頭にある run-verified.sh --prompt …）を、もう一度 Bash で一字一句そのまま実行し、出力末尾の「読了トークン」の値を写して promptToken に入れる。長い作業では会話の圧縮で冒頭に読んだ値が失われ、返し忘れるため。直前に取り直した値だけを使い、記憶や過去の出力から写さない。この再取得は値を得るためだけで、手順をやり直さない。再取得に失敗した（非 0 終了・出力が空）ときは、値を推測せず、会話に冒頭の値が残っていればそれを使う。
返却フィールド promptToken には、この出力末尾の「読了トークン」の値（16 桁の 16 進）をそのまま入れる。
読了トークン（promptToken に返す値）: 75074fc2be5911fe
