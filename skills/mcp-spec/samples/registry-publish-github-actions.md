---
source: https://modelcontextprotocol.io/registry/github-actions
---

# Publish to the MCP Registry with GitHub Actions

Workflow that publishes an npm package and then the server to the MCP Registry on version tags, using GitHub OIDC.

`.github/workflows/publish-mcp.yml`:

Adapted (not in the official docs): `actions/checkout` / `actions/setup-node` pinned to commit SHAs and `registry-url` added to `setup-node` (see Notes).

```yaml
name: Publish to MCP Registry

on:
  push:
    tags: ["v*"] # Triggers on version tags like v1.0.0

jobs:
  publish:
    runs-on: ubuntu-latest
    permissions:
      id-token: write # Required for OIDC authentication
      contents: read
    env:
      MCP_PUBLISHER_VERSION: v1.8.1

    steps:
      - name: Checkout code
        uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5

      ### Publish underlying npm package:

      - name: Set up Node.js
        uses: actions/setup-node@a0853c24544627f65ddf259abe73b1d18a591444 # v5
        with:
          node-version: "lts/*"
          registry-url: "https://registry.npmjs.org"

      - name: Install dependencies
        run: npm ci

      - name: Run tests
        run: npm run test --if-present

      - name: Build package
        run: npm run build --if-present

      - name: Publish package to npm
        run: npm publish
        env:
          NODE_AUTH_TOKEN: ${{ secrets.NPM_TOKEN }}

      ### Publish MCP server:

      - name: Install cosign
        uses: sigstore/cosign-installer@6f9f17788090df1f26f669e9d70d6ae9567deba6 # v4.1.2

      - name: Download and verify mcp-publisher
        run: |
          set -euo pipefail
          os="$(uname -s | tr '[:upper:]' '[:lower:]')"
          arch="$(uname -m | sed 's/x86_64/amd64/;s/aarch64/arm64/')"
          archive="mcp-publisher_${os}_${arch}.tar.gz"
          base_url="https://github.com/modelcontextprotocol/registry/releases/download/${MCP_PUBLISHER_VERSION}"

          curl --fail --location --silent --show-error --output "$archive" "$base_url/$archive"
          curl --fail --location --silent --show-error --output "$archive.sigstore.json" "$base_url/$archive.sigstore.json"
          cosign verify-blob \
            --bundle "$archive.sigstore.json" \
            --certificate-identity "https://github.com/modelcontextprotocol/registry/.github/workflows/release.yml@refs/tags/${MCP_PUBLISHER_VERSION}" \
            --certificate-oidc-issuer "https://token.actions.githubusercontent.com" \
            "$archive"
          tar xzf "$archive" mcp-publisher
          rm -f "$archive" "$archive.sigstore.json"

      - name: Authenticate to MCP Registry
        run: ./mcp-publisher login github-oidc

      # Optional:
      # - name: Set version in server.json
      #   run: |
      #     VERSION=${GITHUB_REF#refs/tags/v}
      #     jq --arg v "$VERSION" '.version = $v' server.json > server.tmp && mv server.tmp server.json

      - name: Publish server to MCP Registry
        run: ./mcp-publisher publish
```

Trigger it:

```bash
git tag v1.0.0
git push origin v1.0.0
```

## Notes

- Source: https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/fb2bcf7ed6be7c262d60b4323690b08d08b8c1ad/docs/registry/github-actions.mdx (`main` commit `fb2bcf7`, retrieved 2026-12-23; unversioned site path `/registry/github-actions`). The source also has PAT and DNS variants (same download-and-verify step; `./mcp-publisher login github --token ...` / `./mcp-publisher login dns ...`); only the recommended OIDC workflow is reproduced.
- Changes from the official example: `registry-url` added to `setup-node` so that `NODE_AUTH_TOKEN` is written into `.npmrc`; `actions/checkout` and `actions/setup-node` pinned to commit SHAs (`# v5` marks the tag). `sigstore/cosign-installer` is already SHA-pinned in the source.
- The workflow pins `mcp-publisher` to a release (`MCP_PUBLISHER_VERSION: v1.8.1`, the value in the source) and verifies its Sigstore bundle with `cosign` before extracting it. Upgrade the version deliberately; do not switch to the mutable `releases/latest` URL. An "invalid audience" error means the binary is too old for the registry deployment.
- PAT variant: grant only what reads the organization role (classic `read:org`; fine-grained Members read-only), and store an organization token as an Environment secret on a protected environment (the source uses `environment: mcp-registry-publish`), restricted to the default branch / release tags, ideally with required reviewers. The `environment:` key alone protects nothing. Never publish from a `pull_request_target` workflow that checks out PR-head code, and avoid self-hosted runners for the publish job on public repositories. The MCP Registry is marked as preview in the source.
- The package registry secret (`NPM_TOKEN` here) is separate from MCP Registry authentication; OIDC needs `id-token: write` and no dedicated secret.
- Package verification requirements are in the registry package-types page of this skill.
