# Install

ergogen をインストールするコマンド集。

## グローバルインストール（npm）

```sh
npm i -g ergogen
```

Node.js 24 以降が必要（v4.3.0 の `package.json` の `engines.node` は `>=24`）。
npm 12 以降では、依存 2 件が GitHub 由来のため `--allow-git=all` を付ける。

```sh
npm i -g ergogen --allow-git=all
```

## 開発ビルドのセットアップ

```sh
git clone https://github.com/ergogen/ergogen.git
cd ergogen
npm install
```

未リリース機能の利用・カスタム改変・コントリビューションを行う場合に使用する。
クローン直後は既定ブランチ `develop` にいる。npm 12 以降では `npm install --allow-git=all`。

## テスト（開発ビルド）

```sh
npm test
npm run coverage
```

`npm run coverage` は要約表の出力に加え、`coverage` フォルダーに HTML レポートを書き出す。

## Notes

- Source: https://docs.ergogen.xyz/usage（ergogen-docs commit `00c7367`、取得日 2026-12-10）
- Source: https://github.com/ergogen/ergogen/blob/v4.3.0/package.json（タグ `v4.3.0`、`engines.node` `>=24`）
