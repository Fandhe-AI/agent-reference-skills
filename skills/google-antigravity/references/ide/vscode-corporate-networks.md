---
source: https://antigravity.google/docs/ide/extensions/vscode#corporate-networks
---

# VS Code extension: corporate networks

If your organization routes traffic through a proxy or inspects TLS traffic, configure the following before you start VS Code.

## Signature / Usage

Point `NODE_EXTRA_CA_CERTS` at a PEM file that contains the root certificate. On macOS and Linux:

```bash
export NODE_EXTRA_CA_CERTS="$HOME/certs/corporate-root-ca.pem"
code .
```

On Windows, set it persistently from PowerShell or Command Prompt, then restart VS Code:

```powershell
setx NODE_EXTRA_CA_CERTS "C:\certs\corporate-root-ca.pem"
```

## Options / Props

| Variable / setting | Description |
| --- | --- |
| `HTTP_PROXY`, `HTTPS_PROXY`, `NO_PROXY` | Standard proxy variables used by the extension and its background server. |
| `http.proxy`, `http.noProxy` | VS Code settings copied into the variables above if those are not set. |
| `NODE_EXTRA_CA_CERTS` | PEM file with the root certificate so the extension's own requests, including the download of the background server, trust the certificate chain. |
| `SSL_CERT_FILE`, `NODE_USE_SYSTEM_CA` | Used by the background `agy` server to read certificates from the OS trust store. |

## Notes

- **Proxy servers**: The extension and its background server use the standard `HTTP_PROXY`, `HTTPS_PROXY`, and `NO_PROXY` environment variables. If those variables are not set, the extension copies VS Code's `http.proxy` and `http.noProxy` settings into them; environment variables always take precedence. The extension keeps `localhost` and `127.0.0.1` in the proxy bypass list so it can always reach the local `agy` background server.
- **Custom root CA certificates**: If a TLS inspection proxy (such as Zscaler) re-signs traffic with your organization's root certificate, trust that certificate in two places: (1) the operating system trust store (Keychain Access on macOS, the Windows certificate store, or your distribution's CA bundle on Linux), which is required for the agent to reach Google services; (2) `NODE_EXTRA_CA_CERTS`, set in your environment before you launch VS Code.
- Source: https://antigravity.google/docs/ide/extensions/vscode (retrieved 2026-12-07)

## Related

- [vscode](./vscode.md)
