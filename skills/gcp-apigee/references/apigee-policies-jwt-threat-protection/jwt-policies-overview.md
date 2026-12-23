---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/jwt-policies-overview
---

# JWS and JWT policies overview

General information about JWT (JSON Web Token), JWS (JSON Web Signature) and the Apigee JWS/JWT policies, which generate, verify and decode them in API proxies. This page applies to Apigee and Apigee hybrid; Apigee Edge is documented separately. The policies support only the JWS Compact Serialization and JWE Compact Serialization formats (a JWS in JSON Serialization format is not supported).

## Signature / Usage

### Parts of a JWS/JWT

A signed JWS/JWT has three parts separated by dots. GenerateJWS/JWT creates all three, VerifyJWS/JWT examines all three, DecodeJWS examines the header only, DecodeJWT examines the header and payload only.

```text
Header.Payload.Signature
```

A detached JWS omits the payload (send it separately; pass the raw, unencoded payload in the `<DetachedContent>` element of the Verify JWS policy):

```text
Header..Signature
```

An encrypted JWT has five parts (GenerateJWT and VerifyJWT handle all of them; DecodeJWT reads only the unencrypted header):

```text
Header.Key.InitializationVector.Payload.AuthenticationTag
```

### Supply keys directly

Verify an HS256 JWT with a base64url-encoded secret key from a variable (`. . .` marks the source's own elision):

```text
<VerifyJWT name='verify-138'>
  <Algorithm>HS256</Algorithm>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
  <SecretKey encoding='base64url'>
    <Value ref='private.secretkey'/>
  </SecretKey>
  . . .
  <OutputVariable>output_variable_name</OutputVariable>
</VerifyJWT>
```

Verify a PS256 JWT with a PEM-encoded RSA public key from a variable:

```text
<VerifyJWT name='JWT-001'>
  <Algorithm>PS256</Algorithm>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
  <PublicKey>
    <Value ref='variable-containing-pem-encoded-public-key'/>
  </PublicKey>
  . . .
</VerifyJWT>
```

### JWKS as a key source (verification)

In a JWKS (RFC 7517), the `kty` and `kid` elements should always be present for each key; `alg` and `use` are optional. This example was originally retrieved from `https://www.googleapis.com/oauth2/v3/certs` ("out of date now").

Adapted (not in the official docs): added the missing comma after the second key's `kid` value and removed the trailing comma after `y` so the JSON is valid.

```json
{
     "keys":[
        {
           "kty":"RSA",
           "alg":"RS256",
           "use":"sig",
           "kid":"ca04df587b5a7cead80abee9ea8dcf7586a78e01",
           "n":"iXn-WmrwLLBa-QDiToBozpu4Y4ThKdwORWFXQa9I75pKOvPUjUjE2Bk05TUSt7-V7KDjCq0_Nkd-X9rMRV5LKgCa0_F8YgI30QS3bUm9orFryrdOc65PUIVFVxIwMZuGDY1hj6HEJVWIr0CZdcgNIll06BasclckkUK4O-Eh7MaQrqb646ghFlG3zlgk9b2duHbDOq3s39ICPinRQWC6NqTYfqg7E8GN_NLY9srUCc_MswuUfMJ2cKT6edrhLuIwIj_74YGkpOwilr2VswKsvJ7dcoiJxheKYvKDKtZFkbKrWETTJSGX2Xeh0DFB0lqbKLVvqkM2lFU2Qx1OgtTnrw",
           "e":"AQAB"
        },
        {
            "kty":"EC",
            "alg":"ES256",
            "use":"enc",
            "kid":"k05TUSt7-V7KDjCq0_N",
            "crv":"P-256",
            "x":"Xej56MungXuFZwmk_xccvsMpCtXmqhvEEMCmHyAmKF0",
            "y":"Bozpu4Y4ThKdwORWFXQa9I75pKOvPUjUjE2Bk05TUSt"
        }
     ]
  }
```

Option 1: JWKS endpoint URI in `<PublicKey/JWKS>`. Apigee checks the header `alg` against the policy, loads the keys (or reads its cache), requires a `kid` in the header, selects the JWK with that `kid`, checks the JWK algorithm matches the policy, then verifies the signature; each failed step throws a fault.

```text
<VerifyJWT name="JWT-Verify-RS256">
  <Algorithm>RS256</Algorithm>
  <Source>json.jwt</Source>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
  <PublicKey>
      <JWKS uri="https://www.googleapis.com/oauth2/v3/certs"/>
  </PublicKey>
  . . .
</VerifyJWT>
```

Option 2: a variable holding the JWKS URI (`uriRef`); same steps, caching still applies.

```text
<VerifyJWT name="JWT-Verify-RS256">
  <Algorithm>RS256</Algorithm>
  <Source>json.jwt</Source>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
  <PublicKey>
    <JWKS uriRef="variable-containing-a-uri"/>
  </PublicKey>
  . . .
</VerifyJWT>
```

Option 3: a variable holding the JWKS data (`ref`), typically loaded from a ServiceCallout, a KVM or a properties file.

```text
<VerifyJWT name="JWT-Verify-RS256">
  <Algorithm>RS256</Algorithm>
  <Source>json.jwt</Source>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
  <PublicKey>
    <JWKS ref="variable-that-holds-a-jwks"/>
  </PublicKey>
  . . .
</VerifyJWT>
```

### JWKS as a key source (generating an encrypted JWT)

With RSA-OAEP-256 or ECDH-\* the public key encrypts. The key ID comes from `<PublicKey>/<Id>`; the JWKS cache TTL is currently 5 minutes.

```text
<GenerateJWT name="GJWT-1">
  <Algorithms>
    <Key>RSA-OAEP-256</Key>
    <Content>A128GCM</Content>
  </Algorithms>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
  <PublicKey>
    <JWKS uri='https://www.example.com/.well-known/jwks.json'/>
    <Id ref='variable-containing-desired-keyid'/>
  </PublicKey>
    . . .
</GenerateJWT>
```

## Options / Props

### Policy capabilities

| Policy | Does |
|---|---|
| Generate | A signed JWT, a JWS, or an encrypted JWT. |
| Verify | A signed JWT, a JWS, or an encrypted JWT; also verifies selected claims. |
| Decode | A signed or encrypted JWT, or a JWS, without validating the signature or decrypting. DecodeJWS decodes only the JWS header; DecodeJWT decodes only the unencrypted header of an encrypted JWT. Decode policies set flow variables. |

### JWT versus JWS

| Aspect | JWT | JWS |
|---|---|---|
| Payload format | Always a JSON object | Any format (JSON object, byte stream, octet stream, and others) |
| Payload attached | Always | Optional (detached payload supported) |
| `typ` header | Always `JWT` | Not stated |
| Protection | Payload may be signed or encrypted | Header and payload are always signed; no encryption |
| Claims | Built-in support for registered claim names (aud, iss, sub, ...); arbitrary claims of type `number`, `boolean`, `string`, `map` or `array` | GenerateJWS takes a payload context variable; no payload claims; arbitrary claims only in the header |

### Signature algorithms

| Family | Algorithms | Key notes |
|---|---|---|
| HMAC | HS256, HS384, HS512 | Shared secret key. Minimum key length: HS256 32 bytes, HS384 48 bytes, HS512 64 bytes. |
| RSA | RS256, RS384, RS512 | Public/private key pair; no key size requirements. |
| RSASSA-PSS | PS256, PS384, PS512 | RSA key pair; same key format, mechanism and size limits as RS\*. |
| ECDSA | ES256, ES384, ES512 | Key must match the curve (below). |

| Algorithm | Curve | Key requirement |
|---|---|---|
| ES256 | P-256 | A key generated from the P-256 curve (also known as *secp256r1* or *prime256v1*) |
| ES384 | P-384 | A key generated from the P-384 curve (also known as *secp384r1*) |
| ES512 | P-521 | A key generated from P-521 curve (also known as secp521r1) |

The DecodeJWS and DecodeJWT policies work regardless of the signing algorithm.

### Encryption algorithms (GenerateJWT and VerifyJWT)

| Family | Algorithms |
|---|---|
| Direct | dir |
| RSA | RSA-OAEP-256 |
| AES key wrap | A128KW, A192KW, A256KW |
| AES-GCM key wrap | A128GCMKW, A192GCMKW, A256GCMKW |
| PBES2 | PBES2-HS256+A128KW, PBES2-HS384+A192KW, PBES2-HS512+A256KW |
| ECDH-ES | ECDH-ES, ECDH-ES+A128KW, ECDH-ES+A192KW, ECDH-ES+A256KW |

### Keys

| Case | Key to provide |
|---|---|
| Generate signed JWT, RS\*/PS\*/ES\* | Private key |
| Generate signed JWT, HS\* | Symmetric key |
| Verify signed JWS/JWT, RS\*/PS\*/ES\* | Public key matching the signing private key |
| Verify signed JWS/JWT, HS\* | The same symmetric key used to sign |

Keys are accepted as PEM (RFC 7468), JWKS (RFC 7517), or for shared keys UTF-8 or base64 encoded. Provide a key directly (typically via a context variable) or indirectly via a `kid` and a JWKS (inline or via an HTTP URL); the JWKS URL option is typically used only for public keys.

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/jwt-policies-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the JWKS example read `"kid":"k05TUSt7-V7KDjCq0_N"` followed directly by `"crv":"P-256",` and ended with `"y":"Bozpu4Y4ThKdwORWFXQa9I75pKOvPUjUjE2Bk05TUSt",` before the closing brace (a missing comma and a trailing comma).
- Template injection: GenerateJWT and GenerateJWS apply message templating in specific configurations, while VerifyJWS and VerifyJWT do not apply templating when resolving a variable through `ref`. Never use untrusted input (`request.queryparam.*`, `request.header.*`) directly in a `ref` that supports templating; strip `{ }` with an AssignMessage policy first; prefer the default `type="string"` over `type="map"` for simple string claims.
- Trust: when using `uriRef` you must not trust unvetted URIs. For example, decoding an inbound JWS/JWT, taking a JWKS URI from its header and verifying with it, without checking a trusted list, is insecure. If a ServiceCallout fetches the JWKS, cache it.
- JWKS TLS verification: when VerifyJWT, VerifyJWS or GenerateJWT fetches a JWKS with `uri` or `uriRef`, TLS certificate and hostname verification is now enforced, so a self-signed or private-CA JWKS endpoint makes the policy fail; see [verify-jwt-policy.md](./verify-jwt-policy.md) for versions and workarounds (https://docs.cloud.google.com/apigee/docs/release-notes, retrieved 2026-12-23).
- Signed plus encrypted: with an asymmetric encrypted JWT the producer's identity cannot be determined (the encryption key is public); the typical pattern is to sign a payload (JWS or signed JWT) and encrypt the result.
- Left out: the GenerateJWT HS256 and PS256 key examples, the `uriRef` GenerateJWT example, and the indented PEM-format private key example (key material is not reproduced).
- Distance: Generate / Verify / Decode JWS and GenerateJWT are separate policy pages in `gcp-apigee`; Secret Manager and KMS are in `gcp-security`.

## Related

- [verify-jwt-policy.md](./verify-jwt-policy.md)
- [decode-jwt-policy.md](./decode-jwt-policy.md)
- [Generate JWT policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/generate-jwt-policy)
- [Generate JWS policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/generate-jws-policy)
- [Verify JWS policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-jws-policy)
- [Decode JWS policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/decode-jws-policy)
