# Network Security Configuration

Declarative XML configuration (`res/xml/network_security_config.xml`) for customizing trusted CAs, cleartext traffic policy, certificate pinning, certificate transparency, and Encrypted Client Hello without code changes.

## Signature / Usage

```xml
<!-- AndroidManifest.xml -->
<application android:networkSecurityConfig="@xml/network_security_config" ... >
```

```xml
<!-- res/xml/network_security_config.xml -->
<?xml version="1.0" encoding="utf-8"?>
<network-security-config>
    <domain-config cleartextTrafficPermitted="false">
        <domain includeSubdomains="true">secure.example.com</domain>
        <trust-anchors>
            <certificates src="@raw/my_ca"/>
        </trust-anchors>
    </domain-config>
</network-security-config>
```

Require Encrypted Client Hello for one domain (`required` needs Android 17 QPR2, API level 37.2):

```xml
<?xml version="1.0" encoding="utf-8"?>
<network-security-config>
    <base-config>
        <domainEncryption mode="enabled"/>
    </base-config>
    <domain-config>
        <domain includeSubdomains="true">strict.example.com</domain>
        <domainEncryption mode="required"/>
    </domain-config>
</network-security-config>
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `<base-config cleartextTrafficPermitted>` | attribute | platform default | Default config applied to connections not matched by any `domain-config`. |
| `<domain-config cleartextTrafficPermitted>` | attribute | inherits from base-config | Per-domain override; most specific domain match wins. |
| `<domain includeSubdomains>` | attribute | `false` | Whether the config also applies to subdomains. |
| `<trust-anchors><certificates src>` | `"system"` \| `"user"` \| `@raw/...` | — | Source of trusted CA certificates. |
| `<pin-set expiration>` | date `yyyy-MM-dd` | none | Certificate pinning set with SHA-256 `<pin>` digests. |
| `<certificateTransparency enabled>` | `"true"` \| `"false"` | `false` on API 36; enabled by default from API 37 | Verify server certificates against Certificate Transparency logs. Disabled by default when trust anchors are `user` or inline (`@raw/...`). |
| `<domainEncryption mode>` | `"enabled"` \| `"disabled"` \| `"required"` | `"enabled"` when targeting API 37+, otherwise `"disabled"` | Encrypted Client Hello (ECH) mode. `enabled` uses ECH when a configuration is available and ECH GREASE otherwise; `required` fails the connection instead. |
| `<debug-overrides>` | element | — | Trust anchors applied only when `android:debuggable="true"`. |

## Notes

- Cleartext (plain HTTP) traffic is **disabled by default on Android 9 (API 28) and higher**; it was enabled by default on API 27 and lower.
- Configuration inheritance: `domain-config` inherits unset values from a parent `domain-config` or `base-config`.
- `<debug-overrides>` CAs are ignored in release builds (`android:debuggable="false"`).
- Certificate transparency support is opt-in on Android 16 (API 36) and enabled by default starting Android 17 (API 37); not available on API 35 and lower.
- ECH is available from Android 17 (API 37) and only if the app's networking library supports it; `required` is available from API 37.2. Require it only for domains whose servers support ECH and whose every networking library supports it: connections fail if the server lacks support or the DNS response has no ECH configuration (for example, HTTPS records blocked).
- In `required` mode, libraries using the platform TLS implementation that don't supply an ECH configuration (such as `HttpURLConnection`, or OkHttp without ECH enabled) always fail; libraries with a bundled TLS implementation enforce it only if they support it, and may connect without ECH (for example WebView versions lower than M161).
- From Android 17 (API 37), if no configuration is defined for localhost (`localhost`, `ip6-localhost`, or a loopback address), an implicit one applies: cleartext allowed, no certificate transparency or pinning enforcement, trust anchors from `<base-config>`.
- Source: https://developer.android.com/privacy-and-security/security-config (retrieved 2026-12-23)

## Related

- [permissions-and-threading](./permissions-and-threading.md)
- [httpurlconnection](./httpurlconnection.md)
