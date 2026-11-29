---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/mtls
---

# Webhook mutual TLS (mTLS)

Network traffic initiated by Dialogflow for webhook requests is sent on a public network. Dialogflow optionally supports mutual TLS authentication: the webhook server presents a certificate that Dialogflow validates (via the CA chain or a custom CA certificate), and with mTLS enabled the server also validates the client certificate presented by Dialogflow. By default Dialogflow presents a client certificate issued by SSL.com (`CN=Google LLC`).

## Signature / Usage

Sample: an agent that takes shirt orders calls a webhook on a standalone server running `openssl`, with `key.pem` (TLS private key), `fullchain.pem` (certificate chain signed by a publicly trusted CA) and `SSLcomRootCertificationAuthorityRSA.pem` (SSL.com root downloaded from SSL.com). Run on the server machine:

Adapted (not in the official docs): `-verify 2` was replaced with `-Verify 2 -verify_return_error`, so the server requires a client certificate and closes the connection when verification fails.

```bash
sudo openssl s_server -key key.pem -cert fullchain.pem -CAfile SSLcomRootCertificationAuthorityRSA.pem -accept 443 -Verify 2 -verify_return_error
```

Send a request such as "I want to buy a large red shirt" from the console or API. The source's server output (for its original `-verify 2` command) shows `verify depth is 2`, the three certificates (SSL.com Root Certification Authority RSA, `SSL.com Client Certificate Intermediate CA RSA R2`, and the leaf `CN = Google LLC`), then the webhook `POST /shirts-agent-webhook` with an `authorization: Bearer` header and the JSON webhook request.

### Request mTLS

1. Prepare the webhook HTTPS server to request the client certificate during the TLS handshake.
2. Configure the server's mTLS trust store to trust the **SSL.com Root Certification Authority RSA** root certificate, downloadable from `https://ssl.com/repo/certs/SSLcomRootCertificationAuthorityRSA.pem`:
   - Root CA: `SSL.com Root Certification Authority RSA`
   - SHA-256 fingerprint: `85:66:6A:56:2E:E0:BE:5C:E9:25:C1:D8:89:0A:6F:76:A8:7E:C1:6D:4D:7D:5F:29:EA:74:19:CF:20:12:3B:69`
   - Verification depth: set the TLS client certificate verification depth to at least `2`. Dialogflow automatically sends the intermediate certificate (`SSL.com Client Certificate Intermediate CA RSA R2`) during the TLS handshake, so you only need to add the root CA to your trust store.
3. Verify the client certificate on receipt. If your server or API gateway allowlists client certificates by subject or Common Name (CN), allow these attributes:
   - Subject: `C=US, ST=California, L=Mountain View, O=Google, OU=Applied Ai, CN=Google LLC`
   - Issuer: `C=US, ST=Texas, L=Houston, O=SSL Corp, CN=SSL.com Client Certificate Intermediate CA RSA R2`

## Options / Props

### Common errors

| Error message | Explanation |
|---|---|
| `Failed to verify client's certificate: x509: certificate signed by unknown authority` | The webhook cannot verify Dialogflow's client certificate. Make sure the trust store includes the SSL.com Root Certification Authority RSA root and the verification depth is at least 2. |

## Notes

- Until December 1, 2026, Dialogflow temporarily falls back to the legacy Google Trust Services (`CN=*.dialogflow.com`) client certificate if a webhook rejects the SSL.com certificate; if your webhook server already trusts Google Trust Services, you can keep that configuration in place during the transition while adding the SSL.com root certificate. After December 1, 2026, only the SSL.com client certificate is presented (unless a custom client certificate is configured).
- The client certificate has no Subject Alternative Name (SAN) extension; for stronger validation match both full subject and issuer rather than `CN` alone.
- Caution from the source: do not pin the leaf client certificate, as it is rotated before expiration; trust the SSL.com root CA instead.
- Custom client certificates are configured at the agent level for all webhooks and presented during the handshake; the private key and passphrase are a Secret Manager resource and the Dialogflow service agent needs Secret Manager Secret Accessor (`roles/secretmanager.secretAccessor`) permissions on the secret. They must be signed by a Certificate Authority.
- Best practice from the source: verify the Bearer service identity token in the request's `Authorization` header to be sure requests come from your own Dialogflow agents, or verify a session parameter previously provided by your authentication server.
- If client certificate validation fails the TLS handshake fails and the session terminates.
- Corrected from the official docs: the source runs `sudo openssl s_server -key key.pem -cert fullchain.pem -CAfile SSLcomRootCertificationAuthorityRSA.pem -accept 443 -verify 2`. With `-verify` the server only requests a client certificate and by default continues the handshake when the certificate is missing or fails verification. `-Verify` makes the client certificate mandatory and `-verify_return_error` closes the connection on a verification error (`openssl s_server -help`, OpenSSL 4.0.3: "-Verify int  Turn on peer certificate verification, must have a cert", "-verify_return_error  Close connection on verification error"; https://www.openssl.org/docs/manmaster/man1/openssl-s_server.html, linked from the source).
- The source also shows the full `openssl s_server` output (a `text` transcript with elided `...` certificate and cipher lines) which is not reproduced here. Secret Manager belongs to `gcp-security`.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/mtls (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [vpc-service-controls.md](./vpc-service-controls.md)
- [access-control.md](./access-control.md)
