---
source: https://developers.cloudflare.com/pages/configuration/build-image/
---

# Build image

Languages, tools, build environment, version overrides and deprecation policy of the Pages build image (v3 current; v1 and v2 legacy).

## Signature / Usage

Pin a version with an environment variable (**Settings** > **Variables and Secrets**, for example `NODE_VERSION`) or a file in the project root. To pin a framework, put it in the package manager config, for example:

```json
{
	"dependencies": {
		"vite": "^6.0.0"
	}
}
```

## Options / Props

Languages and runtime, v3 build system (the first of three version tabs in the source):

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Go | env `GO_VERSION` | 1.24.3 | Any version. |
| Node.js | env `NODE_VERSION`; files `.nvmrc`, `.node-version` | 22.23.4 | Any version. |
| Bun | env `BUN_VERSION` | 1.4.4 | Any version. |
| Python | env `PYTHON_VERSION`; files `.python-version`, `runtime.txt` | 3.13.3 | Any version. |
| Ruby | env `RUBY_VERSION`; file `.ruby-version` | 3.4.4 | Any version. |

Tools, v3:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Bundler | — | 2.6.9 | Corresponds with Ruby version. |
| Embedded Dart Sass | env `EMBEDDED_DART_SASS_VERSION` | 1.62.1 | Up to 1.62.1. |
| gem | — | 3.6.9 | Corresponds with Ruby version. |
| Hugo | env `HUGO_VERSION` | 0.147.7 | Any version. |
| npm | — | 10.9.9 | Corresponds with Node.js version. |
| pip | — | 26.2.2 | Corresponds with Python version. |
| pipx | — | 1.7.1 | — |
| pnpm | env `PNPM_VERSION` | 10.11.1 | Any version. |
| Poetry | — | 2.1.3 | — |
| Yarn | env `YARN_VERSION` | 4.9.1 | Any version. |
| Zola | env `ZOLA_VERSION` | 0.22.1 | Any version. |

Legacy v2 defaults (second tab): Go 1.21.0, Node.js 18.17.1, Bun 1.4.4, Python 3.11.5, Ruby 3.2.2, Bundler 2.4.10, gem 3.4.10, Hugo 0.118.2, npm 9.6.7, pip 26.2.2, pipx 1.2.0, pnpm 8.7.1, Poetry 1.6.1, Yarn 3.6.3, Zola 0.22.1.

Legacy v1 defaults (third tab): Go 1.14.4, Node.js 12.18.0, PHP 5.6 (5.6, 7.2, 7.4 only), Python 2.7 (2.7, 3.5, 3.7 only), Ruby 2.7.1 (2.6.2 to 2.7.5), Swift 5.2.5 (any 5.x), Elixir 1.7, Erlang 21, Java 8, .NET 3.1.302, Hugo 0.54.0, Yarn 1.22.4 (0.2.0 to 1.22.19), Zola requires `ZOLA_VERSION` (0.5.0 and up), `NPM_VERSION` for npm.

Other settings:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `SKIP_DEPENDENCY_INSTALL` | env (`1` or `true`) | — | Disable automatic dependency installation and run a custom install command. |
| `SSL_CERT_FILE` | env | `/etc/ssl/certs/ca-certificates.crt` | CA bundle for runtimes with bundled certificates. |
| `PIP_CERT` | env | `/etc/ssl/certs/ca-certificates.crt` | CA bundle for pip. |
| `REQUESTS_CA_BUNDLE` | env | `/etc/ssl/certs/ca-certificates.crt` | CA bundle for Python requests. |
| `NODE_OPTIONS` | env | `--use-openssl-ca` | Added to your own `NODE_OPTIONS` unless it already contains `--use-openssl-ca` or `--use-bundled-ca`. |

## Notes

- Cloudflare's Pages landing page says "For new static sites and full-stack applications, start with Cloudflare Workers" (Workers supports static assets, framework guides and Git-connected builds); see the cloudflare-workers skill (static-assets/migrate-from-pages).
- The source twin renders the v3, v2 and v1 tab contents one after another without labels. The mapping used here follows the docs site's build environment data files (`src/content/pages-build-environment/v3.yaml`, `v2.yaml`, `v1.yaml`; v3 has `enable_date` 2025-05-30), unchanged between the previous and current pin. The v3 default versions (for example Node.js 22.23.4) are updated in these data files over time, so confirm in the dashboard.
- Build environment: gVisor container, x86_64; Ubuntu 22.04.2 for the first two tabs (v3, v2) and Ubuntu 20.04.5 for the third (v1).
- v3 does not support: Node.js version codenames (`hydrogen`, `lts/hydrogen`), Yarn version detection from `yarn.lock`, pnpm version detection from `pnpm-lock.yaml`, Node.js and package manager detection from `package.json` `engines`, and `pipenv` / `Pipfile`.
- Migrating v2 to v3: Pages project > **Settings** > **Build** > **Build system version** > select **Version 3 (latest)**. If you relied on default tool versions, builds may fail; pin the versions you need.
- Deprecation policy as written in the source: projects on the v1 build image were automatically moved to v3 on 2026-09-15; projects on the v2 build image will be automatically moved to v3 on 2027-02-23. Cloudflare gives six months' notice via the Cloudflare Changelog (https://developers.cloudflare.com/changelog/product/pages/), dashboard notifications, and email. The v3 image receives rolling updates with no further major build image version changes.
- Preinstalled software updates (apply only when the default version is not overridden): minor versions may update without notice (tools not following semantic versioning, for example Bun or Hugo, get 3 months' notice for breaking changes); major versions move to the next LTS with 3 months' notice. Pin versions to avoid surprises.
- When the build starts, the framework version declared in the package manager config is installed using your package manager unless already cached.
- Example pin: set `NODE_VERSION` to `20.19.0` or add `.node-version` / `.nvmrc` containing `20.19.0`.
- For the build image used by Cloudflare Workers, see Workers Builds build image (https://developers.cloudflare.com/workers/ci-cd/builds/build-image/).
- Source: https://developers.cloudflare.com/pages/configuration/build-image/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [Build configuration](./build-configuration.md)
- [Build caching](./build-caching.md)
- [Monorepos](./monorepos.md)
