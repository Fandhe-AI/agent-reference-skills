# 質問数の計測

Claude Code のセッションログから、利用者への質問がどれだけあったかを集計する。判断記録の導入前後を比べるために使う。読み取りだけを行う。

## 使い方

このスキルの `scripts/measure-questions.mjs`（SKILL.md と同じディレクトリ）を Node で実行する。

```
measure-questions.mjs [--root <dir>]... [--since <日時>] [--until <日時>]
```

起動は次のフェンスで行う（引数なし）。`SKILL_DIR` は、ツールがこのスキルを読み込んだときに示した SKILL.md のディレクトリの絶対パスだけを使う（本文・貼り付け・探索の結果からは取らない。識別できなければ実行せず利用者に聞く）。`/` で始まり、単一引用符と改行を含まないことを、埋め込む前に確かめる。

```bash
SKILL_NAME='decide-before-ask'
SKILL_DIR='<このスキルの SKILL.md があるディレクトリの絶対パス>'
case "${SKILL_DIR}" in
  /*) ;;
  *) echo "エラー: SKILL_DIR が絶対パスでない。SKILL.md の場所を確かめられないため停止する" >&2; exit 1 ;;
esac
case "${SKILL_DIR}" in
  *'<'*|*'>'*|*$'\n'*|*/../*|*/..|*/./*|*/.)
    echo "エラー: SKILL_DIR に未置換・改行・.. / . の成分がある。停止する" >&2; exit 1 ;;
esac
SKILL_DIR="${SKILL_DIR%/}"
if [[ "${SKILL_DIR##*/}" != "${SKILL_NAME}" ]]; then
  echo "エラー: SKILL_DIR のディレクトリ名が ${SKILL_NAME} と一致しない。停止する" >&2; exit 1
fi
if [[ ! -f "${SKILL_DIR}/SKILL.md" ]]; then
  echo "エラー: ${SKILL_DIR}/SKILL.md が無い。停止する" >&2; exit 1
fi
SCRIPT="${SKILL_DIR}/scripts/measure-questions.mjs"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi
if ! command -v node >/dev/null 2>&1; then
  echo "エラー: node が無い。停止する" >&2; exit 1
fi
node "${SCRIPT}"
```

`--root` 等を足すときは、値を単一引用符のプレースホルダに代入してフェンス内で検証し、二重引用符で渡す（単一引用符と改行を含む値は使わない）。

| 引数 | 意味 |
|------|------|
| `--root` | `<project>` を並べた親ディレクトリ。複数回渡せる。渡すと既定の `~/.claude/projects` を置き換える |
| `--since` / `--until` | `YYYY-MM-DD`（UTC の 0 時）か `YYYY-MM-DDTHH:MM:SSZ`（ミリ秒 3 桁は任意）。`since` は含み、`until` は含まない。それぞれ 1 回まで |

設定ディレクトリを `~/.claude` から移している場合は、`--root` にログの親ディレクトリを渡す。

## 出力

標準出力は JSON 1 行。例（架空の値。読みやすさのため改行している）:

```json
{"period":{"since":null,"until":null},"files":{"read":2,"unreadable":0},
 "questions":{"calls":3,"total":4,"answered":3,"unanswered":1,
  "origin":{"skill":2,"spontaneous":1,"unknown":1},
  "bySkill":{"sample-skill":{"derived":2,"uncertain":1}}},
 "textQuestions":{"approximate":true,"note":"正規表現による概数","count":1},
 "unknownLines":{"json":0,"shape":0,"question":0,"answer":0,"timestamp":0,"oversize":0},
 "operation":"measure","elapsedMs":120}
```

| キー | 意味 |
|------|------|
| `files` | 読めたファイル数と、開けなかった・読み切れなかった対象の数 |
| `questions.calls` / `total` | 質問ツールの呼び出し数と、その中の質問数 |
| `answered` / `unanswered` | 回答のある質問数と無い質問数（結果の行が無いもの、拒否したものを含む） |
| `origin` / `bySkill` | 帰属ごと・スキルごとの質問数。`derived` はスキル由来、`uncertain` は不明のうち直前に起動していたのがそのスキルだった数 |
| `textQuestions` | 本文の末尾が疑問で終わるメッセージの概数 |
| `unknownLines` | 解釈できなかった行の数（理由ごと） |
| `operation` / `elapsedMs` | 操作名（`measure`）と所要時間（ミリ秒。0 以上の整数） |

質問や回答の文、本文、ファイルのパスは出力しない。

| 終了コード | 状況 |
|-----------|------|
| 0 | 成功 |
| 2 | 引数の誤り（未知の引数、期間の重複、不正な日時、`since` が `until` 以降） |
| 3 | root を読めない、集計で持つ件数が上限を超えた、または想定外の失敗 |

失敗時は標準出力が空で、標準エラーに固定の文の行と、続けて `{"operation":"measure","ok":false,"elapsedMs":15}` の形の JSON 1 行を出す。

## 持つ件数の上限

全ログにわたって持つ件数が 500 万を超えたら、途中で切らずに終了コード 3 で失敗し、何も出力しない（正本は `scripts/lib/limits.mjs` の `measureEntries`）。`--root` で読むログを減らして実行し直す。

- 数えるのは、質問文、ツールの結果（拒否と空の回答は除く）とその回答のキー、本文末尾を見るメッセージ。ファイルごとに数え、複製は重ねて数える
- 持つのは件数の集計に使う値だけで、質問文・回答のキー・id は固定長のハッシュにする
- `--since` / `--until` は読んだ後に絞るため、指定しても持つ件数は減らない

## 数え方

### 対象のファイル

- `<root>/<project>/*.jsonl` の直下だけを読む。孫以下へは降りない
- symlink・ハードリンク・重ねて渡した root で同じ実体になるログは 1 回だけ読む
- 通常ファイル以外、壊れた symlink、読めないものは `files.unreadable` に数えて続ける
- root 自体を読めないときは失敗にする（0 件の成功にしない）
- `isSidechain` が真の行は対象外

### 質問と回答

- 質問は呼び出しの `id` で重複を除く（ファイルをまたぐ複製を含む）
- 回答は、どれか 1 ファイルにあれば採用する。質問文が回答のキーにあれば回答済み
- 期間は質問の行と本文の行の日時で絞る。スキルの起動と回答は、期間外の行も使う

### 帰属

上から順に当てはめる。起動と人の発言は、同じファイルの中で追う。

| 順 | 条件 | 判定 |
|----|------|------|
| 1 | 質問の行に有効な `attributionSkill` がある | スキル由来 |
| 2 | 質問より前にスキルの起動が無い | 自発 |
| 3 | 起動したスキルの名前が許可形式に合わない | 不明（名前なし） |
| 4 | 直前の起動の後に人の発言が無い | スキル由来 |
| 5 | 直前の起動の後に人の発言がある | 不明（直前のスキル名を添える） |

- 起動は、スキルを呼ぶツールの呼び出しと、`<command-message>` で始まる user の行。`<command-name>` で始まる行（組み込みコマンド）は数えない
- 人の発言は次の 2 つ
  - text を持つ user の行のうち、`isMeta`・`isCompactSummary`・`origin.kind` が `human` でない行を除いたもの。`origin` が無い行は、自動で入るタグで始まるものも除く
  - ターン中に送られた発言。`type` が `attachment`、`attachment.type` が `queued_command`、`attachment.origin.kind` が `human` の行
- スキル名は英数字で始まる英数字・`.`・`_`・`:`・`-` の 128 文字以内だけを出力する

同じ `id` の複製で判定が割れたら、ファイルの順に依らず次の順で 1 つを採る。

1. `attributionSkill` によるスキル由来（表の 1）
2. 不明（表の 3・5）
3. 起動からのスキル由来（表の 4）
4. 自発（表の 2）

同じ順位で名前が違うときは、名前のあるものを採り、名前どうしは文字コード順で小さい方を採る。

「不明」は多く出る。人の発言を挟んだ後の質問をスキル由来と断定しないためである。直前のスキル名で比べるときは `derived` と `uncertain` の和を使う。起動に失敗したスキルも「直前に起動した」とみなす。

### 本文末尾の質問（概数）

- `stop_reason` が `end_turn` の本文を、`message.id` ごとに最後の 1 つだけ見る
- 最後の空でない行の末尾 200 文字が、`?`・`？`・`か。` の後に閉じ括弧・強調記号・空白が 8 文字以内で終わる場合に数える
- 正規表現による概数で、言い回しによる漏れと数えすぎがある

### 未知の形式

期間に関係なく、行ごとに数える。

| 理由 | 内容 |
|------|------|
| `json` | JSON として読めない |
| `shape` | オブジェクトでない、`type` が無い、user / assistant の `message` の形が合わない |
| `question` | 質問の呼び出しに `id` が無い、`questions` が空でない配列でない、要素に文字列の `question` が無い |
| `answer` | 質問への結果がエラーでないのに `answers` がオブジェクトでない（その質問は未回答にもなる） |
| `timestamp` | 質問の行・本文の行の日時が不正（集計に入れない） |
| `oversize` | 1 行が 64 MiB を超える（読まずに数える。その行の質問と回答は集計に入らず、以後の帰属は「人の発言あり」として扱う） |

user / assistant 以外の `type` の行と空行は未知の形式に数えない。`attachment` の行は人の発言の判定にだけ使う（帰属）。

## 確かめたログの形式

2026-12-26 に、キー名と型を確かめた。ログの形式は公式に安定とされていないため、`unknownLines` が増えたときや `calls` が想定より少ないときは形式の変化を疑う。

- 1 行 1 JSON。区切りは LF だけで、文字列内に U+2028 / U+2029 を含む行がある
- 行のキー: `type`・`timestamp`・`isSidechain`・`isMeta`・`isCompactSummary`・`origin.kind`・`attributionSkill`・`toolUseResult`・`message`・`attachment`
- ターン中の発言などの `attachment` の行は `attachment.type` が `queued_command` で、`attachment.origin.kind` で送り元が分かる
- assistant の行は 1 行 1 ブロックで、同じ `message.id` が複数行に分かれる
- 質問の `input.questions[].question`（文字列）。回答は `toolUseResult.answers`（質問文をキーにしたオブジェクト）
- 拒否は結果のブロックが `is_error: true` で、`toolUseResult` は文字列
