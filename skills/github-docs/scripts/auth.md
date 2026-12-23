# Auth

GitHub CLI の認証・設定コマンド。

## ログイン

```sh
gh auth login
```

対話形式でアカウント種別（GitHub.com / GitHub Enterprise Server）・プロトコル（HTTPS / SSH）・認証方式（ブラウザ / トークン）を選択する。v2.108.0 以降、ブラウザ / デバイスフローでは自動更新される期限付きトークンが既定。

## 期限なしトークンでのログイン

```sh
gh auth login --no-expiring
```

## HTTPS の Git 操作で gh を credential helper にする

```sh
gh auth setup-git
```

## 認証状態の確認

```sh
gh auth status
```

## アカウントの切り替え（マルチアカウント）

```sh
gh auth switch
```

## ログアウト

```sh
gh auth logout
```

v2.106.0 以降はトークンも失効させる。ローカルの資格情報だけを消すには `--no-revoke`。

## SSH キーの生成（ECDSA P-384、公式の既定例）

```sh
ssh-keygen -t ecdsa -b 384 -C "your_email@example.com"
```

## SSH キーの生成（RSA、ECDSA P-384 非対応のシステム向け）

```sh
ssh-keygen -t rsa -b 4096 -C "your_email@example.com"
```

## SSH エージェントへのキー追加（macOS）

```sh
eval "$(ssh-agent -s)"
ssh-add --apple-use-keychain ~/.ssh/id_ecdsa
```

## SSH エージェントへのキー追加（Linux）

```sh
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ecdsa
```

## 公開鍵のクリップボードコピー（macOS）

```sh
pbcopy < ~/.ssh/id_ecdsa.pub
```

## 公開鍵のクリップボードコピー（Linux）

```sh
xclip -selection clipboard < ~/.ssh/id_ecdsa.pub
```

## GitHub への SSH 接続テスト

```sh
ssh -T git@github.com
```

成功時のメッセージ: `Hi USERNAME! You've successfully authenticated, but GitHub does not provide shell access.`

## Git のデフォルトプロトコルを SSH に変更

```sh
gh config set git_protocol ssh
```

## エディタの設定

```sh
gh config set editor "code --wait"
```

## ブラウザの設定

```sh
gh config set browser "firefox"
```
