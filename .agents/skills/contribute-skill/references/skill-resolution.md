# Step 1 の補足: 候補の列挙と検査の背景

SKILL.md の Step 1 から参照される。引数の検証と `LOCAL_SKILL_DIR` の解決を行う安全弁のフェンスは SKILL.md の Step 1 本文にあり、そこで実行する（このファイルを読まなくても実行できる）。ここには引数が空のときの候補列挙と、検査の背景を置く。

## 引数が空のときの候補列挙

引数が空のときはパス解決に進まず、下のフェンスで `skills/`・`.agents/skills/`・`.claude/skills/`（実ディレクトリのみ。symlink は実体側の候補に現れるため除外）の候補を表示して終了する。エージェントは一覧をユーザーに提示し、スキル名を選んでもらってから再実行を促す。

```bash
echo "対象スキルを指定してください。候補:"
ls -1 skills/ 2>/dev/null
ls -1 .agents/skills/ 2>/dev/null
# .claude/skills/ は skills/ への symlink 慣習と実体配置（例: create-skill / create-agent）が
# 併存するため、実ディレクトリのみ列挙する（symlink は実体が上の 2 候補に現れる）。
# 親の .claude / .claude/skills 自体が symlink の場合も配下の実体は symlink 先で列挙されるため、
# 経路の全親が symlink でないときのみ find する（-type d は親 symlink 経由でも列挙してしまう）
[[ ! -L .claude && ! -L .claude/skills ]] && find .claude/skills -mindepth 1 -maxdepth 1 -type d 2>/dev/null | sed 's|.*/||'
echo "（lockfile 由来のスキルは .agents/skills/ のみ、リポジトリ管理スキルは .claude/skills/ のみに存在する場合がある）"
```

## 検査の背景

- `assert_no_symlink_components` は相対経路の全要素を先頭から累積検査する。末尾要素だけの `-L` 検査では親（例: `.claude` 自体がリポジトリ外を指す symlink）をすり抜けるため、候補判定・`LOCAL_SKILL_DIR` の検証・upstream 配置判定・`rm` 前検証のすべてでこの関数を使い、「どの経路要素が symlink でも候補と数えない」を一貫させる
- symlink（`.claude/skills/<name>` → `skills/<name>` 慣習）は差分表示が空になるため、`LOCAL_SKILL_DIR` には実体側を要求する。自動解決側と同一関数で対称に検査する
- 複数の配置に実体がある場合は中止して `LOCAL_SKILL_DIR` の指定を求める。silently に `skills/` を優先しない
- `LOCAL_SKILL_DIR` は許可された 3 パスのいずれかであること・経路の全要素（中間の親ディレクトリ含む）が symlink でないこと・実在することを検証してから採用し、自動解決をスキップする。いずれにも存在しなければエラーで中止する
