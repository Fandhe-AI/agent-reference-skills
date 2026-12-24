# Setup

Inngest SDK のインストールと TypeScript プロジェクトのセットアップ。

## SDK のインストール

```sh
npm install inngest
```

## Next.js プロジェクトの新規作成（App Router）

```sh
npx create-next-app@latest --ts --eslint --tailwind --src-dir --app --import-alias='@/*' inngest-guide
```

## Next.js プロジェクトの新規作成（Pages Router）

```sh
npx create-next-app@latest --ts --eslint --tailwind --no-src-dir --no-app --import-alias='@/*' inngest-guide
```

## inngest-cli のインストール（Bash インストーラ）

> **警告**: インストーラースクリプトはリモートのシェルスクリプトを実行する。内容を確認できる環境・使い捨て環境で実行する。

Adapted (not in the official docs): 公式は `install.sh` の出力をそのまま `sh` へパイプする 1 行コマンド。内容確認のためダウンロードと実行に分割

```sh
curl -sSfL -o install.sh https://cli.inngest.com/install.sh
# install.sh の内容を確認してから実行する
sh install.sh
```

## inngest-cli のインストール（Homebrew）

```sh
brew install inngest/tap/inngest
```

Homebrew が tap を untrusted と警告した場合は、次のコマンドを実行してから再度インストールする。

```sh
brew trust --cask inngest/tap/inngest
```

## inngest-cli のインストール（npm グローバル）

```sh
npm install -g inngest-cli
```

npm 版の `inngest-cli` は 1.58.1 から Node 22 以上が必要（[v1.58.1 リリースノート](https://github.com/inngest/inngest/releases/tag/v1.58.1)）。

Cloud 操作用コマンド（`inngest login` / `inngest api` 等）は [cli.md](./cli.md) を参照。
