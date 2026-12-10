# Big Projects

Source: https://biomejs.dev/configuration/big-projects

## モノレポでの Biome 設定

大規模プロジェクトやモノレポで Biome を効果的に設定する方法。

## Multiple configuration files

Biome uses the nearest `biome.json`: starting from the folder where it is run and walking up through parent folders, the first one found applies. You can apply different configuration per project or folder. For example, given `app/backend/biome.json` and `app/frontend/biome.json`, with `app/frontend/legacy-app` / `app/frontend/new-app` having no configuration of their own, running in `app/backend` uses the former, and running in `legacy-app` / `new-app` uses `app/frontend/biome.json`.

## ルート設定

Place a `biome.json` at the project root. Put the settings shared by all packages in it (e.g. the linter's `preset: "recommended"` and the formatter's `lineWidth: 120` / `indentStyle: "space"` / `indentWidth: 4`). Whether nested configurations follow this configuration is up to each nested configuration.

## ネスト設定

各パッケージに独自の `biome.json` を配置し、ルート設定を継承する。

```json
{
  "root": false,
  "extends": "//"
}
```

- `"root": false` -- indicates that this file is not the root configuration (required in nested configurations)
- `"extends": "//"` -- inherits the root configuration (the project's root biome.json, regardless of where the nested configuration is located). When using `"//"`, `"root": false` is implied and can be omitted

Example: `packages/logger` turns `noConsole` off, and `packages/generate` disables the formatter because its files are generated:

```json
{
  "root": false,
  "extends": "//",
  "linter": {
    "rules": {
      "suspicious": {
        "noConsole": "off"
      }
    }
  }
}
```

Whether you run `biome` from the root or from any package, the settings of both configuration files are applied.

If a vendored folder or Git submodule contains a separate Biome project without `"root": false`, Biome may discover its nested configuration. In that case, ignore the whole nested project with `files.includes`.
## 独立設定

If you omit `extends`, the configuration does not inherit the root configuration and is fully independent (e.g. `packages/analytics`, maintained by another team with different conventions, is `{ "root": false, "formatter": { "lineWidth": 100 } }`).

## 共有設定

`extends` is the mechanism for splitting configuration across multiple files and sharing it. `"extends": "//"` is a shortcut for a nested configuration to inherit the root configuration; otherwise, specify paths to other configurations as an array. Entries are resolved relative to the path of `biome.json` and processed in the listed order, with later files overriding earlier ones. An `extends`-ed file may itself `extends` other files. Relative paths inside a shared configuration are resolved against the directory of the configuration that `extends` it, not the shared file (the same applies to plugin paths by default). For loading plugins bundled with a shared configuration, see `linter/plugins.md`.

### 相対パスで共有

```json
{
  "extends": ["./common.json"]
}
```

### NPM パッケージで共有

```json
{
  "extends": ["@org/shared-configs/biome"]
}
```

NPM パッケージ側の `package.json` で exports を設定する:

```json
{
  "exports": {
    "./biome": "./biome.json"
  }
}
```

From 2.6, distribution via `biome-manifest.json` is recommended (`publish-packages.md`). The direct `exports` specification above is the method for supporting Biome versions earlier than 2.6.

### Sharing `common.json` between `backend/` and `frontend/`

Place `common.json` at the repo root, and have each `biome.json` inherit it with `{ "extends": ["../common.json"] }`. With the contents of `common.json` (`files.includes: ["src/**/*.js", "test/**/*.js"]`, `linter.includes: ["**", "!test/**"]`), running from `frontend/` formats `frontend/src` and `frontend/test` and lints only `frontend/src` (paths are interpreted relative to the folder containing `biome.json`). In this setup both are root configurations, so you cannot run from the repo root unless you point to one of them with `--config-path`.

## Notes

- The official `/guides/big-projects` moved to `/configuration/big-projects` (the page is titled "Use in big projects"). In 2.6, npm distribution of shared configuration was split out to `/guides/publish-packages` (`publish-packages.md`)
- Source: https://biomejs.dev/configuration/big-projects/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
