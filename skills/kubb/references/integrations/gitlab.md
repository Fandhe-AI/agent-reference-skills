# GitLab CI

GitLab の job が merge request と protected branch ごとに `kubb studio build` を実行し、ターゲットブランチや前回パイプラインと生成ファイルを比較できるようにする。前提は Kubb 5.6.2 以降、`@kubb/build`、`KUBB_TOKEN` として保存した CI token（[ci.md](./ci.md) の Prerequisites）。

token は Studio の **Settings › Integrations › CI** で、build するプロジェクトを選んで作成する。token がパイプラインをそのプロジェクトに結び付けるため、job はプロジェクト名も package 名も渡さない。GitLab プロジェクトと Studio プロジェクトの組ごとに別の token が必要。

## Signature / Usage

`KUBB_TOKEN` は masked かつ **Protected** の CI/CD variable に保存し、protected branch のパイプラインだけが受け取れるようにする。npm lockfile をコミットしておけばセットアップは `npm ci` のみ:

```yaml
# .gitlab-ci.yml
kubb-build:
  stage: build
  image: node:22
  script:
    - npm ci
    - npx kubb studio build
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event" && $KUBB_TOKEN
    - if: $CI_COMMIT_BRANCH && $CI_COMMIT_REF_PROTECTED == "true" && $KUBB_TOKEN
```

- 2 つ目の rule は `main` などすべての protected branch を build し、各 merge request が比較対象のターゲットブランチの build を持てるようにする
- Kubb は branch build を GitLab の branch slug にちなんで命名するため、`release/1.0` と `release-1.0` は 1 つを共有する。protected branch には slug になっても区別できる名前を付ける
- 両方の rule が `KUBB_TOKEN` を必要とするため、未保護ブランチや fork のパイプラインのように token が無ければ `npm ci` の前に job がスキップされる

> [!IMPORTANT]
> 既定では GitLab は protected variable を merge request パイプラインに渡さない。GitLab 18.1 以降では **Settings › CI/CD › Variables** の **Allow merge request pipelines to access protected variables and runners** を選ぶ。そうするとパイプラインが `KUBB_TOKEN` を得るのは、両方のブランチが protected で同じプロジェクトにあり、起動したユーザーがターゲットブランチにマージできるときだけ。公式: https://docs.gitlab.com/ci/pipelines/merge_request_pipelines/#control-access-to-protected-variables-and-runners

## 結果を merge request ノートとして投稿

`--json` の出力を保存して次のスクリプトを実行する。merge request ごとに 1 つのノートを更新し、Node のみを使う:

```yaml
# .gitlab-ci.yml
script:
  - npm ci
  - npx kubb studio build --json > build.json
  - '[ -z "$CI_MERGE_REQUEST_IID" ] || [ -z "$GITLAB_API_TOKEN" ] || node scripts/kubb-note.mjs'
```

```js
// scripts/kubb-note.mjs
import { readFileSync } from 'node:fs'

const build = JSON.parse(readFileSync('build.json', 'utf8'))
const marker = '<!-- kubb-build -->'
const counts = (c) => `${c.added.length} added · ${c.modified.length} modified · ${c.deleted.length} deleted`
const lines = [marker, `Kubb build: \`npm i ${build.url}\``]

const { branchChanges: branch, changes } = build
if (branch) {
  if (branch.base) lines.push(`Changes against \`${branch.branch}\`: ${counts(branch)}`)
  else if (branch.baseFound) lines.push(`No build of \`${branch.branch}\` for this package yet`)
  else lines.push(`No build of \`${branch.branch}\` to compare with`)
}
if (changes?.base) lines.push(`Changes since ${changes.base.commit?.slice(0, 7) ?? changes.base.createdAt}: ${counts(changes)}`)

const { CI_API_V4_URL, CI_PROJECT_ID, CI_MERGE_REQUEST_IID, GITLAB_API_TOKEN } = process.env
const notes = `${CI_API_V4_URL}/projects/${CI_PROJECT_ID}/merge_requests/${CI_MERGE_REQUEST_IID}/notes`
const headers = { 'PRIVATE-TOKEN': GITLAB_API_TOKEN, 'Content-Type': 'application/json' }
const existing = (await (await fetch(`${notes}?per_page=100`, { headers })).json()).find((note) => note.body.startsWith(marker))
const response = await fetch(existing ? `${notes}/${existing.id}` : notes, {
  method: existing ? 'PUT' : 'POST',
  headers,
  body: JSON.stringify({ body: lines.join('\n\n') }),
})
if (!response.ok) throw new Error(`GitLab answered ${response.status}`)
```

> [!IMPORTANT]
> ノートの書き込みには `api` スコープ付きのプロジェクトアクセストークンを `GITLAB_API_TOKEN` として保存する。`CI_JOB_TOKEN` にはそのスコープがない。`GITLAB_API_TOKEN` も `KUBB_TOKEN` と同様に **Protected** にする。masked はジョブログで値を隠すだけで、`npm ci` の install script を含む job が実行するコードはどれも読める。token が無ければスクリプトの最終行がノートをスキップする。token には merge request にコメントできる最低のロール（Reporter など）と有効期限を与える。

## Notes

- Source: https://kubb.dev/docs/5.x/integrations/gitlab （kubb@5.40.0 の docs/5.x/integrations/gitlab.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): `kubb studio snapshot` は `kubb studio build` に（5.34.0, #4918）。job 名は `snapshot` → `kubb-build`、`tsdown` は不要になり `@kubb/build` が前提。`rules` は `$KUBB_TOKEN` 必須で protected branch のみ。ノートのスクリプトは `--json` の `changes` / `branchChanges` の配列名が `changed` / `removed` から `modified` / `deleted` に変わった（公式スクリプトの差分。changelog に個別記録なし）。Protected variable と merge request パイプラインの注意、ノート用トークンの Protected 化は docs diff 5.20 → 5.40 による
- Studio に build の diff ビューは無く、変更ファイルは `--json` の `changes` / `branchChanges` で得る
- build は 7 日で失効する。デフォルトブランチ実行のスケジュールを検討する。build のインストールと Studio での閲覧は [ci.md](./ci.md)

## Related

- [ci.md](./ci.md)
- [studio.md](./studio.md)
- [github-actions.md](./github-actions.md)
