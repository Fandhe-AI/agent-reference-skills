---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/shared-flow-bundle-configuration-reference
---

# Shared flow bundle configuration reference

Directory structure and configuration elements of a shared flow bundle: base configuration, policies, resources and the `SharedFlow` step sequence. A shared flow is reusable functionality similar to an API proxy. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

The bundle is organized like an API proxy bundle: a base configuration file named after the bundle at the root, `/sharedflowbundle/policies`, `/sharedflowbundle/resources` and `/sharedflowbundle/sharedflows/default.xml`.

### Base configuration

```text
/sharedflowbundle/traffic-management-shared.xml
```

```xml
<SharedFlowBundle revision="2" name="traffic-management-shared">
    <ConfigurationVersion majorVersion="4" minorVersion="0"/>
    <CreatedAt>1478637529218</CreatedAt>
    <CreatedBy>gladys@example.com</CreatedBy>
    <Description>Shared flow to moderate API traffic</Description>
    <DisplayName>traffic-management-shared</DisplayName>
    <LastModifiedAt>1481573374023</LastModifiedAt>
    <LastModifiedBy>gladys@example.com</LastModifiedBy>
    <Policies>
        <Policy>Auth-Flow-Callout</Policy>
        <Policy>Extract-Token</Policy>
        <Policy>Spike-Arrest</Policy>
    </Policies>
    <Resources>
        <Resource>jsc://extract-token.js</Resource>
    </Resources>
    <SharedFlows>
        <SharedFlow>default</SharedFlow>
    </SharedFlows>
</SharedFlowBundle>
```

### Shared flow sequence

```text
/sharedflowbundle/sharedflows/default.xml
```

Three steps executed top to bottom (the SpikeArrest policy first, a FlowCallout policy last in the source's description):

```xml
<SharedFlow name="default">
    <Step>
        <Name>Spike-Arrest</Name>
    </Step>
    <Step>
        <Name>Extract-Token</Name>
    </Step>
    <Step>
        <Name>Auth-Flow-Callout</Name>
    </Step>
</SharedFlow>
```

## Options / Props

### Base configuration attributes (`SharedFlowBundle`)

| Name | Description | Default | Required? |
| --- | --- | --- | --- |
| `name` | Name of the bundle, unique within an organization. Valid characters: `A-Za-z0-9_-` | N/A | Yes |
| `revision` | Revision number; tracked automatically by Apigee | N/A | No |

### Base configuration elements

| Name | Description | Default | Required? |
| --- | --- | --- | --- |
| `ConfigurationVersion` | Configuration schema version; only `majorVersion 4` and `minorVersion 0` is supported | 4.0 | No |
| `CreatedAt` and `CreatedBy` | Creation date/time (epoch time) and the email of the creator | — | — |
| `Description` | Description shown in the Apigee UI | N/A | No |
| `DisplayName` | User-friendly name that may differ from `name` | N/A | No |
| `LastModifiedAt` and `LastModifiedBy` | Last modification date/time (epoch time) and the email of the modifier | — | — |
| `Policies` | Manifest of policies in `/policies` | N/A | No |
| `Resources` | Manifest of resources (JavaScript, Python, Java, XSLT) in `/resources` | N/A | No |
| `SharedFlows` | Shared flow that the bundle contains; only one child `<SharedFlow>` is supported (one shared flow per bundle) | N/A | Yes |

### Shared flow configuration attributes

| Name | Description | Default | Required? |
| --- | --- | --- | --- |
| `SharedFlow` `name` | Name of the shared flow, unique within an organization. Valid characters: `A-Za-z0-9_-` | N/A | Yes |
| `revision` | Revision number; tracked automatically by Apigee | N/A | No |

### Shared flow configuration elements

| Name | Description | Default | Required? |
| --- | --- | --- | --- |
| `SharedFlow` | Sequence of policies in the shared flow | N/A | Yes |
| `Step` | Stage in the flow's sequence | N/A | Yes |
| `Name` | Name of the item referenced by the step; equals the item's unique identifier, such as a policy's `name` attribute value | N/A | Yes |

## Notes

- Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.
- `/policies` holds the XML for all policies attachable to the shared flow; resources are scripts, code and XSL transformations attached through policies (see the policy reference overview and the resource files documentation for supported types).
- The source describes the sample `Policies` / `Resources` manifests as normally present when the shared flow was created with the management UI; the `Policies` row mentions the Edge management UI. Left as written.
- The source's description of the sample flow names a FlowCallout policy last, while the sample's last step is `Auth-Flow-Callout`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/shared-flow-bundle-configuration-reference (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [api-proxy-configuration-reference.md](./api-proxy-configuration-reference.md)
