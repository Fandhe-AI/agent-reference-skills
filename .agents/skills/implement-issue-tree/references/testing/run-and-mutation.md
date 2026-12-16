# テストの流し方・速いテストの書き方・変異テスト

本書は [testing.md](../testing.md)（索引）から分けた主題別ファイル。テストの流し方・速いテストの書き方・変異テストを置く。他のファイルの節を指すときはファイル名と節名で書く。

## 流し方

CI と同じテスト集合の全体実行。CI は `shopt -s globstar failglob; node --test --test-shard=<N>/3 dev/*/tests/**/*.test.mjs`（ubuntu の bash 5。同じ一覧を 3 つの job に分けて流し、その和が全体）だが、macOS 標準の `/bin/bash` 3.2 には `globstar` が無く、`**` が 1 階層にしか当たらないため `tests/` 直下のテストが漏れても成功する。そこでシェルの展開に頼らず `find` で一覧を作る（zsh・bash 3.2・bash 5 のどれに貼っても同じ動き）。リポジトリのルートで実行する:

```bash
bash -c 'files=$(find -H dev/*/tests \( -type f -o -type l \) -name "*.test.mjs" -not -path "*/.*" | sort); [ -n "$files" ] || { echo "テストが 1 件も見つからない" >&2; exit 1; }; echo "$files" | xargs node --test'
```

- CI の `globstar` とほぼ同じ集合になる: `tests/` 直下とサブディレクトリの両方を含み、ドット始まりのパスは除く（`-not -path "*/.*"`）。起点の `dev/*/tests` が symlink でも辿る（`-H`）。
- `*.test.mjs` の symlink ファイルは含める（CI の glob と同じ）。symlink のディレクトリは対象外（bash の `**` は版や位置で降りる・降りないが変わるため、等価にしない）。
- 0 件のときは node を起動せず非 0 で止まる（CI の `failglob` に相当。`node --test` は 1 件も無くても成功しうる）。
- パスに空白・改行・引用符・バックスラッシュが無いことを前提にしている（`xargs` が解釈するため。このリポジトリのテストは満たす）。

1 ファイルだけ（スクリプトや lib を変えたときは、そのテストと、同じスクリプトを検査するファイルだけを流す）:

```bash
node --test dev/implement-issue-tree/tests/base-merge.test.mjs dev/implement-issue-tree/tests/base-merge-unit.test.mjs
```

Node 24 と 22 を並列に流す（`TMPDIR` を別々の空ディレクトリにして、一時ファイルの残存も確かめる）。引数なしの `wait` は常に 0 を返すので、PID ごとに終了コードを集める:

```bash
t24=$(mktemp -d); t22=$(mktemp -d)
TMPDIR="$t24" bash -c 'files=$(find -H dev/*/tests \( -type f -o -type l \) -name "*.test.mjs" -not -path "*/.*" | sort); [ -n "$files" ] || { echo "テストが 1 件も見つからない" >&2; exit 1; }; echo "$files" | xargs node --test' > "$t24.log" 2>&1 &
p24=$!
TMPDIR="$t22" bash -c 'files=$(find -H dev/*/tests \( -type f -o -type l \) -name "*.test.mjs" -not -path "*/.*" | sort); [ -n "$files" ] || { echo "テストが 1 件も見つからない" >&2; exit 1; }; echo "$files" | xargs volta run --node 22 node --test' > "$t22.log" 2>&1 &
p22=$!
wait "$p24"; r24=$?
wait "$p22"; r22=$?
echo "node24 exit=$r24 node22 exit=$r22"   # 両方 0 であること
ls "$t24" "$t22"   # 空であること（テストが作った一時ディレクトリは trackTmp で消える）
```

テストごとの所要は `--test-reporter=spec` の `(NNN ms)` で分かる。上位は次で出せる。

```bash
node --test --test-reporter=spec dev/implement-issue-tree/tests/*.test.mjs 2>&1 \
  | grep -E '^[✔✖] ' | sed -E 's/^. (.*) \(([0-9.]+)ms\)$/\2\t\1/' | sort -rn | head -30
```

壁時計の kill を実際に待つ `observe-pr-inconclusive.test.mjs` は、マシンの高負荷時（load average が数十）にまれに落ちる。落ちたらそのファイルだけを単独で再実行して、負荷由来か本物の退行かを切り分ける。

```bash
node --test dev/implement-issue-tree/tests/observe-pr-inconclusive.test.mjs
```

単独でも落ちるなら負荷ではなく退行として扱う（閾値は緩めず、skip もしない）。

## 速いテストの書き方（このスキルで使っている型）

- **判定ロジックは表で 1 回の起動に**: 入力の形を表で網羅したいスクリプトは、判定だけの純関数を `scripts/lib/` へ
  ロジックを変えずに切り出し（例: `lib/base-merge-lib.sh`）、テストは 1 回の bash 起動で表の全ケースを渡して
  1 行ずつ結果を返させる（`base-merge-unit.test.mjs`）。エンドツーエンド（実 git・push まで）は代表だけにする。
  bash 3.2 と 5 の両方で回す（構文・組み込み・文字クラスの解釈が版で変わり得る）。
- **git サンドボックスはテンプレートをコピー**: `dev/implement-issue-tree/tests/lib/git-sandbox.mjs` は、オプションの組ごとに bare の origin と
  clone を 1 回だけ実 git で作り、テストごとにコピーして origin の URL だけ書き換える（約 0.5 秒 → 数十ミリ秒）。
- **bash ごとにファイルを分ける**: `base-merge.test.mjs`（1 つ目の bash）と `base-merge-alt-bash.test.mjs`（2 つ目以降）は
  `dev/implement-issue-tree/tests/lib/base-merge-suite.mjs` の同じテスト一式を登録する。`node --test` はファイル単位で並列に走るので、
  2 つの bash を回しても所要は 1 つ分で済む。
- **実時間を待つケースは縮尺を変えずに同時に待つ**: 壁時計の kill を待つケース（`observe-pr-*`）は
  `dev/implement-issue-tree/tests/lib/run-async.mjs` の `spawnAsync` で子を起動し、`describe(…, { concurrency: N }, …)` で重ねる。
  ハングする偽 gh の `sleep` 秒数は `hangSeconds` でケース・bash ごとに一意にする（残存確認が他のケースの sleep を数えない）。
- **同期のテスト（`spawnSync`）は同じ describe に入れない**: イベントループを塞ぐので、同時に待っているケースの経過時間の
  測定（子の終了をこのプロセスが受け取るまで）が延び、「制限を超えて待たない」という上限の検査が偽の赤になる。
  経過時間を検査する describe は非同期のテストだけにし、同期のテストは describe の外に置く。
  同時実行で上限の検査が赤になったら、閾値を緩めずに describe の `concurrency` を下げる（閾値が検査する性質そのものである）。
- **重い計算は 1 回だけ**: 実物の開発ファイル（約 900 KB）のビルドとトークン照合は 1 回約 7 秒かかる。
  `build-workflow.test.mjs` は実物への `--check` を読み込み時に子プロセスで 1 回だけ始め、結果を複数のテストで共有する。
  CLI の起動の形（symlink など）を見るテストは小さい入力で足りる。
- **一時ディレクトリは `trackTmp`**: `mkdtempSync` の戻り値を `trackTmp(...)` で包む。プロセス終了時に必ず消える
  （スキルは個別に配布されるため、`update-issue-tree` は自分のコピーを持つ）。

## 変異テスト（`dev/implement-issue-tree/tests/tools/mutate.mjs`）

テストを書き換えたあと、検査が弱くなっていないかを「実装に 1 か所だけ欠陥を入れた変異体」で確かめる。
作業ツリーは書き換えない（スキルのディレクトリを深さを保って一時ディレクトリへコピーし、コピー上で置換・再ビルド・
テストを行う）。変異体に対して関連するテストファイルだけを流し、赤なら `KILLED`（検査が欠陥を捕まえた）、緑なら
`SURVIVED`（検査が欠陥を見逃した）と判定する。

```bash
node dev/implement-issue-tree/tests/tools/mutate.mjs --list                  # 定義の一覧
node dev/implement-issue-tree/tests/tools/mutate.mjs --run U02-host-suffix   # 1 件
node dev/implement-issue-tree/tests/tools/mutate.mjs --run all --jobs 4      # 同梱の定義を全件
# どのテストが捕まえるかの切り分け（tests/ 内のファイルを指定）
node dev/implement-issue-tree/tests/tools/mutate.mjs --run U02-host-suffix --tests base-merge-unit.test.mjs
# 別の版のスキル（git archive で取り出した main など）に同じ変異を当てて検出力を比べる
node dev/implement-issue-tree/tests/tools/mutate.mjs --skill <配布物 skills/<name>/ のコピー> --dev <dev/<name>/ のコピー> --def <定義ファイル> --run all
# Node 22 で（実行器ごと包む。テストも同じ node で走る）
volta run --node 22 node dev/implement-issue-tree/tests/tools/mutate.mjs --run all
```

- `INVALID` は判定できなかった場合: 置換が当たらない、テストランナーが signal で終了した（exit なし）、実行されたテストが
  0 件（全 skip・0 件登録）。緑でも `SURVIVED` とは数えない。
- 変異 1 件ごとに期限がある（既定 600 秒、`--timeout SEC` で変更）。超えたら孫プロセスを含む子プロセス群を止めて
  `KILLED (by: timeout)` と報告する。
- 定義は `dev/implement-issue-tree/tests/tools/mutations.mjs`（`id`・`file`・`from`・`to`・`tests`・`note`）。`from` は対象ファイルにちょうど
  1 か所だけ当たること（0 か所・2 か所以上は `INVALID`）。実装を変えて当たらなくなった定義は
  `dev/implement-issue-tree/tests/mutate-tool.test.mjs` が赤にする。`--def FILE` で別の定義ファイルも読める。
- `.sh`・`.src.js`・`build-workflow.mjs` を変えた変異体は、埋め込みハッシュが変わるため生成物を再ビルドしてから流す
  （しないと「ハッシュ不一致」で偽の赤になる）。再ビルドがトークン照合などで中止した変異体は `KILLED (by: build)`
  （出荷用のビルドゲートで止まる）。
- `SURVIVED` は「検査が弱い」か「変異が挙動を変えない（等価変異）」のどちらか。後者は、置換のあとの挙動を読んで
  確かめる（例: 先に別の検査が同じ入力を拒否しているなら等価）。判断がつかないときは `--skill` で変異前の版のテストに
  同じ変異を当て、旧テストでも緑なら退行ではない。
- 整数秒の時計の境界に依存する検査（壁時計の余裕）は、負荷が高いと変異を見逃すことがある。判定は `--jobs 1` の静かな
  環境で繰り返して見る。
- `node --test` の中から実行器を呼ぶと環境変数 `NODE_TEST_CONTEXT` が子の `node --test` へ引き継がれ、赤でも exit 0 を
  返す。実行器は子へ渡す環境からこれを外している（外さないと全変異が `SURVIVED` になる）。

- プロンプトの取得（Issue #1186・#1187・#1188・#1189・#1190・#1191）の変異は `PFL1`・`PFL2`（plan）・`PFC1`（close）・`PFT1`・`PFT2`（tree-fetch）・`PFD1`・`PFD2`（declared-deps）・`PFQ1`・`PFQ2`（prereq-probe）・`PFK1`（recover）・`PFI1`・`PFI2`（recover-implement。読了トークンの照合と値の区画。`remaining-prompt-files.test.mjs`・`recover-prep-host.test.mjs`）のほか、 `PF1`〜`PF10` と `PFM1`・`PFM2`・`PFF1`〜`PFF4`・`PFR1`〜`PFR3`（review の通常・専用の読了トークンの照合と値の区画）・`PFP1`〜`PFP3`（pr-create の読了トークンの照合・値の区画・0d の置き場所）（PF9・PF10 は implement、PFM1・PFM2 は monitor、PFF1・PFF2 は fix の読了トークンの照合〔Review・Merge の順〕、PFF3・PFF4 は fix の値の区画と Review の番兵。`run-verified.sh --prompt` の照合・symlink・欠落、ビルダーの集合の一致・トークン検証・埋め込む sha256、ホストの `promptTokenOk`）。`--run PF1-prompt-hash-mismatch-emits` のように id を指定する。変異 K29〜K32（3e・状態 1 の文）は対象が `prompts/monitor.md`、P23（fix の push が非 0 終了のときの返却）は `prompts/fix.md` に変わった（md は再ビルド不要）。RH4 は fix の `historyStep` の区画の行を対象にする。P14・P15・P24・P25（pr-create の再利用経路の `-R`・milestone 警告の位置・0e の区画）は対象が `prompts/pr-create.md` に変わった。
