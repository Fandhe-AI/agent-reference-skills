# Security

`kubb.config.ts` の `security` オプション。spec の `$ref` が読めるローカルファイルとホストを決める。拒否されたファイル・ホストは `KUBB_ACCESS_REFUSED` で実行を失敗させる。

## Signature / Usage

```ts
import { defineConfig } from 'kubb/config'

export default defineConfig({
  security: {
    read: { allow: ['../shared-schemas'], deny: ['fixtures/private/**'] },
    net: { allow: ['specs.corp.internal'], deny: ['*.example.org'] },
  },
})
```

- ルールは CI や Kubb Studio runner を含め、Kubb が動く場所すべてに適用される
- `security` なしでは `kubb generate` / `kubb validate` / `unplugin-kubb` は全ファイル・全ホストを読む
- Kubb Studio runner は常に組み込みルール（下表）を適用する
- ケース別の設定例は公式 how-to の「Limit what a spec may read」を参照。Studio runner が本マシンで何をできるかは [permissions](./permissions.md)

## Options / Props

### Built-in rules

`security` を設定すると、Kubb は次のルールから始めて設定値を足す。

| Part | Built-in rule |
|------|---------------|
| Files | プロジェクト `root` の中と、ファイル `input` のフォルダー |
| Secret files | 常に拒否（下記 Secret files） |
| File endings | `.json`, `.yaml`, `.yml`, `.md` |
| Hosts | public ホストのみ |

### read

`$ref` が読めるローカルファイル。`false` は何も読まず、`true` は任意のフォルダーを読みファイル拡張子の検査を省く。

| Setting | Default | What it does |
|---------|---------|--------------|
| `read.allow` | `['.']` | `$ref` ファイルが入っているべきフォルダーまたは glob（`root` 基準）。エントリはプロジェクトフォルダーに追加される |
| `read.deny` | Secret files | `allow` の内側でも拒否する glob。エントリは secret リストに追加される |
| `read.extensions` | `.json`, `.yaml`, `.yml`, `.md` | `$ref` ファイルが持つべき拡張子。エントリはリストに追加される |

glob は `*` / `**` / `?` / ネストしない `{a,b}` グループを受け付ける。`[abc]` クラスと `!` 否定はなく、大文字小文字を区別する。スラッシュを含まない `deny` パターンは、どのフォルダーでもファイル名に一致する。

### net

Kubb がリクエストしてよいホスト。`false` はどこにも届かず、`true` は任意のホストに届く。

| Setting | Default | What it does |
|---------|---------|--------------|
| `net.public` | `true` | アドレスがすべて public なホストを許可する。`false` で `allow` のホストのみ |
| `net.allow` | `[]` | 常に許可するホスト（private も可）: `host` / `*.host` / `host:port` / IP アドレス |
| `net.deny` | `[]` | 常に拒否するホスト。`allow` より優先 |
| `net.proxy` | `false` | HTTP_PROXY / HTTPS_PROXY 経由で送る（下記 Proxy） |
| `net.transport` | `nodeTransport` | 接続を開くコード |

`localhost`・private ネットワークアドレス・クラウドの metadata アドレスは public ではない。リダイレクトのたびに同じルールで検査する。

### Secret files

`read: true` でも常に拒否されるファイル:

- `.env` と `.env.*`
- 鍵・証明書: `*.crt`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `*.cer`, `*.der`
- `.npmrc`, `.netrc`, `auth.json`, `token.json`, `kubeconfig*`
- `credentials*.json`, `credentials*.yaml`, `credentials*.yml`, `service-account*.json`
- `secret.*` と `secrets.*`
- `*.tfstate`, `*.tfvars`, `*.tfvars.json`
- `.git` / `.ssh` / `.aws` / `.kube` / `.gnupg` / `.docker` / `.kubb` 配下のすべて

## Notes

- Source: https://kubb.dev/docs/5.x/reference/security （kubb@5.40.0 の docs/5.x/reference/security.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): `security` was added in 5.29.0 (#4842). `kubb studio --allow-file-refs` was removed in the same release; use `security: { read: { allow: [...] } }` instead (changelog v5.29.0)
- Source inconsistency: [configuration](./configuration.md) の公式ページは `security` の型を `read` / `net` それぞれ `{ allow?: string[]; deny?: string[] }` までとして書くが、本ページと `@kubb/core` 5.40.0 の型定義（`dist/index.d.ts` の `SecurityRead` / `SecurityNet`）は `read.extensions`、`net.public`、`net.proxy`、`net.transport` も持つ。本ページの表は型定義と一致する。`net.allow` について型定義のコメントは `host` / `*.host` / `host:port` のみを挙げ、本ページの「or an IP address」は型定義のコメントに無い

### The input

config の `input` は常に読める。

- ファイル input のフォルダーは読める
- URL input のオリジン上の URL はすべて許可される
- git input のホストは許可される。`net` ルールが拒否するホスト上の git リポジトリは fetch されない

### Different rules per environment

config は TypeScript なので、環境に応じてルールを変えられる:

```ts
import { defineConfig } from 'kubb/config'

export default defineConfig({
  security: {
    // No network on a CI runner.
    net: process.env.CI ? false : { allow: ['specs.corp.internal'] },
  },
})
```

### Proxy

`net.proxy: true` では HTTP_PROXY / HTTPS_PROXY 経由で送る。接続は proxy が行うため、Kubb はホスト名のみ検査する。

NO_PROXY に載ったホストは直接接続になり、アドレス検査が行われる。エントリは `host` / `.host` / `host:port` / `*`。`10.0.0.0/8` のようなアドレス範囲には一致しない。

### Kubb Studio

| Run | Files it reads | What the `security` option can do |
|-----|----------------|-----------------------------------|
| A self-hosted Kubb Studio runner | The built-in rules | Open and close |
| A hosted Kubb Studio runner | Only the repository of a git input | Only close |

- "Only close" は deny リスト・`false`・`net.public: false` が効き、`allow` リストと `true` は効かないことを指す
- Studio は `security` オプションをどの permission でも変更できない（[permissions](./permissions.md)）

## Related

- [configuration](./configuration.md)
- [diagnostics](./diagnostics.md)
- [permissions](./permissions.md)
