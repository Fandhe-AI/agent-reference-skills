---
source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/options-configuring-tls
---

# Configuring TLS from a proxy to a target

Applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). TLS from an API proxy to a backend is configured in the `<SSLInfo>` block of a target endpoint or target server (the same tag for both). The keystore and truststore can be given by reference, by direct name or by flow variable; the choice determines how you replace an expired certificate.

## Signature / Usage

### Target definition with `<SSLInfo>`

Adapted (not in the official docs): the target URL is written `https://myTargetAddress` instead of `https:myTargetAddress`, and `<Protocols>` / `<Ciphers>` hold `<Protocol>` / `<Cipher>` child elements, as the element table below describes.

```xml
<HTTPTargetConnection>
    <Properties/>
    <URL>https://myTargetAddress</URL>
    <SSLInfo>
        <Enabled>true</Enabled>
        <Enforce>true</Enforce>
        <ClientAuthEnabled>true</ClientAuthEnabled>
        <KeyStore>ref://myKeystoreRef</KeyStore>
        <KeyAlias>myKeyAlias</KeyAlias>
        <TrustStore>ref://myTruststoreRef</TrustStore>
        <IgnoreValidationErrors>false</IgnoreValidationErrors>
        <Protocols>
            <Protocol>myProtocol</Protocol>
        </Protocols>
        <Ciphers>
            <Cipher>myCipher</Cipher>
        </Ciphers>
    </SSLInfo>
</HTTPTargetConnection>
```

### Keystore and truststore by reference (recommended)

```xml
<KeyStore>ref://myKeystoreRef</KeyStore>
<TrustStore>ref://myTruststoreRef</TrustStore>
```

### Directly specified names

```xml
<KeyStore>myKeystore</KeyStore>
<TrustStore>myTruststore</TrustStore>
```

### Flow variables

```xml
<KeyStore>{ssl.keystore}</KeyStore>
<TrustStore>{ssl.truststore}</TrustStore>
```

## Options / Props

### `<SSLInfo>` elements

| Element | Description |
|---|---|
| `<Enabled>` | Uses the `<SSLInfo>` block for one-way or two-way TLS when `true`; the block is ignored when `false`. Default `true` if `<URL>` uses HTTPS, `false` for HTTP. |
| `<Enforce>` | Enforces strict SSL between Apigee and the target. When `true`, connections fail (`4xx` or `5xx`) for invalid, expired, self-signed, hostname-mismatched or untrusted-root certs. If unset or `false`, the result depends on `<IgnoreValidationErrors>`; a `2xx` can occur if that is `true`. |
| `<ClientAuthEnabled>` | Enables two-way TLS (mTLS) between Apigee and the API client, or between Apigee and the target backend. |
| `<KeyStore>` | Keystore containing private keys used for outbound client authentication. |
| `<KeyAlias>` | Alias specified when you uploaded the cert and private key to the keystore. |
| `<TrustStore>` | Keystore containing trusted server certificates. |
| `<IgnoreValidationErrors>` | Whether validation errors are ignored. If the backend uses SNI and returns a cert whose subject DN does not match the hostname, the error cannot be ignored and the connection fails. Ignored when `<Enforce>` is `true`. |
| `<Ciphers>` | Supported ciphers for outbound TLS/SSL, as `<Cipher>` child elements (the source example lists `TLS_RSA_WITH_3DES_EDE_CBC_SHA` and `TLS_RSA_WITH_DES_CBC_SHA`). If none are given, all ciphers available to the JVM are permitted. |
| `<Protocols>` | Supported protocols for outbound TLS/SSL, as `<Protocol>` child elements (for example `TLSv1.2` and `TLSv1.3`). If none are given, all protocols available to the JVM are permitted. |

### Replacing an expired certificate

| Config type | How to update / replace | Impact |
|---|---|---|
| Reference (recommended) | Keystore: create a new keystore with a new name and an alias with the same name as the old alias. Truststore: create a truststore with a new name (alias name does not matter). For a certificate chain, upload one file with all certs to a single alias, or each cert to the truststore with a different alias. | Update the reference to the new store. No Apigee Support contact, no downtime. |
| Flow variable | Keystore: new name, alias with the same or a new name. Truststore: new name. | Pass the updated flow variable on each request. No Apigee Support contact, no downtime. |
| Direct, method 1 (recommended to avoid downtime) | Create a new keystore or truststore with a new name and upload the cert (and private key for a keystore). | Update the target endpoint or target server to the new name and redeploy the proxy. No Apigee Support contact. |
| Direct, method 2a | Delete the store and recreate it with the same name. | Requests fail during the window; Message Processors cache the store, so you must contact Google Cloud Customer Care to restart them. |
| Direct, method 2b | Truststores only: upload a new cert to the existing truststore. | Message Processors do not detect it; contact Google Cloud Customer Care to restart them. |

## Notes

- Corrected from the official docs: the source's target example has `<URL>https:myTargetAddress</URL>`, which is not an absolute URL, and puts text directly in `<Protocols>myProtocols</Protocols>` and `<Ciphers>myCipher</Ciphers>`, while its own element descriptions (and its cipher example) use `<Protocol>` and `<Cipher>` child elements. The example uses `https://myTargetAddress` and the child elements.
- Unsupported TLS versions: Apigee does not support TLS 1.0 or TLS 1.1. Using them in a target endpoint configuration throws `messaging.adaptors.http.flow.SslHandshakeFailed`.
- Warning from the source: always use references for the keystore and truststore. A new certificate uploaded under a directly specified keystore name is not detected by the runtime Message Processors; you must contact Google Cloud Support to restart them, which may cause temporary service degradation.
- You cannot update an existing keystore or truststore to add a new certificate; create a new one, ideally before the old cert expires so you can test and roll back.
- Source inconsistency: the source says "You cannot update an existing keystore or truststore to add a new certificate.", and later, for direct configuration method 2, "For **truststores only**, upload a new cert directly to the existing truststore." Both are kept as the source writes them.
- Permissive settings: `<Enabled>false</Enabled>` turns the `<SSLInfo>` block off, and `<IgnoreValidationErrors>true</IgnoreValidationErrors>` without `<Enforce>` lets connections to targets with bad certs succeed. The cipher example in the source lists legacy ciphers (3DES, DES); it only illustrates the syntax.
- All Apigee customers, paid and evaluation, have complete control over target endpoint / target server configuration; paid customers also have complete control over TLS properties.
- Child elements of `<SSLInfo>` are in the API proxy configuration reference (TLS/SSL TargetEndpoint configuration), owned by `gcp-apigee`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/options-configuring-tls (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [tls-vars.md](./tls-vars.md)
- [google-auth-overview.md](./google-auth-overview.md)
