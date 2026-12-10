# Installation

Kubb のインストール方法とシステム要件（Kubb 5.40.0 / docs 5.x の introduction/installation に準拠）。

## システム要件

- **Node.js:** 22.22 以上（必須）
- **TypeScript:** 5 以上（生成コードの型チェック用）。ネイティブコンパイラの TypeScript 7 でも動作する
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

生成コードが import するライブラリもインストールする（各プラグインページに記載）。`kubb init` / `kubb add` / `kubb update` は plugin の manifest が `runtimeDependencies` に挙げるもの（Axios クライアントの `axios`、React Query フックの `@tanstack/react-query` など）をインストールする。残り（React Query フックの `react` など）は手で追加する。プラグインを手でインストールした場合は全部を追加する。

### 2. インストール確認

```bash
npx kubb --version
```

パッケージマネージャーに応じて `pnpm exec kubb` / `yarn kubb` / `bunx kubb` を使う。

### 3. config を作成

初期化ウィザードで仕様ファイル・出力ディレクトリ・プラグインを選ぶか、`kubb.config.ts` を直接書く。`kubb init` は `kubb` と選んだプラグインをインストールし、`kubb.config.ts` を書き、`package.json` に `generate` スクリプトが無ければ追加して、最初の生成を 1 回実行する。使うパッケージマネージャーは `packageManager` フィールドまたはロックファイル、無ければ npm。

```bash
pnpm dlx kubb init
npx kubb init
yarn dlx kubb init
bunx kubb init
```

手で書く場合は、プロジェクトルートの `kubb.config.ts` に `input`・`output.path`・プラグインを指定する。その後 `npx kubb generate` を実行すると、生成ファイルが `output.path` に書き出される。

### プラグインを後から追加する

config 作成後は `kubb add` が Kubb レジストリで pin されたバージョンのプラグインをインストールし、`kubb.config.ts` に追加する。

```bash
npx kubb add plugin-zod
```

```bash
npx kubb search zod
```

`kubb search <words>` は registry の id・パッケージ名・表示名・description に一致する拡張を探す。`kubb list` でインストール済み拡張と更新を確認し、`kubb update` で pin されたバージョンへ更新して再生成する。`kubb remove plugin-zod` は config から外してアンインストールする。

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

- Source: https://kubb.dev/docs/5.x/introduction/installation （kubb@5.40.0 の docs/5.x/introduction/installation.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): 公式パスが `how-to/installation` から `introduction/installation` に移動した。`kubb init` が `generate` スクリプトを足す記述、`kubb search` の追加（5.34.0, #4912）、`runtimeDependencies` のインストール（5.33.0, #4902）が反映された。
- Migration (5.11 → 5.20): the Node.js requirement is 22.22+ (was 22.12+); the 5.13.0 changelog records "Require Node.js 22.22+" for `@kubb/adapter-oas` (#4426). The 5.20.0 installation page no longer lists what the `kubb` package ships, while the 5.20.0 `kubb remove` page states that `@kubb/adapter-oas`, `@kubb/parser-ts`, `@kubb/parser-md` and `@kubb/plugin-barrel` ship with `kubb`.
- 安定版 5.x では `@beta` タグは不要（`kubb init` / `npx kubb init` も同様）
- 旧 `@kubb/cli` + `@kubb/core` の手動インストールは不要。CLI パッケージは `kubb`
- グローバルインストールよりプロジェクトごとのインストールを推奨
- 必要なプラグインだけをインストールすればよい
- 推奨 TypeScript 設定は旧版ページ由来で、5.x の公式 installation ページには記載がない

## Related

- [introduction.md](./introduction.md)
- [quick-start.md](./quick-start.md)
