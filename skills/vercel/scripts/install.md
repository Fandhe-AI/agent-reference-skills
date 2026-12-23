# Install

Vercel CLI のインストール・更新・バージョン確認

## インストール（standalone installer、macOS / Linux 推奨）

対象は macOS / Linux の x64・arm64。Bash・curl・tar が必要。シェルの起動ファイルや `~/.local/bin` の `vercel` / `vc` リンクを更新する場合あり。

Adapted (not in the official docs): the official `curl -fsSL https://vercel.com/setup.sh | bash` is split into download, inspect, and run.

```sh
curl -fsSL https://vercel.com/setup.sh -o vercel-setup.sh
less vercel-setup.sh
bash vercel-setup.sh
```

新しいターミナルで確認。`installationType` が `installer` であること。

```sh
vercel --version
vercel upgrade --dry-run --json
```

npm 版（Windows、またはパッケージマネージャーを使う場合）は Node.js 22 以上が必要。

## インストール（npm）

```sh
npm i -g vercel
```

## インストール（pnpm）

```sh
pnpm i -g vercel
```

## インストール（yarn）

```sh
yarn global add vercel
```

## インストール（bun）

```sh
bun add -g vercel
```

## ネイティブバイナリ

> **注意（Major）**: vercel@66.0.0 のリリースノートによると、`vercel` は macOS・Linux・Windows の x64 / arm64 で JS CLI へフォールバックしなくなった。ネイティブバイナリのインストール・ダウンロード・起動に失敗すると、理由と対処を表示する。どれでも直らなければ、最後にフォールバックする `vercel@65.16.0` のインストールを案内し、その後 `vercel feedback` でマシンの情報を知らせるよう求める。`vercel` パッケージは依存関係を持たず、ネイティブバイナリの無い OS だけ optional dependency の `@vercel/cli-support` が入る。linux-ia32・linux-arm・win32-ia32 など、ネイティブバイナリの無い CPU は未対応と報告される。`node_modules` の無いインストール（Deno など）でもネイティブバイナリが動く。

> **注記**: `vercel upgrade --enable-binary` / `--disable-binary` は vercel@65.4.0 で削除された。現在は `vercel` をインストールするだけで、macOS / Linux の x64・arm64 ではネイティブバイナリが既定で使われる（opt-in の手順は無い）。optional dependencies を省略してネイティブパッケージが入らない場合は、optional dependencies を有効にして再インストールする（npm の例）。

```sh
npm install --global vercel@latest --include=optional
```

- Source: https://vercel.com/docs/cli/upgrade (fetched 2026-12-10)
- Source: https://github.com/vercel/vercel/releases/tag/vercel%4065.4.0 (fetched 2026-12-10)

## 旧ネイティブパッケージからの移行

`@vercel/vc-native` を直接インストールしていた場合は、削除して同じパッケージマネージャーで `vercel` をインストールし直す（pnpm の例）。

> **警告**: `@vercel/vc-native` はレガシーパッケージ。パッケージマネージャーによるアップグレードは `vercel` のみを更新し、`@vercel/vc-native` ラッパーは更新しない。

```sh
pnpm remove -g @vercel/vc-native
pnpm add -g vercel@latest
```

## バージョン確認

```sh
vercel --version
```

ネイティブ実行時は CLI のバナーに `(native)` と表示される。

## 更新

最新版を指定してインストールコマンドを再実行する。

```sh
npm i -g vercel@latest
```

```sh
pnpm i -g vercel@latest
```

```sh
yarn global add vercel@latest
```

```sh
bun add -g vercel@latest
```

`vercel upgrade` でも更新できる（[upgrade.md](./upgrade.md) 参照）。

## ヘルプの表示

```sh
vercel help
```

特定コマンドのヘルプ表示。

```sh
vercel help [command]
```

## Notes

- Adapted from the official docs: the standalone installer example splits `curl -fsSL https://vercel.com/setup.sh | bash` into download, inspect, and run.
- Source: https://vercel.com/docs/cli (last verified 2026-12-24)
