---
source: https://modelcontextprotocol.io/registry/authentication
---

# Registry Authentication

Publishing to the official MCP Registry requires authentication. The method chosen determines the namespace of the server name.

## Signature / Usage

```bash
# GitHub (OAuth device flow)
mcp-publisher login github

# DNS (Ed25519 private key)
MY_DOMAIN="example.com"
PRIVATE_KEY="$(openssl pkey -in key.pem -noout -text | grep -A3 "priv:" | tail -n +2 | tr -d ' :\n')"
mcp-publisher login dns --domain "${MY_DOMAIN}" --private-key "${PRIVATE_KEY}"

# HTTP (Ed25519 private key)
mcp-publisher login http --domain "${MY_DOMAIN}" --private-key "${PRIVATE_KEY}"
```

ECDSA P-384 keys need the `--algorithm` flag (default `ed25519`):

```bash
MY_DOMAIN="example.com"

PRIVATE_KEY="$(openssl ec -in key.pem -noout -text | grep -A4 "priv:" | tail -n +2 | tr -d ' :\n')"
mcp-publisher login dns --algorithm ecdsap384 --domain "${MY_DOMAIN}" --private-key "${PRIVATE_KEY}"
```

## Options / Props

| Authentication | Name Format | Example Name |
| --- | --- | --- |
| GitHub-based | `io.github.username/*` or `io.github.orgname/*` | `io.github.alice/weather-server` |
| domain-based | `com.example.*/*` | `io.modelcontextprotocol/everything` |

| Method | Proof | Key types shown |
| --- | --- | --- |
| GitHub | OAuth flow initiated by `mcp-publisher` (device code at `https://github.com/login/device`) | n/a |
| DNS | DNS TXT record `"v=MCPv1; k=ed25519; p=<PUBLIC_KEY>"` (or `k=ecdsap384`) | Ed25519, ECDSA P-384, Google KMS, Azure Key Vault |
| HTTP | File hosted at `/.well-known/mcp-registry-auth` containing `v=MCPv1; k=ed25519; p=<PUBLIC_KEY>` (or `k=ecdsap384`) | Ed25519, ECDSA P-384, Google KMS, Azure Key Vault |

Generating a DNS TXT record (Ed25519):

```bash
MY_DOMAIN="example.com"

# Generate public/private key pair using Ed25519
openssl genpkey -algorithm Ed25519 -out key.pem

# Generate TXT record
PUBLIC_KEY="$(openssl pkey -in key.pem -pubout -outform DER | tail -c 32 | base64)"
echo "${MY_DOMAIN}. IN TXT \"v=MCPv1; k=ed25519; p=${PUBLIC_KEY}\""
```

Generating the HTTP auth file (Ed25519):

```bash
openssl genpkey -algorithm Ed25519 -out key.pem
PUBLIC_KEY="$(openssl pkey -in key.pem -pubout -outform DER | tail -c 32 | base64)"
echo "v=MCPv1; k=ed25519; p=${PUBLIC_KEY}" > mcp-registry-auth
```

### Personal vs. organization namespaces

GitHub authentication always grants the personal namespace `io.github.<your-username>/*`. Publishing under `io.github.<orgname>/*` requires being an **Owner** of the organization; ordinary membership is no longer sufficient.

`mcp-publisher login github` (interactive device flow) cannot currently publish to an organization namespace, because GitHub App user tokens cannot read organization memberships. Use GitHub Actions (OIDC) or a Personal Access Token (`mcp-publisher login github --token <YOUR_TOKEN>`):

| Token type | Required permission (no repository scopes) |
| --- | --- |
| Classic PAT | `read:org` scope |
| Fine-grained PAT | Organization permissions → Members → Read-only (bound to a single resource owner) |

### Troubleshooting HTTP verification

The Registry fetches the file from its own infrastructure (Google Cloud), so a successful local `curl` does not prove that login will work. It sends `GET https://<domain>/.well-known/mcp-registry-auth` with `Accept: text/plain` and `User-Agent: mcp-registry/1.0`; it needs `200 OK` (redirects are not followed), a body of at most 4096 bytes, within 10 seconds. To see what the Registry sees:

```bash
curl -sS -o - -w '\n%{http_code}\n' \
  -H 'Accept: text/plain' \
  -A 'mcp-registry/1.0' \
  https://example.com/.well-known/mcp-registry-auth
```

## Notes

- The DNS TXT record must be on the domain **apex** (e.g. `example.com`), not under a selector such as `_mcp-auth.example.com` or `_mcp-registry.example.com`. When rotating keys, remove retired MCP authentication records that are no longer needed, keeping keys still in use and unrelated TXT records. The Registry tries all valid published MCP keys.
- The Ed25519 path requires OpenSSL 3.0 or later. macOS ships LibreSSL, whose `genpkey` fails with `Algorithm Ed25519 not found`; install `openssl@3` and invoke its full path (e.g. `/opt/homebrew/opt/openssl@3/bin/openssl` on Apple Silicon, `/usr/local/opt/openssl@3/bin/openssl` on Intel). The ECDSA P-384 path works on LibreSSL.
- The `--algorithm` flag (default `ed25519`) must match the `k=` field of the published proof record.
- Each login prints an `Expected proof record:` line; compare its `k=` and `p=` with the published record (`dig TXT example.com +short` for DNS). On signature mismatch the Registry error lists fingerprints of the published keys it tried.
- HTTP verification fails on WAF / bot challenges, geo-blocks or allowlists that exclude Google Cloud, an unreachable `AAAA` record, redirects, or an HTML page served with `200 OK`. Addresses resolving to loopback, private, link-local or carrier-grade NAT ranges are refused.

- With GitHub authentication, the server name in `server.json` **MUST** be `io.github.username/*` (or `io.github.orgname/*`). With domain-based authentication, it **MUST** be `com.example.*/*` where `com.example` is the reverse-DNS form of the domain.
- DNS TXT records may take several minutes to propagate before `mcp-publisher login dns` succeeds.
- Google KMS and Azure Key Vault variants use `mcp-publisher login dns|http google-kms|azure-key-vault` with `--domain` and `--resource` (Google) or `--vault` / `--key` (Azure); an initial login attempt prints the "Expected proof record". The full command sequences (gcloud / az) are in the official page.
- Source: https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/fb2bcf7ed6be7c262d60b4323690b08d08b8c1ad/docs/registry/authentication.mdx (`main` commit `fb2bcf7`, retrieved 2026-12-23; unversioned site path `/registry/`). Preview status: breaking changes or data resets may occur.

## Related

- [server.json](./server-json.md)
- [MCP Registry](./registry-about.md)
