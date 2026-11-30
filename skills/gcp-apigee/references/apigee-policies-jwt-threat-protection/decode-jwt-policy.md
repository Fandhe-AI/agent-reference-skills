---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/decode-jwt-policy
---

# Decode JWT policy

The DecodeJWT policy decodes a JWT without verifying its signature. It is most useful with the VerifyJWT policy when a claim must be known before verifying the signature, and it works regardless of the signing algorithm. It is a Standard policy (deployable to any environment type). This page applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.

## Signature / Usage

### Decode a JWT

Decodes the JWT in the flow variable `var.jwt`; the variable must be present and contain a decodable JWT. The policy can obtain the JWT from any flow variable.

```xml
<DecodeJWT name="JWT-Decode-HS256">
    <DisplayName>JWT Verify HS256</DisplayName>
    <Source>var.jwt</Source>
</DecodeJWT>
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

### Child elements

| Element | Presence | Type / default | Description |
|---|---|---|---|
| `<DisplayName>` | Optional | String; defaults to the policy `name` | Label in the Apigee UI proxy editor. |
| `<Source>` | Optional | Apigee flow variable name; default `request.header.authorization` | Variable holding the JWT to decode. By default the JWT is read from the Authorization header, which must include `Bearer`. The policy can read a form or query parameter variable or any other variable; error if the variable does not exist or has no JWT. |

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
| `valid` | VerifyJWT: true when the signature is verified and the current time is before expiry and after `nbf` (if present); otherwise false. In the case of DecodeJWT, this variable is not set. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.jwt.FailedToDecode` | `401` | Occurs when the policy is unable to decode the JWT. The JWT may be malformed, invalid or otherwise not decodable. |
| `steps.jwt.FailedToResolveVariable` | `401` | Occurs when the flow variable specified in the `<Source>` element of the policy does not exist. |
| `steps.jwt.InvalidToken` | `401` | Occurs when the flow variable specified in the `<Source>` element of the policy is out of scope or can't be resolved. |

### Deployment errors

| Error name | Cause |
|---|---|
| `InvalidEmptyElement` | Occurs when the flow variable containing the JWT to be decoded is not specified in the `<Source>` element of the policy. |

### Fault variables

| Variables | Where | Example |
|---|---|---|
| `fault.name="fault_name"` | `fault_name` is the name of the fault listed in the runtime errors table; it is the last part of the fault code. | `fault.name Matches "InvalidToken"` |
| `JWT.failed` | All JWT policies set the same variable in the case of a failure. | `JWT.failed = true` |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/decode-jwt-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/policies/runtime/decode-JWT-runtime-errors and https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/policies/deployment/decode-JWT-deployment-errors (retrieved 2026-11-30; the error tables link there for fixes)
- DecodeJWT does not verify the signature or decrypt an encrypted JWT, so a decoded claim is unauthenticated; use the VerifyJWT policy for verification. For an encrypted JWT only the unencrypted header can be decoded.
- Left out: a curl example that passes the token in an `Authorization: Bearer` header to an `http://` address with a `<your JWT>` placeholder (the Bearer requirement is stated in the `<Source>` row), and the top-level attribute line `<DecodeJWT name="JWT" ... async="false">`.
- Distance: signature verification and the token overview are in the Verify JWT policy and JWS/JWT overview pages in this category.

## Related

- [verify-jwt-policy.md](./verify-jwt-policy.md)
- [jwt-policies-overview.md](./jwt-policies-overview.md)
- [Decode JWS policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/decode-jws-policy)
