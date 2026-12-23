# GitHub Actions -- ランナー

GitHub ホステッドランナーとセルフホステッドランナーのリファレンス。

公式ドキュメント: https://docs.github.com/en/actions/using-github-hosted-runners/using-github-hosted-runners/about-github-hosted-runners

---

## GitHub ホステッドランナー

GitHub が管理するクラウドホスト型の仮想マシン。ワークフロー実行ごとにクリーンなインスタンスが提供される。

---

## 利用可能なランナーラベル

### Linux ランナー

| ラベル | OS | アーキテクチャ | 備考 |
|---|---|---|---|
| `ubuntu-latest` | Ubuntu 26.04 | x64 | 2026-10-19〜11-19 に 24.04 から移行 |
| `ubuntu-26.04` | Ubuntu 26.04 | x64 | |
| `ubuntu-24.04` | Ubuntu 24.04 | x64 | |
| `ubuntu-22.04` | Ubuntu 22.04 | x64 | |
| `ubuntu-24.04-arm`, `ubuntu-22.04-arm`, `ubuntu-26.04-arm` | Ubuntu | arm64 | |
| `ubuntu-slim` | Linux | x64 | 1 コア。非特権コンテナーで実行（Docker-in-Docker・ファイルシステムの mount は不可）。ジョブは 15 分で打ち切り |

### Windows ランナー

| ラベル | OS | アーキテクチャ | 備考 |
|---|---|---|---|
| `windows-latest` | Windows Server 2025（Visual Studio 2026 イメージ） | x64 | |
| `windows-2025`, `windows-2025-vs2026` | Windows Server 2025（Visual Studio 2026 イメージ） | x64 | |
| `windows-2022` | Windows Server 2022 | x64 | |
| `windows-11-arm`, `windows-11-vs2026-arm` | Windows 11 | arm64 | |

### macOS ランナー

| ラベル | OS | アーキテクチャ | 備考 |
|---|---|---|---|
| `macos-latest` | macOS 26 | ARM64 (Apple Silicon) | |
| `macos-26` | macOS 26 | ARM64 (Apple Silicon) | |
| `macos-15` | macOS 15 (Sequoia) | ARM64 (Apple Silicon) | |
| `xcode-27` | Xcode 27 イメージ | ARM64 (Apple Silicon) | |
| `macos-15-intel`, `macos-26-intel` | macOS 15 / 26 | x64 (Intel) | |

需要が高い時間帯は macOS ランナーのジョブ開始が遅くなることがある。

---

## ハードウェアスペック

### 標準ランナー

| ランナー | public リポジトリ | private リポジトリ | ストレージ |
|---|---|---|---|
| Linux / Windows（x64・arm64） | 4 コア / 16 GB RAM | 2 コア / 8 GB RAM | 14 GB SSD |
| macOS (ARM64) | 3 コア (M1) / 7 GB RAM | 同左 | 14 GB SSD |
| macOS (Intel) | 4 コア / 14 GB RAM | 同左 | 14 GB SSD |
| `ubuntu-slim` | 1 コア / 5 GB RAM | 同左 | 14 GB SSD |

対象となる Linux ジョブ（標準の 2 コア / 4 コアと、特別な構成を持たない 2 / 4 コアのラージランナー）はマルチクラウド（AWS または Azure）で実行される。Free / Pro / Team は自動適用、GitHub Enterprise Cloud は opt-in。Windows と private networking 等の特別な構成には適用されない。

### ラージランナー（GitHub Team / Enterprise Cloud）

より多くの CPU コア、メモリ、ストレージを持つランナー。GPU ランナーも利用可能。Red Hat Enterprise Linux 9 / 10 のイメージ（partner images）はラージランナー向けに一般提供（Team / GitHub Enterprise Cloud）。

| ランナー例 | CPU | メモリ | 対象プラン |
|---|---|---|---|
| Ubuntu 4 コア | 4 コア | 16 GB | Team / Enterprise Cloud |
| Ubuntu 8 コア | 8 コア | 32 GB | Team / Enterprise Cloud |
| Ubuntu 16 コア | 16 コア | 64 GB | Team / Enterprise Cloud |
| Ubuntu 64 コア | 64 コア | 256 GB | Team / Enterprise Cloud |
| GPU ランナー | 4 コア + GPU | 28 GB | Team / Enterprise Cloud |

ラージランナーは `runs-on` にカスタムラベルを指定して使用する:

```yaml
runs-on: ubuntu-latest-8-cores
```

---

## プリインストールソフトウェア

ランナーには以下のカテゴリのツールがプリインストールされている:

- **言語ランタイム**: Node.js, Python, Ruby, Go, Java, .NET, PHP, Rust 等
- **パッケージマネージャ**: npm, yarn, pip, gem, cargo, nuget 等
- **ビルドツール**: make, cmake, gradle, maven 等
- **バージョン管理**: git, gh (GitHub CLI)
- **コンテナツール**: Docker, docker-compose
- **クラウド CLI**: AWS CLI, Azure CLI, Google Cloud SDK
- **ブラウザ**: Chrome, Firefox（テスト用）
- **その他**: curl, wget, jq, zip/unzip 等

詳細なインストール済みソフトウェア一覧: https://github.com/actions/runner-images

注意: プリインストールソフトウェアは毎週更新される。特定のバージョンが必要な場合は `setup-*` アクションを使用することを推奨。

```yaml
# バージョンを明示的に指定する推奨パターン
steps:
  - uses: actions/setup-node@v4
    with:
      node-version: '24'
  - uses: actions/setup-python@v5
    with:
      python-version: '3.12'
```

---

## ランナーの指定方法

### 単一ラベル

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
```

### マトリクスによる複数 OS

```yaml
strategy:
  matrix:
    os: [ubuntu-latest, windows-latest, macos-latest]
runs-on: ${{ matrix.os }}
```

### ラベルの配列（セルフホステッド用）

```yaml
runs-on: [self-hosted, linux, x64]
```

---

## セルフホステッドランナー

自前のインフラストラクチャでワークフローを実行するランナー。

### 主なユースケース

- カスタムハードウェア要件（GPU、大容量メモリ等）
- プライベートネットワーク内のリソースへのアクセス
- 特定の OS やソフトウェア環境の要件
- コスト最適化（大量のワークフロー実行時）

### セットアップ

1. リポジトリ/Organization 設定の「Actions」->「Runners」からランナーを追加
2. ランナーアプリケーションをダウンロードしてインストール
3. ランナーをサービスとして構成・起動

### ラベル

セルフホステッドランナーには自動的に以下のラベルが付与される:
- `self-hosted`
- OS ラベル: `linux`, `windows`, `macos`
- アーキテクチャラベル: `x64`, `arm`, `arm64`
- カスタムラベルの追加も可能

```yaml
runs-on: [self-hosted, linux, x64, gpu]
```

### ソフトウェア更新の期限

自動更新を無効にした場合、新しいバージョン（major / minor / patch）が利用可能になってから 63 日以内に更新しないと、ジョブが割り当てられなくなる。重要なセキュリティ更新が必要な場合は、更新するまで割り当てられない。期限は REST API の `GET /repos/{owner}/{repo}/actions/runners/deprecations/{version}`（organization は `/orgs/{org}/...`）で確認できる。

### セキュリティ上の注意

- パブリックリポジトリでのセルフホステッドランナーの使用は非推奨
- フォークからの PR がランナー上で任意のコードを実行できるリスクがある
- ランナーマシンは信頼できる環境に配置すること

---

---

## Actions Runner Controller (ARC)

Kubernetes 上でセルフホステッドランナーをスケールセットとして管理する仕組み。

- Helm チャートでデプロイする
- `RunnerScaleSet` カスタムリソースでスケールアウト/インを自動制御
- GitHub Apps または PAT で認証する

```yaml
# ワークフローでの使用例 — runner scale set 名 (installation name) をそのままラベルとして指定する
runs-on: arc-runner-set
```

runner group も構成している場合は、`group` に **runner group 名**、`labels` に scale set 名を指定する（`runs-on.group` に scale set 名を書くとランナーが選択されずジョブが待機し続ける）:

```yaml
runs-on:
  group: my-runner-group        # runner group 名
  labels: [arc-runner-set]      # runner scale set 名 (installation name)
```

詳細: https://docs.github.com/en/actions/hosting-your-own-runners/managing-self-hosted-runners-with-actions-runner-controller

---

## ネットワーク要件

GitHub ホステッドランナーの使用には、最低 70 kbps のアップロード/ダウンロード速度のネットワーク接続が必要。

`GET /meta` の `actions` キーが返す IP レンジは GitHub Actions 専用ではなくクラウドプロバイダーのリージョン全体を含むため、内部リソースの許可リストへの追加は推奨されない（静的 IP のラージランナーかセルフホステッドランナーを使う）。マルチクラウド対象の Linux ランナーは送信元 IP が Azure のレンジに限られないため、Azure / Microsoft のレンジだけを許可する方針（Microsoft Entra 条件付きアクセスを含む）は接続や認証を拒否することがある。

---

## Notes

### Runner images and Node versions

- `ubuntu-latest` は Ubuntu 26.04 を指す。Source: https://github.com/actions/runner-images/blob/main/README.md , https://github.com/actions/runner-images/issues/14748 (fetched 2026-12-24)
- Node 20 はランナーから削除済みで、JavaScript アクションは Node 24 で実行される。このスキルの例にある `actions/checkout@v4`・`setup-node@v4`・`cache@v4`・`upload-artifact@v4`・`download-artifact@v4`・`setup-python@v5`・`github-script@v7` は `node20` を宣言する旧版。実際のワークフローでは、入力と既定値の変更を確かめたうえで Node 24 対応の最新版を使う。Source: https://github.blog/changelog/2026-09-23-node-20-is-no-longer-available-in-github-actions/ (fetched 2026-12-24)

### ARM32 job execution retirement

- The announced retirement date for ARM32 job execution on GitHub-hosted Windows and Linux runners (December 8, 2026) has passed, following the end of support for node20 (Node 24 does not support ARM32). The supported architectures in the self-hosted runners reference are x64 and ARM64, while the default label list on the use-in-a-workflow page still reads `x64`, `ARM`, or `ARM64`
- Source: https://github.blog/changelog/2026-11-12-actions-for-arm32-linux-windows-retirement (fetched 2026-11-14)
- Source: https://docs.github.com/en/actions/concepts/runners/github-hosted-runners , https://docs.github.com/en/actions/reference/runners/github-hosted-runners , https://docs.github.com/en/actions/reference/runners/self-hosted-runners (fetched 2026-12-24)
- Source: https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/use-in-a-workflow (fetched 2026-12-24)
- Source: https://github.blog/changelog/2026-11-19-red-hat-enterprise-linux-runner-images-now-generally-available/ (fetched 2026-12-24)
