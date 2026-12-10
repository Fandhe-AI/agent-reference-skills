# Publish packages

Source: https://biomejs.dev/guides/publish-packages

Biome のプラグインと設定を npm パッケージとして複数プロジェクトで共有する方法。パッケージは、エクスポートするプラグインルール・ルールのプリセット・設定を `biome-manifest.json`（または `biome-manifest.jsonc`）に列挙し、Biome が `node_modules/` から読み込む。manifest は Biome v2.6 以降が必要。それより前のバージョンへは「Support Biome versions before v2.6」の方法で設定を共有する。

エディタの補完・検証のため manifest に `"$schema": "./node_modules/@biomejs/biome/manifest_schema.json"` を足せる（`manifest_schema.json` は 2.6.10 の npm パッケージに同梱されトップレベルは `$schema` / `configs` / `plugins` / `version`、必須は `version` のみ）。

## Signature / Usage

### Publish plugin rules

1. パッケージルートに `biome-manifest.json` を作る。必須の `version` を設定し、`plugins.rules` に各ルール名とファイルを対応づける。ルールファイルは GritQL プラグインまたは JavaScript プラグイン（`linter/plugins.md`）:

```json
{
  "version": 1,
  "plugins": {
    "rules": [
      { "useCompanyLogger": "./rules/useCompanyLogger.grit" }
    ]
  }
}
```

2. `package.json` の `files` に manifest とルールファイルを追加し、`exports` の `biome` を manifest に対応づける:

```json
{
  "name": "@org/biome-plugins",
  "version": "1.0.0",
  "files": [
    "biome-manifest.json",
    "rules"
  ],
  "exports": {
    "biome": "./biome-manifest.json"
  }
}
```

3. パッケージを公開し、利用側にインストールして、`plugins` に `<PACKAGE_NAME>/<RULE_NAME>` を追加してルールを有効化する:

```json
{
  "plugins": ["@org/biome-plugins/useCompanyLogger"]
}
```

### Group rules into presets

プリセットは複数のルールを一度に有効にする。`plugins.presets` に有効化するルール名を宣言する（`recommended` と `strict` の例）:

```json
{
  "version": 1,
  "plugins": {
    "rules": [
      { "useCompanyLogger": "./rules/useCompanyLogger.grit" },
      { "noLegacyLibrary": "./rules/noLegacyLibrary.ts" }
    ],
    "presets": {
      "recommended": ["useCompanyLogger"],
      "strict": ["useCompanyLogger", "noLegacyLibrary"]
    }
  }
}
```

プリセットの有効化は `plugins` に `<PACKAGE_NAME>/presets/<PRESET_NAME>` を追加する:

```json
{
  "plugins": ["@org/biome-plugins/presets/recommended"]
}
```

### Re-export rules from another package

依存パッケージのルール・プリセットを自パッケージ名で再エクスポートできる。利用側の設定と suppression コメントは、将来ルールの実体を差し替えても動き続ける。`plugins.rules` では、オブジェクトが自パッケージ内のファイルに名前を対応づけ、文字列が依存からのルールまたはプリセットを再エクスポートする（仮想パッケージ `biome-ux-plugins` の `noExternalLinks` ルールと `minimal` プリセットを再エクスポートし、`noExternalLinks` を自前の `recommended` に含める例）:

```json
{
  "version": 1,
  "plugins": {
    "rules": [
      "biome-ux-plugins/noExternalLinks",
      "biome-ux-plugins/presets/minimal",
      { "useCompanyLogger": "./rules/useCompanyLogger.grit" },
      { "noLegacyLibrary": "./rules/noLegacyLibrary.ts" }
    ],
    "presets": {
      "recommended": [
        "useCompanyLogger",
        "biome-ux-plugins/noExternalLinks"
      ],
      "strict": ["useCompanyLogger", "noLegacyLibrary"]
    }
  }
}
```

`recommended` プリセットと、再エクスポートした `minimal` プリセット内のルール `useAnimationFallback` を有効化する:

```json
{
  "plugins": [
    "@org/biome-plugins/presets/recommended",
    "@org/biome-plugins/useAnimationFallback"
  ]
}
```

### Publish configurations

1. パッケージルートの `biome-manifest.json` で必須の `version` を設定し、`configs` に各設定名とファイルを対応づける:

```json
{
  "version": 1,
  "configs": [
    { "recommended": "./configs/recommended.json" },
    { "strict": "./configs/strict.json" }
  ]
}
```

2. `package.json` の `files` に manifest と設定ファイルを追加し、`exports` の `biome` を manifest に対応づける:

```json
{
  "name": "@org/biome-configs",
  "version": "1.0.0",
  "files": [
    "biome-manifest.json",
    "configs"
  ],
  "exports": {
    "biome": "./biome-manifest.json"
  }
}
```

3. 公開してインストールし、`extends` に `<PACKAGE_NAME>/configs/<CONFIG_NAME>` を追加する:

```json
{
  "extends": ["@org/biome-configs/configs/strict"]
}
```

### Re-export configurations from another package

設定も依存から再エクスポートできる。`configs` にパスの文字列を追加する（`biome-ux-plugins` の `nuxt` / `astro` 設定を再エクスポートする例）:

```json
{
  "version": 1,
  "configs": [
    "biome-ux-plugins/configs/nuxt",
    "biome-ux-plugins/configs/astro",
    { "recommended": "./configs/recommended.json" },
    { "strict": "./configs/strict.json" }
  ]
}
```

`nuxt` 設定は `extends` に `@org/biome-configs/configs/nuxt` を追加して使う:

```json
{
  "extends": ["@org/biome-configs/configs/nuxt"]
}
```

### Help people find your package

`package.json` に `biome-plugin` キーワードを追加すると npm 検索で見つけてもらえる:

```json
{
  "name": "@org/biome-configs",
  "version": "1.0.0",
  "keywords": ["biome-plugin"]
}
```

### Support Biome versions before v2.6

2.6 より前の Biome は manifest を読まないが、パッケージが直接エクスポートした設定を `extends` できる。そのバージョンのサポートが要る場合のみ使う。

1. `package.json` の `exports` の `./biome` エントリを設定ファイルに対応づける（`@org/shared-configs/biome` をエクスポートする例）:

```json
{
  "name": "@org/shared-configs",
  "type": "module",
  "exports": {
    "./biome": "./biome.json"
  }
}
```

2. 利用側に `@org/shared-configs` をインストールし、`extends` に `@org/shared-configs/biome` を追加する:

```json
{
  "extends": ["@org/shared-configs/biome"]
}
```

## Notes

- Biome は作業ディレクトリから `@org/shared-configs` を解決する。CLI ではコマンドを実行したディレクトリ（通常は `package.json` のあるディレクトリ）、language server ではプロジェクトルート
- `.` で始まる、または `.json` / `.jsonc` で終わるパスは相対パスとして扱われ、`node_modules/` からは探されない。Node.js のパッケージ解決は Node.js のドキュメントを参照
- `biome-plugin` キーワードや manifest の `plugins` はプラグイン配布の文脈でも使う。プラグインの書き方は `linter/plugins.md`、共有設定は `big-projects.md`
- 公式にこのページは 2.6 で新設された（旧 `big-projects` の npm 共有節の拡張）
- Source: https://biomejs.dev/guides/publish-packages/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)

## Related

- [Big Projects](./big-projects.md)
- [Configure Biome](./configure-biome.md)
