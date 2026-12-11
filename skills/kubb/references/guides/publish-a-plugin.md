# Publish a plugin

Plugin を npm へ publish し、Kubb registry に登録する。ユーザーは `kubb add` でインストールでき、Studio からも見つけられる。テスト付きの動く Plugin（Create a plugin で作ったもの等）から始める。Adapter と parser も同じ手順。

Even for a package already on npm, the published version needs the manifest and `docs/`. Add them, publish a new version, and then submit.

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

`files` includes the manifest and the docs folder added next. The `exports` map hides paths you do not list, so list `kubb-extension.json` and `package.json` explicitly to keep them importable. Keep `kubb` as a dev dependency for local builds and tests, and use a peer dependency to require a compatible version from users. `repository` points to a GitHub repository that you own or that an organization you belong to owns. `preinstall` / `install` / `postinstall` scripts are allowed only when the overview explains them.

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

Set a version that is not yet on npm, sign in, and publish.

```shell
npm login
npm publish --access public
```

### GitHub release

A package that is not on npm can be installed from a GitHub release. `kubb add` installs `github:<owner>/<repo>#<commit>`, and nothing is built on the user's machine. The release must satisfy these rules.

- Put the package at the repository root. A scoped name uses the GitHub owner (`@acme/` for `github.com/acme`).
- Commit `dist/`. `main`, `module`, and `exports` point to committed files, and `files` lists them and `kubb-extension.json`.
- Do not put `preinstall`, `install`, `postinstall`, `prepare`, `prepack`, `prepublish`, `publish`, or `build` scripts, or `workspaces`, in `package.json`. Rename `build` to something like `compile`, and remove `prepack`.
- The tag must match the `version` in `package.json` (a leading `v` is optional, for example `v1.0.0`).

Commit the manifest, docs, and build, and create the GitHub release from that commit.

## Submit to the registry

Open a [submission issue](https://github.com/kubb-labs/registry/issues/new?template=submit-extension.yml) in kubb-labs/registry. For **Source**, enter one of the following. For **Categories**, check every one that applies; the first one you check is the main category.

| You have | Enter |
| --- | --- |
| An npm package (pins `latest`) | `kubb-plugin-example` |
| A specific npm version | `kubb-plugin-example@1.0.0` |
| An npm page | `https://www.npmjs.com/package/kubb-plugin-example` |
| A package on npm, by its folder in a GitHub monorepo | `https://github.com/acme/kubb-plugins/tree/main/packages/example` |
| A GitHub release, package not on npm | `https://github.com/acme/kubb-plugin-example/tree/v1.0.0` |

Within a few minutes, a workflow creates a review pull request with the record and links it in the issue. If it reports a problem, fix it and edit the issue to resubmit. The id is `<owner>/<slug>` (for example `acme/kubb-plugin-example`).

## Wait for the review

The pull request checks validate the record and docs and load the extension with install scripts disabled. A maintainer then reviews the package against `REVIEW.md` (in kubb-labs/registry). Once the pull request exists, editing the issue does not resubmit. If a check fails or changes are requested, publish a fixed version and reply on the pull request. Within a few minutes after the merge, it is listed in the registry, and users install it with the following.

```shell
kubb add acme/kubb-plugin-example
```

## Release a new version

Publishing a new version does not change what `kubb add` installs. Every Monday a workflow opens a pull request that advances each pin to the latest npm version or GitHub release, and it goes through the same review. After the merge, users get it with `kubb update`.

## Notes

- Source: https://kubb.dev/docs/5.x/how-to/publish-a-plugin (docs/5.x/how-to/publish-a-plugin.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): the page now also covers submitting to the registry, the review, and weekly version bumps; the standalone `how-to/submit-to-the-registry` page no longer exists upstream (see [submit-to-the-registry.md](./submit-to-the-registry.md)). The official `package.json` example adds `repository`; the 5.40 page adds that `exports` should list `kubb-extension.json` and `package.json`, and a "Less common cases" section "Registry checks" (the registry reads `kubb-extension.json` and `docs/` from the npm tarball or GitHub release, plus `package.json` for a GitHub release).
- The 5.20 example manifest no longer carries `options` or an `options` entry for `prefix`, and its `docs/` text says Studio shows the manifest `description` rather than the overview (docs diff 5.11 → 5.20)

## Related

- [creating-plugins.md](./creating-plugins.md)
- [submit-to-the-registry.md](./submit-to-the-registry.md)
