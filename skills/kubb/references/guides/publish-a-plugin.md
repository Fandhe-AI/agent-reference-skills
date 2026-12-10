# Publish a plugin

Plugin を npm へ publish し、Kubb registry に登録する。ユーザーは `kubb add` でインストールでき、Studio からも見つけられる。テスト付きの動く Plugin（Create a plugin で作ったもの等）から始める。Adapter と parser も同じ手順。

npm に既にある package にも、publish 済みバージョンに manifest と `docs/` が必要。追加して新バージョンを publish してから submit する。

## Build the package

package のエントリポイントから factory を export する。相対 import は `.js` 拡張子にして、コンパイル後の ESM を Node で動かす。

```typescript
// src/index.ts
export { pluginExample } from './plugin.js'
```

TypeScript のビルド設定:

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "declaration": true,
    "skipLibCheck": true,
    "rootDir": "src",
    "outDir": "dist"
  },
  "include": ["src/index.ts", "src/plugin.ts"]
}
```

既存の `package.json` に以下のフィールドを追加する（先にインストールした開発依存は残す）。publish 前に package 名を自分が所有する空き名へ置き換える。

```json
{
  "name": "kubb-plugin-example",
  "version": "1.0.0",
  "type": "module",
  "files": ["dist", "kubb-extension.json", "docs"],
  "repository": { "type": "git", "url": "https://github.com/acme/kubb-plugin-example" },
  "scripts": {
    "build": "tsc -p tsconfig.json",
    "test": "vitest run src/plugin.test.ts",
    "prepack": "npm run build && npm test"
  },
  "exports": {
    ".": {
      "types": "./dist/index.d.ts",
      "import": "./dist/index.js"
    },
    "./kubb-extension.json": "./kubb-extension.json",
    "./package.json": "./package.json"
  },
  "peerDependencies": { "kubb": "^5.0.0" }
}
```

`files` は manifest と次に追加する docs フォルダーを同梱する。`exports` map は列挙しないパスを隠すため、`kubb-extension.json` と `package.json` は明示的に列挙して import 可能に保つ。`kubb` はローカルのビルド・テスト用に開発依存として残し、peer dependency でユーザーに互換バージョンを要求する。`repository` は自分が所有する、または所属する organization が所有する GitHub リポジトリを指す。`preinstall` / `install` / `postinstall` script は overview で説明する場合のみ許可される。

## Add the manifest

package ルートに `kubb-extension.json` を作る。registry・`kubb add`・Studio に、package の種別と呼び出す factory を伝える。

```json
{
  "$schema": "https://kubb.dev/schemas/kubb-extension.json",
  "kind": "plugin",
  "name": "plugin-example",
  "export": "pluginExample",
  "displayName": "Example",
  "description": "Writes a comment with the HTTP method and path of every operation.",
  "maintainers": [{ "name": "Acme", "github": "acme" }],
  "compatibility": { "kubb": ">=5.8.3", "node": ">=22" }
}
```

`name` は Plugin の `meta.name`、`export` は `src/index.ts` が export する factory に合わせる。Plugin が option を取る場合は、Studio でユーザーに編集させたい option ごとに Extension manifest リファレンスの `options` エントリを追加する。`src/plugin.ts` の `meta.compatibility` にも同じ範囲 `{ kubb: '>=5.8.3', node: '>=22' }` を与えると、Kubb が実行時にも検査する。bundler 使用時は manifest から `compatibility` を import する（Extension manifest の "Import compatibility into meta" 参照）。`options` / `dependencies` を含む全フィールドは Extension manifest リファレンスを参照。

## Write the docs

manifest の隣に `docs/` フォルダーを作る。kubb.dev がこれを extension のページとして描画する。Studio は代わりに manifest の `description` を表示する。

```text
docs/
├── overview.md        required
├── options.md         optional
└── guides/
    └── <id>.md        optional, one file per how-to guide
```

各ファイルは `#` タイトルと 1 段落の説明で始める。命名規則と描画される Markdown は Extension docs リファレンスを参照。`overview.md` には extension の役割、自明でない場合は仕組み、必要なセットアップ、知っておくべき option と制約を書く。完全な option リファレンスは `options.md`、各タスクは個別の guide に置く。install コマンドはページ側が表示するため書かない。installation と Kubb config 例を含む README とライセンスファイルも用意する。

## Check the tarball

ビルドし、npm が含めるファイルを確認し、ローカル tarball を作る。

```shell
npm run build
npm pack --dry-run
npm pack
```

dry run には `dist/` のファイル、`kubb-extension.json`、`docs/` のファイル、`package.json` が並び、fixture・tests・生成 client ファイルは含まれないこと。`prepack` が先にビルドとテストを実行する。

## Publish a version

### npm

npm にまだ無いバージョンを設定し、サインインして publish する。

```shell
npm login
npm publish --access public
```

### GitHub release

npm に載せない package は GitHub release からインストールできる。`kubb add` は `github:<owner>/<repo>#<commit>` をインストールし、ユーザーのマシンでは何もビルドされない。release は次のルールを満たす。

- package はリポジトリのルートに置く。scoped 名は GitHub owner を使う（`github.com/acme` なら `@acme/`）。
- `dist/` を commit する。`main`・`module`・`exports` は commit 済みファイルを指し、`files` はそれらと `kubb-extension.json` を列挙する。
- `package.json` に `preinstall`・`install`・`postinstall`・`prepare`・`prepack`・`prepublish`・`publish`・`build` の各 script と `workspaces` を置かない。`build` は `compile` などへ改名し、`prepack` は外す。
- tag は `package.json` の version と一致させる（先頭の `v` は有無どちらも可、例: `v1.0.0`）。

manifest・docs・build を commit し、その commit から GitHub release を作る。

## Submit to the registry

kubb-labs/registry で [submission issue](https://github.com/kubb-labs/registry/issues/new?template=submit-extension.yml) を開く。**Source** には次のいずれかを入力する。**Categories** は該当するものをすべてチェックし、最初にチェックしたものが main カテゴリ。

| You have | Enter |
| --- | --- |
| An npm package (pins `latest`) | `kubb-plugin-example` |
| A specific npm version | `kubb-plugin-example@1.0.0` |
| An npm page | `https://www.npmjs.com/package/kubb-plugin-example` |
| A package on npm, by its folder in a GitHub monorepo | `https://github.com/acme/kubb-plugins/tree/main/packages/example` |
| A GitHub release, package not on npm | `https://github.com/acme/kubb-plugin-example/tree/v1.0.0` |

数分以内に workflow が record 付きのレビュー pull request を作り、issue にリンクする。問題を報告した場合は修正して issue を編集すると再 submit される。id は `<owner>/<slug>`（例: `acme/kubb-plugin-example`）。

## Wait for the review

pull request のチェックが record と docs を検証し、install script を無効にして extension を読み込む。その後 maintainer が package を `REVIEW.md`（kubb-labs/registry）に照らしてレビューする。pull request ができた後は issue を編集しても再 submit されない。チェックが失敗した場合や変更を求められた場合は、修正版を publish して pull request に返信する。merge 後数分以内に registry へ掲載され、ユーザーは次でインストールする。

```shell
kubb add acme/kubb-plugin-example
```

## Release a new version

新バージョンを publish しても `kubb add` のインストール対象は変わらない。毎週月曜に workflow が各 pin を最新の npm バージョンまたは GitHub release へ進める pull request を開き、同じレビューを経る。merge 後、ユーザーは `kubb update` で入手する。

## Notes

- Source: https://kubb.dev/docs/5.x/how-to/publish-a-plugin (kubb@5.40.0 の docs/5.x/how-to/publish-a-plugin.md、取得日 2026-12-10)
- Migration (5.20 → 5.40): the page now also covers submitting to the registry, the review, and weekly version bumps; the standalone `how-to/submit-to-the-registry` page no longer exists upstream (see [submit-to-the-registry.md](./submit-to-the-registry.md)). The official `package.json` example adds `repository`; the 5.40 page adds that `exports` should list `kubb-extension.json` and `package.json`, and a "Less common cases" section "Registry checks" (the registry reads `kubb-extension.json` and `docs/` from the npm tarball or GitHub release, plus `package.json` for a GitHub release).
- The 5.20 example manifest no longer carries `options` or an `options` entry for `prefix`, and its `docs/` text says Studio shows the manifest `description` rather than the overview (docs diff 5.11 → 5.20)

## Related

- [creating-plugins.md](./creating-plugins.md)
- [submit-to-the-registry.md](./submit-to-the-registry.md)
