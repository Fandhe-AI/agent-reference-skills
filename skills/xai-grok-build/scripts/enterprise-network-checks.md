---
source: https://docs.grok.com/build/agents-window/enterprise/network-configuration
---

# Enterprise network checks

Test proxy, TLS inspection, and streaming connectivity to Grok Build backend services, and fetch managed configuration.

## Signature / Usage

### Test basic connectivity

Shows which SSL certificate is in use. You should see Amazon RSA. If you see your proxy provider (like Zscaler), SSL inspection is active.

```bash
curl -v https://api2.cursor.sh |& grep -C1 issuer:
```

### Test HTTP/1.1 streaming

You should see output appear line by line over 5 seconds. If it appears all at once after 5 seconds, your proxy is buffering streaming responses.

```bash
echo -ne "\x0\x0\x0\x0\x11{\"payload\":\"foo\"}" | \
  curl --http1.1 -No - -XPOST \
  -H "Content-Type: application/connect+json" \
  --data-binary @- \
  https://api2.cursor.sh/aiserver.v1.HealthService/StreamSSE
```

### Test HTTP/2 bidirectional streaming

Output should appear once per second. If buffered for 5 seconds, your proxy doesn't support HTTP/2 bidirectional streaming.

```bash
(for i in 1 2 3 4 5; do \
  echo -ne "\x0\x0\x0\x0\x12{\"payload\":\"foo$i\"}"; \
  sleep 1; \
done) | curl -No - -XPOST \
  -H "Content-Type: application/connect+json" \
  -T - \
  https://api2.cursor.sh/aiserver.v1.HealthService/StreamBidi
```

### Check the TUI login policy and fetch managed configuration

```text
grok inspect [--json]
grok setup
```

## Notes

- Source: https://docs.grok.com/build/agents-window/enterprise/network-configuration (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/enterprise (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/cli/reference (retrieved 2026-12-07)
- `grok inspect` shows which login policy loaded; `grok setup` fetches and installs managed configuration.
- The `grok` TUI needs `cli-chat-proxy.grok.com` and `auth.x.ai` (HTTPS, port 443); it honors `HTTPS_PROXY`, `HTTP_PROXY`, and `NO_PROXY`. If `x.ai` is blocked, the official page says to fetch the install script from `https://storage.googleapis.com/grok-build-public-artifacts/cli/unified/install.sh` (or `install.ps1` on Windows) instead; inspect it before running.
- Set proxy idle timeouts to at least 10 minutes to avoid premature disconnects during long model responses.
- The `api2.cursor.sh` host names above are verbatim from the official page; the page does not state the relationship between Grok Build and Cursor.
- Not listed here: the enterprise `requirements.toml` and `managed_config.toml` files (configuration, not commands) and MDM deployment steps; see the references below.

## Related

- [Enterprise network (TUI)](../references/terminal-ui/enterprise-network.md)
- [Enterprise configuration](../references/terminal-ui/enterprise-configuration.md)
- [MDM deployment](../references/enterprise/mdm-deployment.md)
- [Enterprise security controls](../references/terminal-ui/enterprise-security-controls.md)
