# GitHub Actions

[kubb-labs/action](https://github.com/kubb-labs/action) が pull request ごとに Studio build を公開する。コメントはベースブランチと前回実行に対して変更された生成ファイルを一覧する。Kubb 5.6.2 以降が必要で、リポジトリを Kubb Studio に追加すれば `KUBB_TOKEN` secret は不要。

## Signature / Usage

自分でワークフローを書く場合も、先に Studio にリポジトリを追加する（Projects › Edit でプロジェクトを紐付ける）。そのうえで次のワークフローを置く:

Adapted (not in the official docs): 公式の例は可変タグ `actions/checkout@v5` / `kubb-labs/action@v0` を使う。本スキルは 5.40.0 の公式例をそのまま載せ、コミット SHA への pin は再解決していない（Notes 参照）。

Adapted (not in the official docs): third-party Actions are pinned to the commit SHA of the tag shown in the trailing comment (resolved 2026-12-10) instead of a mutable tag.

```yaml
# .github/workflows/kubb.yml
name: Kubb build

on:
  pull_request:
    # `closed` deletes the pull request's Studio runner. GitHub leaves it out by default.
    types: [opened, synchronize, reopened, closed]
  # Each pull request compares with a build of its base branch, so list every branch pull requests target.
  push:
    branches: [main, 'release/**']

permissions:
  contents: write
  pull-requests: write
  # Lets the run prove to Kubb Studio which repository it is, in place of a KUBB_TOKEN secret.
  id-token: write

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5
      - uses: kubb-labs/action@40d1558c0f8ad1cfe42af0842146f7867bbaa0e0 # v0
```

fork の pull request の workflow には secrets も ID token も渡されないため、action はその build をスキップし理由をログに出す。

## Options / Props

| Permission | Lets the action |
|------------|-----------------|
| `pull-requests: write` | build コメントの投稿・更新 |
| `id-token: write` | GitHub の ID token を取得し、Studio が 1 時間有効の key に交換する。`token` を渡す場合は不要 |
| `contents: write` | リポジトリに Kubb 設定がないとき初期化用 pull request を開く。Settings › Actions › General の **Allow GitHub Actions to create and approve pull requests** も有効にする |

### Studio にリポジトリを追加する

Studio にワークフローを追加する pull request を開かせる:

1. Kubb Studio の **Settings › Organization › Integrations › GitHub** でリポジトリを所有する GitHub アカウントを接続
2. **Add repository** でリポジトリを選び **Open pull request** を選ぶ
3. その pull request をマージ（`.github/workflows/kubb.yml` が追加される）
4. リポジトリに `kubb.config.ts` が無ければ、最初の実行が 2 つ目の pull request `chore: initialize Kubb` を開く。これもマージする

token は作成も保存もしない。各 run が GitHub に ID token を求め、Studio でそのリポジトリだけに 1 時間有効な key に交換する。

### Trusted workflow

Studio はリポジトリごとに 1 つの workflow ファイルを信頼する。Studio からの pull request が `.github/workflows/kubb.yml` を pin する。別の workflow ファイルからの run は、信頼するファイル名を示すメッセージで拒否される。workflow ファイルを改名する、または別ファイルから action を動かす場合は、Studio の GitHub ページの **Repositories** タブで該当行の **Change workflow** を選んで pin を変える。

### CI key を使う

リポジトリが Studio に追加されていない場合や、GitHub App の無い self-hosted Studio のように Studio が GitHub に届かない場合は保存した key を使う。[ci.md](./ci.md) の Prerequisites のとおり CI key を作成し、Actions の secret `KUBB_TOKEN` として保存し、`token` として渡す。job に `id-token: write` は不要:

Adapted (not in the official docs): third-party Actions are pinned to the commit SHA of the tag shown in the trailing comment (resolved 2026-12-10) instead of a mutable tag.

```yaml
- uses: kubb-labs/action@40d1558c0f8ad1cfe42af0842146f7867bbaa0e0 # v0
  with:
    token: ${{ secrets.KUBB_TOKEN }}
```

### token を外す

`KUBB_TOKEN` で公開しているリポジトリは外せる:

1. Studio にリポジトリを追加する（Projects › Edit でプロジェクトを紐付ける）。GitHub ページの該当行が **Uses KUBB_TOKEN** と表示する
2. workflow の `permissions` に `id-token: write` を足し、`kubb-labs/action` の `token` input を削除する
3. マージする。次の build の後、行は **Connected** になる
4. 行の **Pin workflow** を選び workflow ファイルのパスを入力する
5. GitHub の `KUBB_TOKEN` secret を削除し、Studio の **Settings › Organization › Integrations › CI** で key を失効させる

### Dependencies

`kubb.config.ts` は plugin を import するため、action は build 前にプロジェクトの依存をインストールする。`package.json` の `dependencies` / `devDependencies` が Kubb を列挙し `node_modules` が無ければインストールする。lockfile ごとのコマンドは [reference/github-actions](../reference/github-actions.md) の Dependency install を参照。action の前の step が依存をインストールしていれば action は自前のインストールをスキップする。`install: false` でインストールを無効にできる。

> [!WARNING]
> install script は action と同じユーザーで動く。action は `token` などの input と runtime token を環境から外すが、残り（`env:` に設定した `GITHUB_TOKEN` など）は届く。job の `env:` に secret を置かない。
>
> 先行するインストール step は ID token を守らない。job に `id-token: write` があると、すべての `run` step が GitHub に ID token を求め、リポジトリの key に交換できる。依存の install script を信頼できない場合は action にインストールさせるか、`id-token: write` の無い別 job でインストールする。

キャッシュ付きでインストールして run を速くするには、action の前に step を足す。例は npm。pnpm / Yarn / Bun ではそのマネージャーの setup step とインストールコマンドを使う:

Adapted (not in the official docs): third-party Actions are pinned to the commit SHA of the tag shown in the trailing comment (resolved 2026-12-10) instead of a mutable tag.

```yaml
- uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5
- uses: actions/setup-node@a0853c24544627f65ddf259abe73b1d18a591444 # v5
  with:
    node-version: 24
    cache: npm
- run: npm ci
- uses: kubb-labs/action@40d1558c0f8ad1cfe42af0842146f7867bbaa0e0 # v0
```

### Supply-chain protection

action は `npm` / `npx` / `pnpm` / `yarn` / `bun` を `PATH` から名前で実行するため、[Aikido Safe Chain](https://github.com/AikidoSec/safe-chain) のようにそれらを shim するスキャナーはインストールされるパッケージを検査する。corepack がダウンロードする pnpm / Yarn の release は検査されない。それも検査するには、pnpm / Yarn を setup step でインストールする。

Safe Chain は action の前の step でインストールし、action が実行する各パッケージマネージャー（npm、ローカルに `kubb` が無いときのフォールバックの npx、lockfile が使うもの）の shim を検証する。Safe Chain はマネージャーごとに shim するので、npm の shim が動いても pnpm の shim が動くとは限らない。pnpm / Yarn では、この検証の前に setup step でインストールする。

Adapted (not in the official docs): third-party Actions are pinned to the commit SHA of the tag shown in the trailing comment (resolved 2026-12-10) instead of a mutable tag.

```yaml
- uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5
- uses: pnpm/action-setup@b906affcce14559ad1aafd4ab0e942779e9f58b1 # v4
- name: Install Safe Chain
  run: |
    curl -fsSL https://github.com/AikidoSec/safe-chain/releases/download/1.5.20/install-safe-chain.sh -o /tmp/install-safe-chain.sh
    echo "0ad25efe15d1fa56105157a454d647223e78eb0c53d1f85e3d10afcd722e7bfd  /tmp/install-safe-chain.sh" | sha256sum -c -
    sh /tmp/install-safe-chain.sh --ci
- name: Verify Safe Chain
  # Each line fails unless that manager's shim reports success. Keep npm, and add the manager your
  # lockfile uses, such as pnpm.
  run: |
    npm safe-chain-verify | grep -F 'OK: Safe-chain works!'
    # Check that npx is the shim before running it, or npx would fetch a registry package.
    test "$(command -v npx)" = "$(dirname "$(command -v npm)")/npx"
    npx safe-chain-verify | grep -F 'OK: Safe-chain works!'
    pnpm safe-chain-verify | grep -F 'OK: Safe-chain works!'
- uses: kubb-labs/action@40d1558c0f8ad1cfe42af0842146f7867bbaa0e0 # v0
```

## Notes

- Source: https://kubb.dev/docs/5.x/integrations/github-actions （kubb@5.40.0 の docs/5.x/integrations/github-actions.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): `snapshot` は `build` に（workflow 名 `Kubb build`、step id・output は `build-id` など、`runner` への改名、5.34.0, #4918）。`token` / `KUBB_TOKEN` が不要になり `id-token: write` による OIDC 交換が標準になった。Trusted workflow・token を外す手順・Dependencies・Supply-chain protection 節は docs diff 5.20 → 5.40 による（changelog に個別記録なし）
- 5.20 の本スキルは `actions/checkout` と `kubb-labs/action` をコミット SHA に pin していたが、5.40.0 の公式例は可変タグ（`@v5` / `@v0` / `setup-node@v5` / `pnpm/action-setup@v4`）。新しい SHA はここでは解決していない（SHA の確認には `gh` が必要）。本番ワークフローに使う前にコミット SHA へ pin し直すこと。Safe Chain の install script の sha256 `0ad25efe…` は公式ページの値で、ここでは再計算していない
- tarball URL を別 step に渡すには action に `id` を付けて `steps.<id>.outputs.tarball-url` を読む。入力・出力・実行時挙動は [reference/github-actions](../reference/github-actions.md)
- build は 7 日で失効する。デフォルトブランチ実行のスケジュールを検討する（[ci.md](./ci.md)）

## Related

- [ci.md](./ci.md)
- [studio.md](./studio.md)
- [gitlab.md](./gitlab.md)
- [reference/github-actions](../reference/github-actions.md)
