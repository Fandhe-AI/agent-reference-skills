---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-jwt-policy
---

# Verify JWT policy

The VerifyJWT policy verifies a signed JWT or decrypts and verifies an encrypted JWT, and extracts the claims into context variables for later policies and conditions. It is a Standard policy (deployable to any environment type). This page applies to Apigee and Apigee hybrid; Apigee Edge is documented separately. Use `<Algorithm>` to verify a signed JWT and `<Algorithms>` to verify an encrypted JWT (exactly one of the two).

## Signature / Usage

### Verify a signed JWT (HS256)

The JWT arrives in the form parameter `jwt`; the key is in the variable `private.secretkey`.

```xml
<VerifyJWT name="JWT-Verify-HS256">
    <DisplayName>JWT Verify HS256</DisplayName>
    <Algorithm>HS256</Algorithm>
    <Source>request.formparam.jwt</Source>
    <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
    <SecretKey encoding="base64">
        <Value ref="private.secretkey"/>
    </SecretKey>
    <Subject>monty-pythons-flying-circus</Subject>
    <Issuer>urn://apigee-edge-JWT-policy-test</Issuer>
    <Audience>fans</Audience>
    <AdditionalClaims>
        <Claim name="show">And now for something completely different.</Claim>
    </AdditionalClaims>
</VerifyJWT>
```

### Verify a signed JWT (RS256)

Change `<Algorithm>RS256</Algorithm>` to `PS256` or `ES256` for those algorithms (`ES256` needs a compatible key).

```xml
<VerifyJWT name="JWT-Verify-RS256">
    <Algorithm>RS256</Algorithm>
    <Source>request.formparam.jwt</Source>
    <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
    <PublicKey>
        <Value ref="public.publickey"/>
    </PublicKey>
    <Subject>apigee-seattle-hatrack-montage</Subject>
    <Issuer>urn://apigee-edge-JWT-policy-test</Issuer>
    <Audience>urn://c60511c0-12a2-473c-80fd-42528eb65a6a</Audience>
    <AdditionalClaims>
        <Claim name="show">And now for something completely different.</Claim>
    </AdditionalClaims>
</VerifyJWT>
```

A JWT whose `sub` claim differs from `<Subject>` is invalid even if the signature verifies.

### Verify an encrypted JWT

Key encrypted with RSA-OAEP-256, content encrypted with A128GCM.

```xml
<VerifyJWT name="vjwt-1">
  <Algorithms>
    <Key>RSA-OAEP-256</Key>
    <Content>A128GCM</Content>
  </Algorithms>
  <Type>Encrypted</Type> 
  <PrivateKey>
    <Value ref="private.rsa_privatekey"/>
  </PrivateKey>
  <Subject>subject@example.com</Subject>
  <Issuer>urn://apigee</Issuer>
  <AdditionalHeaders>
    <Claim name="moniker">Harvey</Claim>
  </AdditionalHeaders>
  <TimeAllowance>30s</TimeAllowance>
  <Source>input_var</Source>
</VerifyJWT>
```

### Constrain key and content algorithms

Check both the key algorithm (`alg` header) and the content algorithm (`enc` header):

```xml
  <Algorithms>
    <Key>RSA-OAEP-256</Key>
    <Content>A128GCM</Content>
  </Algorithms>
```

Check only the key algorithm (no constraint on content):

```xml
  <Algorithms>
    <Key>RSA-OAEP-256</Key>
  </Algorithms>
```

### Flow variable naming

On success the Verify JWT and Decode JWT policies set variables in this pattern. With policy name `jwt-parse-token`, the subject is `jwt.jwt-parse-token.decoded.claim.sub` (for backward compatibility also `jwt.jwt-parse-token.claim.subject`).

```text
jwt.{policy_name}.{variable_name}
```

### Example fault rule

Trap the `errorcode` part of the error response, not the `faultstring` text (which could change).

```xml
    <FaultRules>
        <FaultRule name="JWT Policy Errors">
            <Step>
                <Name>JavaScript-1</Name>
                <Condition>(fault.name Matches "InvalidToken")</Condition>
            </Step>
            <Condition>JWT.failed=true</Condition>
        </FaultRule>
    </FaultRules>
```

## Options / Props

### Top-level attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `name` | Internal name of the policy. Allowed characters: `A-Z0-9._\-$ %` (the Apigee UI enforces additional restrictions). | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues the flow after a failure. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off while it stays attached. | true | Optional |
| `async` | Deprecated. | false | Deprecated |

### Key elements for a signed JWT

| Algorithm | Key elements |
|---|---|
| HS\* | `<SecretKey encoding="base16\|hex\|base64\|base64url"><Value ref="private.secretkey"/></SecretKey>` |
| RS\*, ES\*, PS\* | `<PublicKey><Value ref="rsa_public_key_or_value"/></PublicKey>`, or `<PublicKey><Certificate ref="signed_cert_val_ref"/></PublicKey>`, or `<PublicKey><JWKS ref="jwks_val_or_ref"/></PublicKey>` |

RS\*, PS\* and ES\* use the same elements, but ES\* key data differs from RS\*/PS\* key data.

### Key elements for an encrypted JWT

| Key algorithm (`<Key>`) | Key element |
|---|---|
| RSA-OAEP-256 | `<PrivateKey><Value ref="private.rsa_privatekey"/></PrivateKey>` (PEM-encoded RSA private key) |
| ECDH-ES, ECDH-ES+A128KW, ECDH-ES+A192KW, ECDH-ES+A256KW | `<PrivateKey><Value ref="private.ec_privatekey"/></PrivateKey>` (PEM-encoded elliptic curve private key) |
| A128KW, A192KW, A256KW, A128GCMKW, A192GCMKW, A256GCMKW | `<SecretKey encoding="base16\|hex\|base64\|base64url"><Value ref="private.flow-variable-name-here"/></SecretKey>` |
| PBES2-HS256+A128KW, PBES2-HS384+A192KW, PBES2-HS512+A256KW | `<PasswordKey><Value ref="private.password-key"/><SaltLength>SALT_LENGTH</SaltLength><PBKDF2Iterations>ITERATION_COUNT</PBKDF2Iterations></PasswordKey>` |
| dir | `<DirectKey><Value encoding="base16\|hex\|base64\|base64url" ref="private.directkey"/></DirectKey>` |

Content encryption algorithms supported regardless of the key algorithm: A128CBC-HS256, A192CBC-HS384, A256CBC-HS512, A128GCM, A192GCM, A256GCM.

### Child elements

| Element | Presence | Type / default | Description |
|---|---|---|---|
| `<DisplayName>` | Optional | String; defaults to the policy `name` | Label in the proxy editor. |
| `<Algorithm>` | Required (signed JWT) | Comma-separated string; no default | One of HS256, HS384, HS512, RS256, RS384, RS512, ES256, ES384, ES512, PS256, PS384, PS512. Multiple values allowed ("HS256, HS512", "RS256, PS256"); HS\* cannot be combined with any others, ES\* cannot be combined with any others; RS\* and PS\* can be combined. Use exactly one of `<Algorithm>` and `<Algorithms>`. |
| `<Algorithms>` | Required (encrypted JWT) | Complex; no default | Child `<Key>` (required): key encryption algorithm; child `<Content>` (optional): content encryption algorithm. Verification fails if the `alg` header differs from `<Key>`, or if `<Content>` is set and the `enc` header differs. |
| `<Audience>` | Optional | String or `ref`; no default | Verifies the `aud` claim; error on mismatch. |
| `<AdditionalClaims>/<Claim>` | Optional | String, number, boolean or map; no default | Verifies payload claims. `<Claim>` attributes: `name` (required), `ref` (flow variable; the explicit value is the fallback if unresolved), `type` (string default, number, boolean, map), `array` (default false). Alternatively `<AdditionalClaims ref='claim_payload'/>` takes a JSON object variable. Supports message templating. Do not use registered names (iss, sub, aud, iat, exp, nbf, jti). |
| `<AdditionalHeaders>/<Claim>` | Optional | String (default), number, boolean or map | Verifies JWT header name/value pairs; same attributes as above (`name`, `ref`, `type`, `array`). Do not use registered claim names. |
| `<CustomClaims>` | Not functional | N/A | Inserted by the UI for new GenerateJWT policies; ignored. Use `<AdditionalClaims>`. |
| `<Id>` | Optional | String or `ref`; no default | Verifies the `jti` claim. When text and `ref` are both empty, the policy generates a `jti` containing a random UUID. |
| `<IgnoreCriticalHeaders>` | Optional | Boolean; false | `false` errors when a header listed in `crit` is missing from `<KnownHeaders>`; `true` ignores `crit`. |
| `<IgnoreIssuedAt>` | Optional | Boolean; false | `false` errors when `iat` is in the future; `true` ignores `iat`. |
| `<IgnoreUnresolvedVariables>` | Optional | Boolean; false | `false` errors on an unresolvable referenced variable; `true` treats it as an empty string (null). |
| `<Issuer>` | Optional | String or `ref`; no default | Verifies the `iss` claim. With `ref` plus text, the text is the fallback when the variable is empty. |
| `<KnownHeaders>` | Optional | Comma-separated strings or `ref`; no default | Every header listed in the JWT `crit` header must also be listed here (a superset is fine) or the policy fails. The policy does not process those headers. |
| `<MaxLifespan>` | Optional (use at most once) | String, number plus `s`, `m`, `h`, `d` or `w` (for example 120s, 10m, 1h, 7d, 3w); `ref` allowed | Lifespan = `exp` minus `nbf`; a fault if either is missing or the lifespan exceeds the threshold. Attribute `useIssueTime='true'` uses `iat` instead of `nbf`. |
| `<PrivateKey>/<Password>` | Optional | String | `ref` to a flow variable with prefix `private` (for example `private.mypassword`) used to decrypt the private key. A plaintext password is rejected as invalid configuration. |
| `<PrivateKey>/<Value>` | Required for asymmetric key encryption | String | `ref` to a variable (prefix `private`) with a PEM-encoded RSA private key. |
| `<PublicKey>/<Certificate>` | Optional (one of `<Certificate>`, `<JWKS>`, `<Value>` needed for asymmetric signatures) | String | Signed certificate as the public key source: `ref` or inline PEM (left-aligned). |
| `<PublicKey>/<JWKS>` | Optional (see above) | String | JWKS per RFC 7517, given as literal text, `ref` (variable holding a JWKS), `uri` (static URI) or `uriRef` (variable holding a URI). A key with the inbound JWT `kid` is used. A JWKS fetched from a public URL is cached for 300 seconds. |
| `<PublicKey>/<Value>` | Optional (see above) | String | Public key: `ref` or inline PEM (left-aligned). |
| `<RequiredClaims>` | Optional | Comma-separated claim names or `ref` | Claims that must be present (for example `sub,iss,exp`); contents are not validated. A missing claim raises a fault. |
| `<SecretKey>` | Optional | Complex | HS\* signing or AES key encryption key. Attribute `encoding`: hex, base16 (synonyms), base64, base64url (default when absent: UTF-8). Child `<Value>` (required) with `ref` to a variable that must have the `private` prefix. Minimum key length: HS256 32 bytes, HS384 48 bytes, HS512 64 bytes; a weaker key causes a runtime error. |
| `<Source>` | Optional | Flow variable name; default `request.header.authorization` | Where to find the JWT. With `<Source>` the policy does not strip a `Bearer` prefix; without it, the `Bearer` prefix is stripped from the Authorization header. Error if the variable is missing or has no JWT. |
| `<Subject>` | Optional | String or `ref`; no default | Verifies the `sub` claim. |
| `<TimeAllowance>` | Optional | String; default 0 seconds | Clock-skew grace period applied to `exp` and `nbf`; positive integer plus `s`, `m`, `h` or `d`; `ref` allowed. |
| `<Type>` | Optional | `Signed` or `Encrypted` | If present, `Signed` requires `<Algorithm>` and `Encrypted` requires `<Algorithms>`. If absent, `<Algorithm>` implies Signed and `<Algorithms>` implies Encrypted. Neither element present: invalid configuration. |

### Flow variables

| Variable name | Description |
|---|---|
| `claim.audience` | The JWT audience claim. This value may be a string, or an array of strings. |
| `claim.expiry` | The expiration date/time, expressed in milliseconds since epoch. |
| `claim.issuedat` | The Date the token was issued, expressed in milliseconds since epoch. |
| `claim.issuer` | The JWT issuer claim. |
| `claim.notbefore` | If the JWT includes a nbf claim, this variable will contain the value, expressed in milliseconds since epoch. |
| `claim.subject` | The JWT subject claim. |
| `claim.name` | The value of the named claim (standard or additional) in the payload. One of these will be set for every claim in the payload. |
| `decoded.claim.name` | The JSON-parsable value of the named claim in the payload; one variable per claim. Example: `decoded.claim.iat` is the issued-at time in seconds since epoch. Recommended over `claim.name`. |
| `decoded.header.name` | The JSON-parsable value of a header in the payload; one variable per header. Recommended over `header.name`. |
| `expiry_formatted` | The expiration date/time as a human-readable string. Example: 2017-09-28T21:30:45.000+0000 |
| `header.algorithm` | The signing algorithm used on the JWT, for example RS256, HS384. |
| `header.kid` | The Key ID, if added when the JWT was generated. |
| `header.type` | Will be set to `JWT`. |
| `header.name` | The value of the named header (standard or additional); set for every additional header. |
| `header-json` | The header in JSON format. |
| `is_expired` | true or false |
| `payload-claim-names` | An array of claims supported by the JWT. |
| `payload-json` | The payload in JSON format. |
| `seconds_remaining` | Seconds before the token expires; negative if expired. |
| `time_remaining_formatted` | Time remaining before expiry as a human-readable string. Example: 00:59:59.926 |
| `valid` | VerifyJWT: true when the signature is verified and the current time is before expiry and after `nbf` (if present); otherwise false. Not set by DecodeJWT. |

### Runtime errors

| Fault code | HTTP status | Occurs when |
|---|---|---|
| `steps.jwt.AlgorithmInTokenNotPresentInConfiguration` | `401` | Occurs when the verification policy has multiple algorithms. |
| `steps.jwt.AlgorithmMismatch` | `401` | The algorithm specified in the `Generate` policy did not match the one expected in the `Verify` policy. The algorithms specified must match. |
| `steps.jwt.FailedToDecode` | `401` | The policy was unable to decode the JWT. The JWT is possibly corrupted. |
| `steps.jwt.GenerationFailed` | `401` | The policy was unable to generate the JWT. |
| `steps.jwt.InsufficientKeyLength` | `401` | For a key less than 32 bytes for the HS256 algorithm, less than 48 bytes for the HS386 algortithm, and less than 64 bytes for the HS512 algorithm. |
| `steps.jwt.InvalidClaim` | `401` | For a missing claim or claim mismatch, or a missing header or header mismatch. |
| `steps.jwt.InvalidConfiguration` | `401` | Both the `<Algorithm>` and `<Algorithms>` elements are present. |
| `steps.jwt.InvalidCurve` | `401` | The curve specified by the key is not valid for the Elliptic Curve algorithm. |
| `steps.jwt.InvalidIterationCount` | `401` | The iteration count used in the encrypted JWT is not equal to the one in the VerifyJWT configuration. Applies only to JWT that use `<PasswordKey>`. |
| `steps.jwt.InvalidJsonFormat` | `401` | Invalid JSON found in the header or payload. |
| `steps.jwt.InvalidKeyConfiguration` | `401` | `JWKS` in the `<PublicKey>` element is invalid. The reason could be that the JWKS URI endpoint is not reachable from the Apigee instance. Test connectivity by creating a passthrough proxy and using the JWKS endpoint as a target. |
| `steps.jwt.InvalidSaltLength` | `401` | The salt length used in the encrypted JWT is not equal to the one in the VerifyJWT configuration. Applies only to JWT that use `<PasswordKey>`. |
| `steps.jwt.InvalidPasswordKey` | `401` | The specified key specified did not meet the requirements. |
| `steps.jwt.InvalidPrivateKey` | `401` | The specified key specified did not meet the requirements. |
| `steps.jwt.InvalidPublicKey` | `401` | The specified key specified did not meet the requirements. |
| `steps.jwt.InvalidSecretKey` | `401` | The specified key specified did not meet the requirements. |
| `steps.jwt.InvalidToken` | `401` | This error occurs when the JWT signature verification fails. |
| `steps.jwt.JwtAudienceMismatch` | `401` | The audience claim failed on token verification. |
| `steps.jwt.JwtIssuerMismatch` | `401` | The issuer claim failed on token verification. |
| `steps.jwt.JwtSubjectMismatch` | `401` | The subject claim failed on token verification. |
| `steps.jwt.KeyIdMissing` | `401` | The `Verify` policy uses a JWKS as a source for public keys, but the signed JWT does not include a `kid` property in the header. |
| `steps.jwt.KeyParsingFailed` | `401` | The public key could not be parsed from the given key information. |
| `steps.jwt.NoAlgorithmFoundInHeader` | `401` | Occurs when the JWT contains no algorithm header. |
| `steps.jwt.NoMatchingPublicKey` | `401` | The `Verify` policy uses a JWKS as a source for public keys, but the `kid` in the signed JWT is not listed in the JWKS. |
| `steps.jwt.SigningFailed` | `401` | In GenerateJWT, for a key less than the minimum size for the HS384 or HS512 algorithms |
| `steps.jwt.TokenExpired` | `401` | The policy attempts to verify an expired token. |
| `steps.jwt.TokenNotYetValid` | `401` | The token is not yet valid. |
| `steps.jwt.UnhandledCriticalHeader` | `401` | A header found by the Verify JWT policy in the `crit` header is not listed in `KnownHeaders`. |
| `steps.jwt.UnknownException` | `401` | An unknown exception occurred. |
| `steps.jwt.WrongKeyType` | `401` | Wrong type of key specified. For example, an RSA key for an Elliptic Curve algorithm, or a curve key for an RSA algorithm. |

### Deployment errors

| Error name | Cause |
|---|---|
| `InvalidNameForAdditionalClaim` | The claim in the child `<Claim>` of `<AdditionalClaims>` is one of the registered names: `kid`, `iss`, `sub`, `aud`, `iat`, `exp`, `nbf`, or `jti`. |
| `InvalidTypeForAdditionalClaim` | The claim in `<Claim>` of `<AdditionalClaims>` is not of type `string`, `number`, `boolean`, or `map`. |
| `MissingNameForAdditionalClaim` | The name of the claim is not specified in `<Claim>` of `<AdditionalClaims>`. |
| `InvalidNameForAdditionalHeader` | The name of the claim used in `<Claim>` of the `<AdditionalClaims>` element is either `alg` or `typ`. |
| `InvalidTypeForAdditionalHeader` | The type of claim in `<Claim>` of `<AdditionalClaims>` is not `string`, `number`, `boolean`, or `map`. |
| `InvalidValueOfArrayAttribute` | The `array` attribute of `<Claim>` of `<AdditionalClaims>` is not set to `true` or `false`. |
| `InvalidValueForElement` | The value in the `<Algorithm>` element is not a supported value. |
| `MissingConfigurationElement` | `<PrivateKey>` is not used with RSA family algorithms or `<SecretKey>` is not used with HS family algorithms. |
| `InvalidKeyConfiguration` | The child `<Value>` is not defined in `<PrivateKey>` or `<SecretKey>`. |
| `EmptyElementForKeyConfiguration` | The `ref` attribute of `<Value>` in `<PrivateKey>` or `<SecretKey>` is empty or unspecified. |
| `InvalidConfigurationForVerify` | The `<Id>` element is defined within the `<SecretKey>` element. |
| `InvalidEmptyElement` | The `<Source>` element is empty. If present, it must be an Apigee flow variable name. |
| `InvalidPublicKeyValue` | The value in `<JWKS>` of `<PublicKey>` does not use a valid RFC 7517 format. |
| `InvalidConfigurationForActionAndAlgorithm` | `<PrivateKey>` is used with HS family algorithms or `<SecretKey>` is used with RSA family algorithms. |

### Fault variables

| Variables | Where | Example |
|---|---|---|
| `fault.name="fault_name"` | `fault_name` is the name of the fault listed in the runtime errors table; it is the last part of the fault code. | `fault.name Matches "InvalidToken"` |
| `JWT.failed` | All JWT policies set the same variable in the case of a failure. | `JWT.failed = true` |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-jwt-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/policies/deployment/verify-JWT-deployment-errors (retrieved 2026-11-30; the deployment error tables link there for fixes)
- Certificate trust: if the policy takes the public key from a certificate, the runtime does not check the certificate trust chain or its expiry; the public key in the certificate is treated as valid and trusted.
- Weakened checks: `<IgnoreUnresolvedVariables>true` treats unresolved variables as empty, `<IgnoreCriticalHeaders>true` ignores `crit`, and `<IgnoreIssuedAt>true` ignores a future `iat`. The samples above use `false` for `<IgnoreUnresolvedVariables>`.
- Key handling: keys and passwords come from flow variables with the `private` prefix (for example `private.secretkey`); the samples use no inline key material. `<JWKS uriRef>` should only point to vetted URIs (see the JWT policies overview).
- Source inconsistency: the `InsufficientKeyLength` row says "HS386" where the key-length rules elsewhere name HS384 (48 bytes); the row `InvalidNameForAdditionalHeader` names `<AdditionalClaims>` where the source describes `<AdditionalHeaders>`; text after the samples says "The `<PrivateKey>` element specifies the key used to sign the JWT", while the verification samples use `<SecretKey>` / `<PublicKey>`. Copied as written.
- Left out: the element-reference `<Algorithms>` skeleton (its closing tag reads `</Algorithm>`, which is malformed), the curl example with an elided `Authorization: Bearer eyJhbGciOiJ...` token, JWT header/payload JSON examples, and per-element syntax fragments (summarized in the child elements table). The `Fix` links in the source error tables carry no text.
- Corrected from the official docs: the `<PasswordKey>` row of the encrypted-JWT key table reads `<PasswordKey> <Value ref="private.password-key"/> <SaltLength> <PBKDF2Iterations> </PasswordKey>`, which leaves `<SaltLength>` and `<PBKDF2Iterations>` unclosed. The retrieved source has no element section for these two elements, so `SALT_LENGTH` and `ITERATION_COUNT` are placeholders: the runtime errors `InvalidSaltLength` and `InvalidIterationCount` compare the salt length and iteration count used in the encrypted JWT with the values in the policy configuration.
- Distance: GenerateJWT, VerifyJWS and OAuth policies are separate policy pages in `gcp-apigee`; IAM-based verification is the VerifyIAM policy.
- JWKS TLS verification: when VerifyJWT, VerifyJWS or GenerateJWT fetches a JWKS with `uri` or `uriRef`, Apigee now enforces TLS certificate and hostname verification (Apigee `1-18-0-apigee-11`; Apigee hybrid 1.14.11, 1.15.12, 1.16.15 and 1.17.6). A self-signed or private-CA certificate, or one not valid for the hostname, makes the policy fail, for example with `steps.jwt.InvalidKeyConfiguration` (HTTP `401`). Plain `http` URIs are not affected. Serve the JWKS with a publicly trusted certificate, or fetch it with ServiceCallout (`<SSLInfo>` with `<Enforce>true</Enforce>` and a `<TrustStore>` holding your CA), cache it with PopulateCache (expiry matching the key rotation schedule), read it with LookupCache and pass it to the policy as a flow variable with `<PublicKey><JWKS ref="VARIABLE"/></PublicKey>`. Source: https://docs.cloud.google.com/apigee/docs/release-notes (retrieved 2026-12-23).

## Related

- [jwt-policies-overview.md](./jwt-policies-overview.md)
- [decode-jwt-policy.md](./decode-jwt-policy.md)
- [Generate JWT policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/generate-jwt-policy)
- [Verify JWS policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-jws-policy)
