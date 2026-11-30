---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/shared-flows
---

# Reusable Shared Flows

A shared flow combines policies and resources that can be consumed from multiple API proxies and from other shared flows. It has no endpoint and can be used only from a proxy or shared flow in the same organization. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Policy inside the shared flow

The source's policy keys the limit on a request header and takes the weight from another request header, which the client sets. The example below leaves out `<Identifier>` and `<MessageWeight>`, so one rate applies to all requests that run the shared flow.

Adapted (not in the official docs): added `<UseEffectiveCount>true</UseEffectiveCount>`; removed `<Identifier ref="request.header.some-header-name"/>` and `<MessageWeight ref="request.header.weight"/>`.

```xml
<SpikeArrest async="false" continueOnError="false" enabled="true" name="Spike-Arrest">
    <DisplayName>Spike Arrest</DisplayName>
    <Properties/>
    <Rate>30ps</Rate>
    <UseEffectiveCount>true</UseEffectiveCount>
</SpikeArrest>
```

### Shared flow definition

```xml
<SharedFlow name="default">
    <Step>
        <Name>Spike-Arrest</Name>
    </Step>
</SharedFlow>
```

### Import a shared flow bundle

The bundle is imported as `traffic-management-shared`, the name that the FlowCallout example below calls.

Adapted (not in the official docs): `name=mySharedFlow` changed to `name=traffic-management-shared`.

```bash
curl "https://apigee.googleapis.com/v1/organizations/$ORG/sharedflows?action=import&name=traffic-management-shared" \
  -X POST \
  -F "file=@sharedflow.zip" \
  -H "Authorization: Bearer $TOKEN"
```

### Deploy a shared flow

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
curl "https://apigee.googleapis.com/v1/organizations/${ORG}/environments/${ENV}/sharedflows/${SHAREDFLOW}/revisions/${REV}/deployments" \
  -X POST \
  -H "Authorization: Bearer $TOKEN"
```

### Call a shared flow with FlowCallout

```xml
<FlowCallout async="false" continueOnError="false" enabled="true" name="Traffic-Management-Flow-Callout">
    <DisplayName>Traffic Management FlowCallout</DisplayName>
    <Properties/>
    <SharedFlowBundle>traffic-management-shared</SharedFlowBundle>
</FlowCallout>
```

## Options / Props

### Development steps

| Step | Detail |
|---|---|
| 1. Decide the shared features | For example traffic management such as suppressing spikes |
| 2. Develop the shared flow | Policies and resources, as in an API proxy |
| 3. Deploy the shared flow | Before the consuming proxies; same organization and same environment; successful deployments are zero-downtime |
| 4. Develop the consuming proxy | `FlowCallout` policy, or attach through a flow hook |
| 5. Deploy the consuming proxy | After the shared flow, to the same environment |
| 6. Debug iteratively | Send requests to a proxy endpoint whose flow includes the `FlowCallout`; use the Debug tab |

### Example uses

| Category | Contents |
|---|---|
| Security | Authorization code using OAuth and API key verification, plus threat protection |
| Logging | Generating standard error messages |
| Mediation | Transforming between XML and JSON message formats |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Archive deployments: in environments enabled for archive deployments, you cannot manage shared flows using the Apigee UI, API, or gcloud; use Apigee in VS Code.
- You cannot send requests directly to a shared flow; always test it with calls to an API proxy that calls out to it.
- Handle faults from within the API proxy that calls the shared flow rather than within the shared flow itself.
- `$TOKEN` is an OAuth 2.0 access token; `$ORG`, `$ENV`, `$SHAREDFLOW` and `$REV` are environment variables for the request.
- With Apigee Spaces enabled you can associate a shared flow with a Space when creating it. The source also shows the Console steps (creating, uploading and calling a shared flow), omitted here.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/shared-flows (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source's SpikeArrest example has no `<UseEffectiveCount>` element, so it uses the default `false`. The SpikeArrest reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy, retrieved 2026-11-30) says "Although the default value is `false`, Apigee organizations should set this element to `true`." and "The use of `<UseEffectiveCount>` with a value or `false` is not supported for *any* Apigee organizations or for Apigee hybrid organizations running production workloads." The example on this page adds `<UseEffectiveCount>true</UseEffectiveCount>`.
- Corrected from the official docs: the SpikeArrest policy in the shared flow uses `<Identifier ref="request.header.some-header-name"/>` and `<MessageWeight ref="request.header.weight"/>`. A client sets both headers, so it could send a new identifier or a weight of `0` to avoid the limit. The SpikeArrest reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy, retrieved 2026-11-30) says that if `<Identifier>` is empty, "one rate limit is enforced for all requests into the API proxy"; the example leaves out both elements.
- Corrected from the official docs: the import example uses `name=mySharedFlow`, while the FlowCallout example calls `<SharedFlowBundle>traffic-management-shared</SharedFlowBundle>`. The import uses `name=traffic-management-shared` so the two examples match.

## Related

- [flow-hooks.md](./flow-hooks.md)
- [connecting-proxies-other-proxies.md](./connecting-proxies-other-proxies.md)
- [what-are-flows.md](./what-are-flows.md)
