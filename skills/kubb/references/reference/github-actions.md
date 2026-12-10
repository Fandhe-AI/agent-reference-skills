# GitHub Action (inputs / outputs)

`kubb-labs/action@v0` は `kubb studio build` で Studio build を公開し、結果を pull request に書く action。inputs / outputs / 実行フロー / ランタイム選択 / 依存インストール / build コメントの仕様。

## Signature / Usage

ワークフロー全体と権限は integrations の GitHub Actions ページを参照（公式: Publish Kubb builds with GitHub Actions）。入力の最小イメージ:

Adapted (not in the official docs): 公式の `token` は任意（省略時は `id-token: write` の OIDC）。下は CI API key を渡す最小形で、公式ページに同じ断片はない。

Adapted (not in the official docs): third-party Actions are pinned to the commit SHA of the tag shown in the trailing comment (resolved 2026-12-10) instead of a mutable tag.

```yaml
- uses: kubb-labs/action@40d1558c0f8ad1cfe42af0842146f7867bbaa0e0 # v0
  with:
    token: ${{ secrets.KUBB_STUDIO_TOKEN }}
```

## Options / Props

### Inputs

| Name | Default | Description |
|------|---------|-------------|
| `token` | — | 任意。organization の CI API key。省略時は job に `id-token: write` が必要で、action は GitHub ID token を Studio で 1 時間有効の key に交換する。どちらの key もログでマスクし、CLI へ `KUBB_TOKEN` として渡す |
| `github-token` | `${{ github.token }}` | init pull request を開き、コメントを書くトークン |
| `working-directory` | `.` | Kubb config と `package.json` があるフォルダー |
| `config` | `kubb.config.ts` | `working-directory` 相対の config ファイルパス |
| `install` | `true` | `package.json` が Kubb を列挙し `node_modules` が無いとき、lockfile から依存をインストールする。`false` で無効 |
| `package-version` | `package.json` の `version` | build の正確な版。新しく、最後の release より高い必要がある。pull request の build は代わりに `1.0.29-pr.42.186` のような prerelease になる |
| `bump` | — | `package-version` 未設定のとき `patch` / `minor` / `major`。日付版のプロジェクトでは拒否される |

### Outputs

| Name | Description |
|------|-------------|
| `build-id` | Studio が build を保存した ID |
| `package-name` | package 名（Studio がプロジェクトから取る） |
| `package-version` | package のバージョン |
| `tarball-url` | package tarball の URL |
| `integrity` | tarball の SHA-512 integrity |
| `runner-url` | build を保持する CI runner の Studio URL |
| `editor-url` | 出力の読み取り専用 Studio エディター |
| `files-added`, `files-changed`, `files-removed` | pull request 上の直前 build からの追加・変更・削除ファイル数。無ければ `0` |

### Environment variables

| Name | Default | Description |
|------|---------|-------------|
| `KUBB_STUDIO_URL` | `https://kubb.studio` | self-hosted デプロイ用の Studio URL |

### Run flow

- fork からの pull request はスキップ（GitHub が secrets を隠すため）。pull request のクローズ時はその CI runner を削除する。config ファイルが無ければ `kubb/init-*` pull request を開いて停止する
- `install` が `true`、`package.json` が Kubb を列挙、`node_modules` 無しなら lockfile からインストールし、その後 `kubb studio build` を実行して outputs を設定し、pull request コメントを書く
- 各 pull request は 1 つの CI runner と 1 つのコメントを再利用する。各ブランチの push は 1 つの CI runner を再利用しコメントは書かない
- build が失敗するとコメントがエラーと workflow run へのリンクを示し、step も失敗する

### Kubb version

action は `working-directory`（workspace が hoist する場合は lockfile のフォルダー）の `node_modules/.bin/kubb` を実行する。build はプロジェクトの Kubb 版を使い、5.6.2 以降が必要。ローカルインストールが無ければ `npx` で `@kubb/cli@^5.38.0`、`@kubb/studio@^5.38.0`、`@kubb/build@^5.38.0` を実行する。プロジェクトの Kubb が 5.40.0 以降で `@kubb/build` が無い場合は、Kubb の版に合う `@kubb/build` を一時フォルダーにインストールして `KUBB_BUILD_PATH` として渡す。

### Dependency install

`install` が `true` のとき、リポジトリルートまでで最も近い lockfile から依存をインストールする。次の両方を満たす場合のみ実行する:

- `working-directory` または lockfile 隣の `package.json` の `dependencies` / `devDependencies` が `kubb` か `@kubb/*` を列挙
- `node_modules` が無い

| Lockfile | Command |
|----------|---------|
| `package-lock.json`, `npm-shrinkwrap.json` | `npm ci --no-audit --no-fund` |
| `pnpm-lock.yaml` | `pnpm install --frozen-lockfile` |
| `__metadata` 付きの `yarn.lock` | `yarn install --immutable`（Yarn 2 以降） |
| `__metadata` 無しの `yarn.lock` | `yarn install --frozen-lockfile`（Yarn 1） |
| `bun.lock`, `bun.lockb` | `bun install --frozen-lockfile` |

- 1 フォルダーに複数の lockfile があれば `packageManager` が示すマネージャーのものを選ぶ
- インストール後は lockfile が pin する `kubb`（workspace が root へ hoist したものを含む）を実行する
- pnpm / Yarn / Bun は `PATH` から使う。`packageManager` が pnpm / Yarn を示し `PATH` に無ければ、そのマネージャーに `corepack enable` を実行する（shim は後続 step にも残る）
- Yarn 2 以降は `nodeLinker: node-modules` が必要（Kubb は Plug'n'Play 経由で plugin を読み込まない）
- パッケージマネージャーは `PATH` から名前で実行されるため、[Aikido Safe Chain](https://github.com/AikidoSec/safe-chain) のような shim がインストールするパッケージを検査できる。corepack がダウンロードする pnpm / Yarn の release は検査されない
- インストールが失敗するとコメントがエラーを示す（build 失敗と同じ）。lockfile が無ければ step は失敗し、lockfile のコミットか、`id-token: write` の無い別 job でのインストールを促す

> [!WARNING]
> install script は action と同じユーザーで動く。action は `INPUT_*`（`token` / `github-token` など）と `ACTIONS_*` の token / URL 変数を環境から外すが、step の残りの環境（`env:` に設定した `GITHUB_TOKEN` など）は届く。job の `env:` に secret を置かない。依存の install script が信頼できない場合は、前の step で同じ job にインストールしても `id-token: write` は守られない（その job のすべての `run` step が ID token を求められる）。action にインストールさせるか、`id-token: write` の無い別 job でインストールする。

### Build comment

コメントは package 名と版、`npm i <tarball-url>` コマンド、base ブランチおよび直前 build に対する生成ファイルの変更を示す。各セクションは最大 50 ファイルの折りたたみ一覧:

| Section | Compared with | Without a base |
|---------|---------------|----------------|
| Changes against the base branch | `push` トリガーによる base ブランチの最新 build。見出しはそのコミットへリンク | base ブランチへの push でワークフローを実行するよう促す |
| Changes since the previous build | 同じ pull request 上の直前 build。見出しはそのコミットへリンク、または日付を表示 | 最初の build としてファイル数を報告 |

コメントの末尾に package のダウンロードとエディターへのリンク、有効期限、元のコミットが付く。base ブランチとの比較には base ブランチの build が必要。そのブランチへの push でもワークフローを実行する。

## Notes

- Source: https://kubb.dev/docs/5.x/reference/github-actions （kubb@5.40.0 の docs/5.x/reference/github-actions.md、取得日 2026-12-10）。`secrets.KUBB_STUDIO_TOKEN` は説明用のシークレット名で、原文の値ではない
- Migration (5.20 → 5.40): `snapshot` は `build` に改名（`kubb studio build`、output `snapshot-id` → `build-id`、`agent-url` → `runner-url`、コメントの `Changes since the previous snapshot` → `Changes since the previous build`、5.34.0 の Studio 用語変更）。`token` は任意になり OIDC（`id-token: write`）で 1 時間 key に交換できる。`install` と `bump` の input、`package-version` が「新しく最後の release より高い」正確な版であること、Dependency install の表、`INPUT_*` / `ACTIONS_*` の除去、`KUBB_BUILD_PATH` の自動設定は docs diff 5.20 → 5.40 による（changelog に個別記録なし）。`package-name` input は 5.40.0 の inputs 表に無い（削除か否かは公式未確認）
- 公式ページは可変タグ `kubb-labs/action@v0` を使う。本ページの例は `v0` が指すコミット SHA に pin した（2026-12-10 解決、上記 Adapted 行）
- 公式ページの「Without a base」「A pull request build gets a prerelease」の挙動は原文どおりで、実機では未検証

## Related

- [github-actions (integrations)](../integrations/github-actions.md)
- [studio](../integrations/studio.md)
- [ci](../integrations/ci.md)
