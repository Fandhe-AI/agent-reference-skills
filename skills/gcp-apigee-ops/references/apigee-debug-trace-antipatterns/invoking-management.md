---
source: https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/invoking-management
---

# Antipattern: invoking Management API calls from an API proxy

The Apigee API (served by the Management Server component) is preferred for administrative tasks and should not be used for runtime logic in an API proxy flow. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### Antipattern

A custom JavaScript call to the Apigee API to read KVM information. If the Management Server is unavailable, the JavaScript fails and so does the API request.

```javascript
var response = httpClient.send('https://apigee.googleapis.com/v1/organizations/$ORG/environments/$ENV/keyvaluemaps')
```

### Best practice: read a KVM with KeyValueMapOperations

```xml
<KeyValueMapOperations mapIdentifier="urlMap" async="false"
    continueOnError="false" enabled="true" name="GetURLKVM">
  <DisplayName>GetURLKVM</DisplayName>
  <ExpiryTimeInSecs>86400</ExpiryTimeInSecs>
  <Scope>environment</Scope>
  <Get assignTo="urlHosti" index="2">
    <Key>
      <Parameter>urlHost_1</Parameter>
    </Key>
  </Get>
</KeyValueMapOperations>
```

### Best practice: developer app data with a VerifyAPIKey policy in the flow

Adapted (not in the official docs): removed the stray extra quote and the space inside the variable name (`""verifyapikey. VerifyAPIKey.app.name"`), and started the block after the XML comment line that names the example file.

```javascript
print("Application Name ", context.getVariable("verifyapikey.VerifyAPIKey.app.name"));
print("Created by:", context.getVariable("verifyapikey.VerifyAPIKey.app.created_by"));
```

### Best practice: no VerifyAPIKey policy, use AccessEntity and ExtractVariables

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<AccessEntity async="false" continueOnError="false" enabled="true" name="GetDeveloperApp">
  <DisplayName>GetDeveloperApp</DisplayName>
  <EntityType value="app"></EntityType>
  <EntityIdentifier ref="developer.app.name" type="appname"/>
  <SecondaryIdentifier ref="developer.id" type="developerid"/>
</AccessEntity>
```

Adapted (not in the official docs): removed the stray `"` after `GetDeveloperApp` in `<Source>`.

```xml
<ExtractVariables name="Extract-Developer App-Info">
  <!--
    The source element points to the variable populated by AccessEntity policy.
    The format is <policy-type>.<policy-name>
    In this case, the variable contains the whole developer profile.
  -->
  <Source>AccessEntity.GetDeveloperApp</Source>
  <VariablePrefix>developerapp</VariablePrefix>
  <XMLPayload>
    <Variable name="appld" type="string">
      <!-- You parse elements from the developer profile using XPath. -->
      <XPath>/App/AppId</XPath>
    </Variable>
  </XMLPayload>
</ExtractVariables>
```

## Options / Props

### Why Apigee APIs should not be called at runtime

| Reason / impact |
|-----------------|
| Dependency on Management Servers, which are not part of the Apigee runtime components and may not be highly available |
| Management Servers may not be provisioned in the same network or data center, adding latency and network hops |
| Management Server entries are cached for a longer period, so recent writes may not be visible in the proxy |
| User credentials for the Apigee APIs must be stored locally or in a secure store such as an encrypted KVM |
| Any Management Server failure affects API calls |

## Notes

- Corrected from the official docs: the source had `context.getVariable(""verifyapikey. VerifyAPIKey.app.name")` and `<Source>AccessEntity.GetDeveloperApp"</Source>`.
- The source's `appld` variable name (with a lowercase L) differs from the "appId" it describes in prose; it is kept as written.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/invoking-management (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The KeyValueMapOperations, VerifyAPIKey and AccessEntity policy references belong to `gcp-apigee`; REST: https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest

## Related

- [antipatterns-overview.md](./antipatterns-overview.md)
