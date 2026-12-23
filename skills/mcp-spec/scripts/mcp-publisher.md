---
source: https://modelcontextprotocol.io/registry/quickstart
---

# mcp-publisher

Install, authentication, and publish commands for the `mcp-publisher` CLI, which publishes servers to the MCP Registry.

## Install mcp-publisher (macOS / Linux)

> **Warning**: This downloads a release binary into the current directory. It requires `cosign`. Homebrew (below) is the simpler option.

Adapted (not in the official docs): the quickstart pipes `releases/latest` straight into `tar`; this uses the pinned download-and-verify steps of the official GitHub Actions workflow, run in a subshell.

```bash
(
  set -euo pipefail
  MCP_PUBLISHER_VERSION=v1.8.1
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
)
```

Adapted (not in the official docs): the official one-liner ends with `&& sudo mv mcp-publisher /usr/local/bin/`. Split into extract and move, and move into a user-owned directory instead of using sudo. Assumes `${HOME}/.local/bin` is in PATH.

```bash
mkdir -p "${HOME}/.local/bin" && mv mcp-publisher "${HOME}/.local/bin/"
```

## Install mcp-publisher (Windows)

> **Warning**: This downloads a release binary and extracts it only if `cosign` verification succeeds.

Adapted (not in the official docs): the quickstart one-liner downloads `releases/latest` and extracts it without verification; this pins the version and verifies the Sigstore bundle first.

```powershell
& {
  $ErrorActionPreference = "Stop"
  if (-not (Get-Command cosign -ErrorAction SilentlyContinue)) { throw "cosign is required; nothing was downloaded" }
  $version = "v1.8.1"
  $arch = if ([System.Runtime.InteropServices.RuntimeInformation]::ProcessArchitecture -eq "Arm64") { "arm64" } else { "amd64" }
  $archive = "mcp-publisher_windows_$arch.tar.gz"
  $base = "https://github.com/modelcontextprotocol/registry/releases/download/$version"
  Invoke-WebRequest -Uri "$base/$archive" -OutFile $archive
  Invoke-WebRequest -Uri "$base/$archive.sigstore.json" -OutFile "$archive.sigstore.json"
  $global:LASTEXITCODE = 1
  cosign verify-blob --bundle "$archive.sigstore.json" --certificate-identity "https://github.com/modelcontextprotocol/registry/.github/workflows/release.yml@refs/tags/$version" --certificate-oidc-issuer "https://token.actions.githubusercontent.com" $archive
  if ($LASTEXITCODE -ne 0) { throw "signature verification failed; archive was not extracted" }
  tar xf $archive mcp-publisher.exe
  Remove-Item $archive, "$archive.sigstore.json"
}
# Move mcp-publisher.exe to a directory in your PATH
```

## Install mcp-publisher (Homebrew)

```bash
brew install mcp-publisher
```

## Verify the installation

```bash
mcp-publisher --help
```

The example output in the source lists `init` (create a server.json template), `login` (authenticate), `logout` (clear saved authentication), `publish` (publish server.json), `status` (update the status of a server version), and `validate` (validate server.json without publishing).

## Create a server.json template

```bash
mcp-publisher init
```

Run this in the server project directory. After generation, make the `name` in `server.json` match `mcpName` in `package.json`. The `description` field is limited to 100 characters.

Remote-only servers: publish without a package (no Node.js / npm needed). `init` still generates a `packages` entry, so replace the `packages` array with a `remotes` array:

```json
{
  "$schema": "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json",
  "name": "io.github.my-username/weather",
  "title": "Weather",
  "description": "A remote MCP server for weather information.",
  "repository": {
    "url": "https://github.com/my-username/mcp-weather-server",
    "source": "github"
  },
  "version": "1.0.0",
  "remotes": [
    {
      "type": "streamable-http",
      "url": "https://weather.example.com/mcp"
    }
  ]
}
```

## GitHub authentication

```bash
mcp-publisher login github
```

Organization namespaces (`io.github.orgname/*`) require organization Owner, and the device flow cannot currently grant them: use GitHub Actions OIDC or `mcp-publisher login github --token <YOUR_TOKEN>` (`read:org`).

GitHub authentication requires the `name` in `server.json` to be in the form `io.github.username/*` (or `io.github.orgname/*`). Enter the code at `https://github.com/login/device` (device code flow).

## DNS authentication (Ed25519)

> **Warning**: This generates a private key (`key.pem`) and passes the private key value as a command argument. Do not commit the key, and watch for leaks into shell history and logs.

```bash
MY_DOMAIN="example.com"

# Generate public/private key pair using Ed25519
openssl genpkey -algorithm Ed25519 -out key.pem

# Generate TXT record
PUBLIC_KEY="$(openssl pkey -in key.pem -pubout -outform DER | tail -c 32 | base64)"
echo "${MY_DOMAIN}. IN TXT \"v=MCPv1; k=ed25519; p=${PUBLIC_KEY}\""
```

Add the TXT record at your DNS provider, then log in once it has propagated (this may take a few minutes).

```bash
MY_DOMAIN="example.com"

PRIVATE_KEY="$(openssl pkey -in key.pem -noout -text | grep -A3 "priv:" | tail -n +2 | tr -d ' :\n')"
mcp-publisher login dns --domain "${MY_DOMAIN}" --private-key "${PRIVATE_KEY}"
```

Put the TXT record on the domain apex. Ed25519 `genpkey` needs OpenSSL 3.0 or later (macOS system LibreSSL lacks it). For ECDSA P-384 keys add `--algorithm ecdsap384`.

## HTTP authentication (Ed25519)

> **Warning**: This generates a private key (`key.pem`) and passes the private key value as a command argument. Do not commit the key.

```bash
# Generate public/private key pair using Ed25519
openssl genpkey -algorithm Ed25519 -out key.pem

# Generate mcp-registry-auth file
PUBLIC_KEY="$(openssl pkey -in key.pem -pubout -outform DER | tail -c 32 | base64)"
echo "v=MCPv1; k=ed25519; p=${PUBLIC_KEY}" > mcp-registry-auth
```

Host the generated `mcp-registry-auth` at `/.well-known/mcp-registry-auth` on your domain, then log in.

```bash
MY_DOMAIN="example.com"
PRIVATE_KEY="$(openssl pkey -in key.pem -noout -text | grep -A3 "priv:" | tail -n +2 | tr -d ' :\n')"
mcp-publisher login http --domain "${MY_DOMAIN}" --private-key "${PRIVATE_KEY}"
```

## Publish to the MCP Registry

> **Warning**: Publishing registers metadata in the MCP Registry (production, preview stage) and may not be easy to undo. Check the contents and version of `server.json` before running.

```bash
mcp-publisher publish
```

Run this while authenticated, in the server project directory that contains `server.json`.

## Change server status (delete / restore)

> **Warning**: This changes what the public Registry lists. Check the server name and version first.

```bash
# Delete a specific version
mcp-publisher status --status deleted --message "No longer maintained" \
  io.github.my-username/my-server 1.0.0

# Delete all versions
mcp-publisher status --status deleted --all-versions --message "Project archived" \
  io.github.my-username/my-server
```

## Verify the published result

```bash
curl "https://registry.modelcontextprotocol.io/v0.1/servers?search=io.github.my-username/weather"
```

`io.github.my-username/weather` is the example from the source. Replace it with your own server name.

## Notes

- Source: https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/fb2bcf7ed6be7c262d60b4323690b08d08b8c1ad/docs/registry/quickstart.mdx (`main` commit `fb2bcf7`, retrieved 2026-12-23; unversioned site path `/registry/`). Also `registry/authentication.mdx` and `registry/faq.mdx` at the same commit.
- The quickstart one-liner is `curl -L ... releases/latest ... | tar xz mcp-publisher && sudo mv mcp-publisher /usr/local/bin/`. This skill pins and verifies the download instead, and moves into the user-owned `${HOME}/.local/bin/` to avoid routine `sudo`.
- The MCP Registry is in preview; breaking changes or data resets may occur before GA (per the source).
- The official GitHub Actions workflow downloads a pinned release and verifies its Sigstore bundle with `cosign` (see the publish sample); the install steps above follow it with the same pinned version (`v1.8.1`).
- DNS / HTTP authentication via Google KMS / Azure Key Vault (using `gcloud` / `az`) is long and not included. See `registry/authentication.mdx` in the source.
- Publishing the package to npm (`npm adduser` / `npm publish --access public`) follows npm's procedure and is listed in the source as a prerequisite for `mcp-publisher`.
