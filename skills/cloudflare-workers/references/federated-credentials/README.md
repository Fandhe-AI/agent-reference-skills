# Federated credentials (OIDC)

| Name | Description | Path |
| --- | --- | --- |
| Overview | `federated_credentials` / `oidc_tokens` の選択基準、動作の流れ、最小例 | [overview.md](./overview.md) |
| Anthropic | Claude API への WIF 設定、SDK 利用、エラーコード | [anthropic.md](./anthropic.md) |
| AWS | IAM trust policy、`fetch()` / SDK v3 `handle()`、エラーコード | [aws.md](./aws.md) |
| Custom provider gateways | RPC / host allowlist 型 gateway Worker（Azure Blob） | [custom-provider-gateways.md](./custom-provider-gateways.md) |
| Google Cloud | Workload Identity Federation、サービスアカウント借用、Workspace 委任、Cloud Run | [google-cloud.md](./google-cloud.md) |
| OIDC identity | Worker ID / Preview ID、issuer、JWT claims、セキュリティ、制限 | [oidc-identity.md](./oidc-identity.md) |
| OIDC tokens | `getToken()`、JWT 検証、エラー | [oidc-tokens.md](./oidc-tokens.md) |
| OpenAI | OpenAI API への WIF 設定、SDK 利用、エラーコード | [openai.md](./openai.md) |
