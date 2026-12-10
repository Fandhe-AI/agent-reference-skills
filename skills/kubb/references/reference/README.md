# reference

| Name | Description | Path |
|------|-------------|------|
| Configuration (kubb.config.ts) | `kubb.config.ts` は Kubb の実行を制御する（読む spec・書き込み先・実行する plugin）。`defineConfig`… | [configuration.md](./configuration.md) |
| Deprecations | Kubb v6 で削除される v5 の API 一覧。大半は警告のみで動作するが、`@kubb/core` から `@kubb/kit` へ移った helper は旧名で `KUBB_MOVED_TO_KIT` により失敗する… | [deprecations.md](./deprecations.md) |
| Diagnostics | ビルド失敗時に Kubb が表示する診断メッセージの仕様（docs 5.x…） | [diagnostics.md](./diagnostics.md) |
| GitHub Action (inputs / outputs) | `kubb-labs/action@v0` は `kubb studio build` で Studio build を公開し、結果を pull request に書く action… | [github-actions.md](./github-actions.md) |
| JSX renderer | `kubb/jsx` は `@kubb/renderer-jsx` を背景とする JSX ベースの renderer。`kubb/kit` の… | [jsx.md](./jsx.md) |
| Kit API (`kubb/kit`) | プラグイン・adapter・parser・storage を書くためのツールキット（docs 5.x…） | [kit-api.md](./kit-api.md) |
| Permissions | Kubb Studio が `kubb studio` を動かすマシン上でできることを個別に許可する仕組み… | [permissions.md](./permissions.md) |
| Shared plugin options | 全 generator plugin が受け付ける共通オプション（`output` / `group` / `include`… | [plugin-options.md](./plugin-options.md) |
| Extension registry | レビュー済みの plugin / adapter / parser を列挙する Kubb extension registry の… | [registry.md](./registry.md) |
| Security (`security` option) | `kubb.config.ts` の `security` オプション。spec の `$ref` が読めるローカルファイルとホストを決める… | [security.md](./security.md) |
