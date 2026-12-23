# Installation

How to install Kubb and the system requirements (based on Kubb 5.40.0 / introduction/installation in docs 5.x).

## システム要件

- **Node.js:** 22.22 以上（必須）
- **TypeScript:** 5 or later (for type-checking the generated code). It also works with TypeScript 7, the native compiler
- パッケージマネージャー: npm / pnpm / yarn / bun いずれも対応

## インストール方法

### 1. Kubb と必要なプラグインをインストール

各出力は個別のプラグインパッケージから生成されるため、`kubb` と必要なプラグインだけをインストールする。以下は TypeScript プラグインの例:

```bash
pnpm add -D kubb @kubb/plugin-ts typescript
npm install -D kubb @kubb/plugin-ts typescript
yarn add -D kubb @kubb/plugin-ts typescript
bun add -d kubb @kubb/plugin-ts typescript
```

Also install the libraries that the generated code imports (listed on each plugin page). `kubb init` / `kubb add` / `kubb update` install those that a plugin's manifest lists in `runtimeDependencies` (such as `axios` for the Axios client and `@tanstack/react-query` for React Query hooks). Add the rest (such as `react` for React Query hooks) by hand. If you installed plugins by hand, add all of them.

### 2. インストール確認

```bash
npx kubb --version
```

パッケージマネージャーに応じて `pnpm exec kubb` / `yarn kubb` / `bunx kubb` を使う。

### 3. config を作成

In the init wizard, choose the spec file, output directory, and plugins, or write `kubb.config.ts` directly. `kubb init` installs `kubb` and the chosen plugins, writes `kubb.config.ts`, adds a `generate` script to `package.json` if there is none, and runs the first generation once. The package manager used is taken from the `packageManager` field or the lockfile, otherwise npm.

```bash
pnpm dlx kubb init
npx kubb init
yarn dlx kubb init
bunx kubb init
```

When writing by hand, specify `input`, `output.path`, and plugins in `kubb.config.ts` at the project root. Then run `npx kubb generate`, and the generated files are written to `output.path`.

### プラグインを後から追加する

config 作成後は `kubb add` が Kubb レジストリで pin されたバージョンのプラグインをインストールし、`kubb.config.ts` に追加する。

```bash
npx kubb add plugin-zod
```

Find extensions on the [registry](https://kubb.dev/extensions). `kubb update` moves installed extensions to the pinned versions; run `kubb generate` afterward. `kubb remove plugin-zod` removes it from the config and uninstalls it.

## 推奨 TypeScript 設定

```json
{
  "compilerOptions": {
    "module": "ESNext",
    "moduleResolution": "bundler",
    "target": "ES2022",
    "lib": ["ES2023"]
  }
}
```

## Notes

- Source inconsistency: the official 5.42.0 installation page still says `kubb update` regenerates. The changelog (5.41.6, #5010) and `packages/cli/src/runners/update/run.ts` show it does not; run `kubb generate` afterward.
- Partial update (5.40 → 5.42, retrieved 2026-12-23): only the parts named here follow kubb@5.42.0; the rest of the page is as retrieved at the version in its Source line. Migration: `kubb search` / `kubb list` were removed (5.41.7, #5030) and `kubb update` no longer regenerates (5.41.6, #5010).
- Source: https://kubb.dev/docs/5.x/introduction/installation (kubb@5.40.0 docs/5.x/introduction/installation.md, retrieved 2026-12-10)
- Migration (5.20 → 5.40): the official path moved from `how-to/installation` to `introduction/installation`. The description of `kubb init` adding the `generate` script, the addition of `kubb search` (5.34.0, #4912), and installation of `runtimeDependencies` (5.33.0, #4902) are reflected.
- Migration (5.11 → 5.20): the Node.js requirement is 22.22+ (was 22.12+); the 5.13.0 changelog records "Require Node.js 22.22+" for `@kubb/adapter-oas` (#4426). The 5.20.0 installation page no longer lists what the `kubb` package ships, while the 5.20.0 `kubb remove` page states that `@kubb/adapter-oas`, `@kubb/parser-ts`, `@kubb/parser-md` and `@kubb/plugin-barrel` ship with `kubb`.
- 安定版 5.x では `@beta` タグは不要（`kubb init` / `npx kubb init` も同様）
- 旧 `@kubb/cli` + `@kubb/core` の手動インストールは不要。CLI パッケージは `kubb`
- グローバルインストールよりプロジェクトごとのインストールを推奨
- 必要なプラグインだけをインストールすればよい
- 推奨 TypeScript 設定は旧版ページ由来で、5.x の公式 installation ページには記載がない

## Related

- [introduction.md](./introduction.md)
- [quick-start.md](./quick-start.md)
