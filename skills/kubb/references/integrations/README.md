# integrations

| Name | Description | Path |
|------|-------------|------|
| CI builds | `kubb studio build` が CI ランナー上で生成コードのインストール可能な package を作成し、Studio にアップロードして… | [ci.md](./ci.md) |
| GitHub Actions | `kubb-labs/action` が pull request ごとに Studio build を公開し、ベースブランチや前回実行と生成ファイルを… | [github-actions.md](./github-actions.md) |
| GitLab CI | GitLab の job が merge request と protected branch ごとに `kubb studio build` を実行し、ターゲットブラン… | [gitlab.md](./gitlab.md) |
| Integrations overview | Kubb を CLI 以外の場所（Kubb Studio、CI build、ビルドツール plugin、openapi-import、AI アシスタント）から… | [overview.md](./overview.md) |
| Kubb Studio | Kubb Studio（https://kubb.studio）に `kubb.config.ts` のあるローカルプロジェクトを接続し、… | [studio.md](./studio.md) |
| openapi-import | `*.openapi.yaml` を TypeScript モジュールのように import し、`kubb.config.ts` の全 plugin の出力を… | [openapi-import.md](./openapi-import.md) |
