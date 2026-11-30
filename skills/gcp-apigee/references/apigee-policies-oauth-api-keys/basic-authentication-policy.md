---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/basic-authentication-policy
---

# BasicAuthentication policy

The BasicAuthentication extensible policy Base64-encodes a username and password into `Basic Base64EncodedString` (typically written to the `Authorization` header) or decodes them from such a string. It does not enforce Basic Authentication on requests to an API proxy; use it when connecting to a backend or a Service Callout that requires Basic Authentication. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Outbound encoding

Adapted (not in the official docs): `<User>` and `<Password>` read `private.credentials.username` and `private.credentials.password`, the variables the KeyValueMapOperations policy below writes, so the two policies use the same names and the decrypted credentials stay hidden in Debug sessions.

```xml
<BasicAuthentication name="ApplyBasicAuthHeader">
   <DisplayName>ApplyBasicAuthHeader</DisplayName>
   <Operation>Encode</Operation>
   <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
   <User ref="private.credentials.username" />
   <Password ref="private.credentials.password" />
   <AssignTo createNew="false">request.header.Authorization</AssignTo>
</BasicAuthentication>
```

The result is the outbound header `Authorization: Basic TXlVc2VybmFtZTpNeVBhc3N3b3Jk`. `<User>` and `<Password>` values are concatenated with a colon before encoding. The variables must be set before the policy runs, typically from a key/value map entry such as:

Adapted (not in the official docs): the missing closing double quotes after `MyUsername` and `MyPassword` are added so the JSON is valid.

```json
{
  "encrypted" : true,
  "entry" : [ {
    "name" : "username",
    "value" : "MyUsername"
  }, {
    "name" : "password",
    "value" : "MyPassword"
  } ],
  "name" : "BasicAuthCredentials"
}
```

Attach this KeyValueMapOperations policy before BasicAuthentication to populate `private.credentials.username` and `private.credentials.password`:

Adapted (not in the official docs): the `assignTo` variables use the `private.` prefix, so the decrypted username and password do not appear in Debug sessions.

```xml
<KeyValueMapOperations name="getCredentials" mapIdentifier="BasicAuthCredentials">
  <Scope>apiproxy</Scope>
  <Get assignTo="private.credentials.username" index='1'>
    <Key>
      <Parameter>username</Parameter>
    </Key>
  </Get>
  <Get assignTo="private.credentials.password" index='1'>
    <Key>
      <Parameter>password</Parameter>
    </Key>
  </Get>
</KeyValueMapOperations>
```

### Inbound decoding

Decodes the `Authorization` header (form `Basic Base64EncodedString`) into the flow variables `private.inbound.username` and `private.inbound.password` (the source writes them to `request.header.username` and `request.header.password`; see Notes).

Adapted (not in the official docs): `<User>` and `<Password>` write to `private.inbound.username` and `private.inbound.password` instead of `request.header.username` and `request.header.password`, so the decoded credentials are not stored as request headers and are hidden from Trace / debug sessions.

```xml
<BasicAuthentication name="DecodeBaseAuthHeaders">
   <DisplayName>Decode Basic Authentication Header</DisplayName>
   <Operation>Decode</Operation>
   <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
   <User ref="private.inbound.username" />
   <Password ref="private.inbound.password" />
   <Source>request.header.Authorization</Source>
</BasicAuthentication>
```

### Element reference

```xml
<BasicAuthentication async="false" continueOnError="false" enabled="true" name="Basic-Authentication-1">
   <DisplayName>Basic Authentication 1</DisplayName>
   <Operation>Encode</Operation>
   <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
   <User ref="request.queryparam.username" />
   <Password ref="request.queryparam.password" />
   <AssignTo createNew="false">request.header.Authorization</AssignTo>
   <Source>request.header.Authorization</Source>
</BasicAuthentication>
```

### Error response and fault rule

```json
{
   "fault":{
      "detail":{
         "errorcode":"steps.basicauthentication.UnresolvedVariable"
      },
      "faultstring":"Unresolved variable : request.queryparam.password"
   }
}
```

Adapted (not in the official docs): the outer condition names `DecodeBaseAuthHeaders`, the Decode policy defined on this page, instead of `BA-Authentication`.

```xml
<FaultRule name="Basic Authentication Faults">
    <Step>
        <Name>AM-UnresolvedVariable</Name>
        <Condition>(fault.name Matches "UnresolvedVariable") </Condition>
    </Step>
    <Step>
        <Name>AM-AuthFailedResponse</Name>
        <Condition>(fault.name = "InvalidBasicAuthenticationSource")</Condition>
    </Step>
    <Condition>(BasicAuthentication.DecodeBaseAuthHeaders.failed = true) </Condition>
</FaultRule>
```

## Options / Props

### `<BasicAuthentication>` attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `name` | Internal policy name: letters, numbers, spaces, hyphens, underscores, periods; at most 255 characters. Use `<DisplayName>` for a natural-language UI label. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues flow execution after a failure. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off even if attached to a flow. | true | Optional |
| `async` | This attribute is deprecated. | false | Deprecated |

### Elements

| Element | Default | Presence | Type | Description |
|---|---|---|---|---|
| `<DisplayName>` | N/A; the `name` attribute is used if omitted | Optional | String | UI label. |
| `<Operation>` | N/A | Required | String: Encode, Decode | Whether the policy Base64 encodes or decodes credentials. |
| `<IgnoreUnresolvedVariables>` | true | Optional | Boolean | When `true`, no error if a variable cannot be resolved; usually set to `false` for this policy so a missing username or password raises an error. |
| `<User>` | N/A | Required | N/A | Encode: variable containing the username. Decode: variable where the decoded username is written. Attribute `ref` (Required, N/A): variable read (encode) or written (decode). |
| `<Password>` | N/A | Required | N/A | Encode: variable containing the password. Decode: variable where the decoded password is written. Attribute `ref` (Required, N/A): variable read (encode) or written (decode). |
| `<AssignTo>` | N/A | Required | String | Target variable set with the encoded or decoded value (for example `request.header.Authorization`). Attribute `createNew` (Optional, default false): `false` assigns only if the variable is currently unset (null); `true` always assigns. |
| `<Source>` | N/A | Required for the Decode operation | N/A | Decode: variable containing the string in the form `Basic Base64EncodedString` (for example `request.header.Authorization`). |

### Flow variables

| Variable | Description |
|---|---|
| `BasicAuthentication.{policy_name}.failed` | Set with a value of true when the policy fails. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.basicauthentication.InvalidBasicAuthenticationSource` | `500` | On a decode, the incoming `Base64` encoded string does not contain a valid value or the header is malformed (for example, does not start with `Basic`). |
| `steps.basicauthentication.UnresolvedVariable` | `500` | The required source variables for the decode or encode are not present. Occurs only if `IgnoreUnresolvedVariables` is false. |

### Deployment errors

| Error name | Occurs when |
|---|---|
| `UserNameRequired` | The `<User>` element must be present for the named operation. |
| `PasswordRequired` | The `<Password>` element must be present for the named operation. |
| `AssignToRequired` | The `<AssignTo>` element must be present for the named operation. |
| `SourceRequired` | The `<Source>` element must be present for the named operation. |

### Fault variables

| Variable | Where | Example |
|---|---|---|
| `fault.name="fault_name"` | `fault_name` is the last part of the fault code in the runtime errors table. | `fault.name Matches "UnresolvedVariable"` |
| `BasicAuthentication.policy_name.failed` | `policy_name` is the user-specified name of the policy that threw the fault. | `BasicAuthentication.BA-Authenticate.failed = true` |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/basic-authentication-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to Apigee and Apigee hybrid. This is an Extensible policy; use may have cost or utilization implications depending on your Apigee license (see https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/reference-overview-policy#policy-types).
- Deprecated: the `async` attribute ("This attribute is deprecated.").
- Permissive: Basic authentication does not provide confidentiality. The source warns: "Always send credentials over a TLS-enabled (HTTPS) connection to your backend service." The key/value map sample stores a username and password in a map with `"encrypted" : true`; the values shown are placeholders.
- Corrected from the official docs: the key/value map JSON had `"value" : "MyUsername` and `"value" : "MyPassword` without closing quotes.
- Source: variables `BasicAuthentication.{policy_name}.fault.cause` and `BasicAuthentication.{policy_name}.fault.name` are not currently being used by Apigee.
- For error handling trap the `errorcode` part of the error response, not the `faultstring`.
- The source links each runtime and deployment error to a troubleshooting page: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/policies/runtime/basic-authentication-runtime-errors and https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/policies/deployment/basic-authentication-deployment-errors
- Key Value Map Operations policy: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/key-value-map-operations-policy; Service Callout policy: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/service-callout-policy
- Policy schemas: https://github.com/apigee/api-platform-samples/tree/master/schemas/policy
- Corrected from the official docs: the KeyValueMapOperations sample writes `<Get assignTo="credentials.username" ...>` and `credentials.password`, while the Encode sample reads `<User ref="BasicAuth.credentials.username" />` and `<Password ref="BasicAuth.credentials.password" />`. With `<IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>` the Encode policy fails when the variables do not resolve, so both samples use the same names.
- Adapted from the official docs: both samples use `private.credentials.username` and `private.credentials.password`. The KeyValueMapOperations policy reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/key-value-map-operations-policy, retrieved 2026-11-30) says "Use the `private.` attribute with all variables when accessing a KVM with the `GET` command to hide the KVM information in a Debug session"; without it, retrieved values appear in cleartext in Debug sessions.
- Corrected from the official docs: the example fault rule uses `(BasicAuthentication.BA-Authentication.failed = true)`, but no policy on this page is named `BA-Authentication` (the fault variables example uses yet another name, `BA-Authenticate`). The condition now uses `BasicAuthentication.DecodeBaseAuthHeaders.failed`, the Decode policy above, which can raise both `InvalidBasicAuthenticationSource` (decode only) and `UnresolvedVariable` (decode or encode). Replace it with the name of the policy you handle.
- Adapted from the official docs: the Decode sample writes the decoded credentials to `private.inbound.username` and `private.inbound.password` instead of `request.header.username` and `request.header.password`, so the decoded password is not stored in a request header. The data masking page (https://docs.cloud.google.com/apigee/docs/api-platform/security/data-masking, retrieved 2026-11-30) says you can prevent sensitive data from appearing in the Trace tool and debug sessions "by choosing a name that begins with `private.` for your custom variables."

## Related

- [oauthv2-policy.md](./oauthv2-policy.md)
- [verify-api-key-policy.md](./verify-api-key-policy.md)
