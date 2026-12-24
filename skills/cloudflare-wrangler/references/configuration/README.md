# configuration

| Name | Description | Path |
| --- | --- | --- |
| Wrangler Configuration Overview | Config file formats, sample config, and pointers | [overview.md](./overview.md) |
| Top-level, Inheritable and Non-inheritable Keys | Key classes and their inheritance across environments | [top-level-keys.md](./top-level-keys.md) |
| Automatic Provisioning | Auto-create resources on deploy without IDs | [automatic-provisioning.md](./automatic-provisioning.md) |
| Types of Routes | Custom Domains, zone routes, simple route, workers.dev | [routes.md](./routes.md) |
| Triggers | Cron triggers for scheduled handlers | [triggers.md](./triggers.md) |
| Observability | observability logs / traces, sampling, query string redaction and Issues settings | [observability.md](./observability.md) |
| Limits | cpu_ms and subrequests limits | [limits.md](./limits.md) |
| Storage Bindings | D1, KV, R2, Hyperdrive, Vectorize keys | [bindings-storage.md](./bindings-storage.md) |
| Durable Objects Bindings | durable_objects, exports and legacy migrations | [bindings-durable-objects.md](./bindings-durable-objects.md) |
| Workflows Binding | workflows binding and Workflow exports | [bindings-workflows.md](./bindings-workflows.md) |
| Queues Bindings | Queue producers and consumers | [bindings-queues.md](./bindings-queues.md) |
| Service and Dispatch Bindings | services and dispatch_namespaces | [bindings-services-dispatch.md](./bindings-services-dispatch.md) |
| Other Bindings | vars, browser, email, Flagship, Images, AI, AI Search, Analytics, mTLS, rate limit scope | [bindings-misc.md](./bindings-misc.md) |
| Identity Bindings | federated_credentials and oidc_tokens keys | [bindings-identity.md](./bindings-identity.md) |
| Assets | Static assets configuration | [assets.md](./assets.md) |
| Containers | Containers default scheduling policy, instance types, SSH and authorized keys | [containers.md](./containers.md) |
| Containers durable_object Policy | Beta scheduling policy with named images | [containers-durable-object-policy.md](./containers-durable-object-policy.md) |
| Bundling Configuration | rules, find_additional_modules, python_modules | [bundling-rules.md](./bundling-rules.md) |
| Bundling | esbuild bundling, module types, NODE_ENV, no-bundle | [bundling.md](./bundling.md) |
| Custom Builds | build command and WRANGLER_COMMAND | [custom-builds.md](./custom-builds.md) |
| Local Development Settings | dev block keys | [dev-settings.md](./dev-settings.md) |
| Secrets and Local Dev Variables | secrets.required, .dev.vars and .env | [secrets.md](./secrets.md) |
| Module Aliasing | alias field | [module-aliasing.md](./module-aliasing.md) |
| Source Maps | upload_source_maps | [source-maps.md](./source-maps.md) |
| Workers Sites | Deprecated site key | [workers-sites.md](./workers-sites.md) |
| Proxy Support | HTTP(S)_PROXY variables | [proxy-support.md](./proxy-support.md) |
| Source of Truth | Config vs dashboard, keep_vars | [source-of-truth.md](./source-of-truth.md) |
| Generated Wrangler Configuration | .wrangler/deploy/config.json redirect | [generated-config.md](./generated-config.md) |
| Environments | env.<name> configuration and selection | [environments.md](./environments.md) |
| System Environment Variables | `CLOUDFLARE_*` and `WRANGLER_*` variables | [system-environment-variables.md](./system-environment-variables.md) |
| Install and Update | Install, check version, update Wrangler | [install-and-update.md](./install-and-update.md) |
| Authentication Profiles | Named logins bound to directories (beta) | [profiles.md](./profiles.md) |
| Deprecations | Deprecated and removed features by version | [deprecations.md](./deprecations.md) |
| Migrate v3 to v4 | Wrangler v4 breaking changes | [migration-v3-to-v4.md](./migration-v3-to-v4.md) |
| Migrate v2 to v3 | Wrangler v3 upgrade notes | [migration-v2-to-v3.md](./migration-v2-to-v3.md) |
| Migrate v1 to v2 | Wrangler v2 upgrade and webpack ejection | [migration-v1-to-v2.md](./migration-v1-to-v2.md) |
| Legacy Wrangler v1 | Archived v1 install, auth, config, webpack, commands | [legacy-wrangler-v1.md](./legacy-wrangler-v1.md) |
