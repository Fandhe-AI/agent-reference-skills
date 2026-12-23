# ci

CI/CD 環境での Playwright テスト実行。Docker・シャーディング・レポートマージを含む。

## CI 環境でのセットアップ（npm）

```sh
npm ci
npx playwright install --with-deps
```

`npm ci` で依存関係を固定インストールし、`--with-deps` でブラウザと OS 依存パッケージを一括インストールする。

## テストの実行

```sh
npx playwright test
```

## Docker イメージでの実行

```sh
docker run -it --rm --ipc=host mcr.microsoft.com/playwright:v1.66.1-noble /bin/bash
```

> **警告**: `--ipc=host` は必須。省略すると Chromium が共有メモリ不足でクラッシュする場合がある。

公開タグ: `:v<version>-noble`（Ubuntu 24.04）、`:v<version>-jammy`（Ubuntu 22.04）、`:v<version>-resolute`（Ubuntu 26.04）。接尾辞なしの `:v<version>` は、公式 docker.md では 24.04 と記載されるが v1.66.1 の公開スクリプトと MCR の実体は 26.04（`references/getting-started/ci.md` の Notes）。接尾辞つきのタグを指定する。プロジェクトの Playwright バージョンとイメージのバージョンを一致させる（不一致だとブラウザ実行ファイルを見つけられない）。

## Docker でのセキュア実行（信頼できないコンテンツ）

```sh
docker run -it --rm --ipc=host \
  --user pwuser \
  --security-opt seccomp=seccomp_profile.json \
  mcr.microsoft.com/playwright:v1.66.1-noble /bin/bash
```

> **警告**: 信頼できないサイトのスクレイピングやテストを行う場合は必ずセキュリティ制限を付与する。

## Playwright リモートサーバーの起動（Docker）

Adapted (not in the official docs): 認証の無いサーバーを外部へ公開しないよう、ポートは 127.0.0.1 のみに公開する。

```sh
docker run -p 127.0.0.1:3000:3000 --rm --init -it \
  --workdir /home/pwuser --user pwuser \
  mcr.microsoft.com/playwright:v1.66.1-noble \
  /bin/sh -c "npx -y playwright@1.66.1 run-server --port 3000 --host 0.0.0.0"
```

> **警告**: Playwright Server に認証は無い。ポートへ到達できる相手はブラウザを完全に操作できる。例は同一ホストから使う前提でポートを `127.0.0.1` のみに公開する。ほかのホストから使う場合はファイアウォール・プライベートネットワーク・認証プロキシで制限する。他のローカルユーザーにも接続させない場合は `--path /<secret>` を併用する（公式 docker.md v1.66.1）。

## リモートサーバーへの接続

```sh
PW_TEST_CONNECT_WS_ENDPOINT=ws://127.0.0.1:3000/ npx playwright test
```

## シャーディング（テストの分散実行）

```sh
# 4 台に分割して実行する場合（各マシンで異なるシャードインデックスを指定）
npx playwright test --shard=1/4
npx playwright test --shard=2/4
npx playwright test --shard=3/4
npx playwright test --shard=4/4
```

シャードはファイル単位で分割される。

## シャードレポートのマージ

```sh
npx playwright merge-reports --reporter html ./all-blob-reports
```

各シャードの blob レポートを収集後、単一の HTML レポートに統合する。

## Linux のヘッドモード実行（xvfb 使用）

```sh
xvfb-run npx playwright test
```

GUI なしの Linux 環境でヘッドモードのテストを実行する際に使用する。

## 変更差分のみテスト実行（GitHub Actions 向け）

```sh
npx playwright test --only-changed=origin/$GITHUB_BASE_REF
```

## Notes

- Adapted: the remote server example publishes the port as `-p 127.0.0.1:3000:3000` (the official docker.md uses `-p 3000:3000`) because the Playwright Server has no authentication.
