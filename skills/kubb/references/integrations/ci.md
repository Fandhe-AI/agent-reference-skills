# CI builds

build は生成コードのインストール可能な npm package。`kubb studio build` が CI ランナー上で作成して Studio にアップロードし、終了する。プルリクエスト / マージリクエストとそのベースブランチで実行し、各リクエストに比較対象の build を持たせる。コミット済みコードが古いときにパイプラインを失敗させるなら、代わりに `kubb generate --check` を使う。

## Signature / Usage

ペアリング不要の自動識別がない CI では、ベースブランチで安定した `--id` を使い、プルリクエスト実行で同じ id を `--base-id` に渡す:

```shell
kubb studio build --id jenkins:api:main                              # on main
kubb studio build --id jenkins:api:pr-12 --base-id jenkins:api:main  # on a pull request
```

tarball URL を別ステップに渡す:

```shell
kubb studio build --json | jq -r '.url'
```

build のインストール（レジストリ key を `.npmrc` に置き、build 結果のインストールコマンドを実行する。pnpm と Yarn も同じ URL・同じ `.npmrc`）:

```ini
//kubb.studio/:_authToken=${KUBB_REGISTRY_TOKEN}
```

```shell
npm i https://kubb.studio/packages/<runner>/<package>.tgz
```

Yarn 1 はパッケージのスコープ用 registry も必要で、無いと HTTP 403 でインストールに失敗する:

```ini
@<scope>:registry=https://kubb.studio/
```

## Options / Props

| Provider | Runner identity | Compares with the base branch | Setup |
|----------|-----------------|-------------------------------|-------|
| GitHub Actions | Detected | Detected | [github-actions.md](./github-actions.md) |
| GitLab CI | Detected | Detected | [gitlab.md](./gitlab.md) |
| Bitbucket Pipelines, CircleCI | Detected | `--base-id` を渡す | `KUBB_TOKEN` を設定して `kubb studio build` を実行 |
| Other | `--id` を渡す | `--base-id` を渡す | 上記コード例 |

## Prerequisites

- Kubb 5.6.2 以降で動作する `kubb.config.ts` のあるリポジトリ
- `@kubb/build` を `kubb` と同じ版の devDependency に置く（`npm i -D @kubb/build`）。Kubb 5.40.0 以降なら GitHub Action が代わりにインストールする
- Studio の API key を 2 つ（Settings › Integrations で作成）。CI token は 1 つのプロジェクトの build 用で、作成時にそのプロジェクトを選ぶ。Studio は build の package をそのプロジェクトにちなんで命名する

| Key type | Store it as | Used for |
|----------|-------------|----------|
| CI | `KUBB_TOKEN`。信頼できるパイプラインだけが読める secret に置く | プロジェクトの build の公開 |
| Registry | `KUBB_REGISTRY_TOKEN`（`.npmrc` が読む） | build のインストール |

## Notes

- Source: https://kubb.dev/docs/5.x/integrations/ci （kubb@5.40.0 の docs/5.x/integrations/ci.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): `kubb studio snapshot` は `kubb studio build` に、「CI agent」は「CI runner」に改名された（5.34.0, #4918）。`tsdown` を開発依存に置く前提は `@kubb/build` に置き換わった。build の version 規則・CI token のプロジェクト必須・runner の固定・配列 config の統合・`kubb generate --check` への誘導は docs diff 5.20 → 5.40 による（changelog に個別記録なし）
- GitHub Actions では、Studio にリポジトリを追加していれば `kubb-labs/action` は CI key が要らない（action が run の ID token を key に交換し、build はそのリポジトリのプロジェクトに入る）。`kubb studio build` を自前で動かす job は `KUBB_TOKEN` が必要
- Studio は project を指定しない CI token を "Create a token for a project" で拒否する。そのプロジェクト用に作り直して `KUBB_TOKEN` を置き換える。CI runner は最初に build したプロジェクトに留まり、別プロジェクトの token が同じ識別を送ると "This CI runner belongs to project …" で失敗する。そのプロジェクトの token を使うか、別の `--id` を渡すか、Studio で runner を削除する
- semver のプロジェクトでは build の version は `package.json` の `version`、無ければ直前 release の patch 増。日付 version のプロジェクトは `package.json` を無視して次の日付 version になる。既存の version は build を失敗させるので、上げるか `--bump` / `--package-version` を渡す（公式 `reference/commands/studio#build`）
- config が配列（[configuration](../reference/configuration.md)）をエクスポートする場合、build は全エントリの出力を 1 つの package にまとめる
- CI runner のエディターを開くと、最新の未失効 package の閲覧・ソース行へのコメント・生成 HTML のプレビューができる。出力を更新するにはパイプラインを再実行する
- Studio に build の diff ビューは無い。GitHub Action はコメントに変更された生成ファイルを列挙し、どのプロバイダーでも `--json` が `changes` / `branchChanges` で報告する。結果フィールドは公式 `reference/commands/studio` の「CI runner identity」「Build output」を参照
- build は 7 日で失効する。push のない期間が 1 週間を超えうる場合はデフォルトブランチ実行をスケジュールする

## Related

- [studio.md](./studio.md)
- [github-actions.md](./github-actions.md)
- [gitlab.md](./gitlab.md)
- [github-actions (reference)](../reference/github-actions.md)
- [configuration](../reference/configuration.md)
