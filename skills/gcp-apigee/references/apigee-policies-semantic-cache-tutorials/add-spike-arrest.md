---
source: https://docs.cloud.google.com/apigee/docs/api-platform/tutorials/add-spike-arrest
---

# Add a SpikeArrest policy (tutorial)

Tutorial that adds the SpikeArrest policy to an existing API proxy to guard the target service against sudden traffic spikes (increased usage, buggy clients or malicious attacks). When the number of requests exceeds the rate limit, the API returns an HTTP `429` error. Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.

## Signature / Usage

### Default policy XML

The policy created in the Develop tab (default name prefix `SA-`) looks like this. The default has no `<UseEffectiveCount>` element (default `false`, smoothing), which is not supported for Apigee organizations or for Apigee hybrid organizations running production workloads; the example below adds `<UseEffectiveCount>true</UseEffectiveCount>`. The default also keys the limit on a request header and takes the weight from another request header, which the client sets; the example below leaves out `<Identifier>` and `<MessageWeight>`, so one rate applies to all requests into the proxy, which is what protects the backend from a spike.

Adapted (not in the official docs): added `<UseEffectiveCount>true</UseEffectiveCount>`; removed `<Identifier ref="request.header.some-header-name"/>` and `<MessageWeight ref="request.header.weight"/>`.

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<SpikeArrest continueOnError="false" enabled="true" name="SA-">
    <DisplayName>SA-</DisplayName>
    <Properties/>
    <Rate>30ps</Rate>
    <UseEffectiveCount>true</UseEffectiveCount>
</SpikeArrest>
```

Change the `<Rate>` element to `1pm` to see the policy act: with `<UseEffectiveCount>true</UseEffectiveCount>` the count is synchronized across message processors in the region, so about one request per minute is allowed. Rates are an integer per minute (`pm`) or per second (`ps`).

## Notes

- Requirements: an Apigee installation, a working API proxy with at least one policy attached, and an HTTP API client such as `curl`.
- Steps (Console, adapted): create the policy under Policies (Traffic Management > SpikeArrest), attach it to a step in the Request element of the proxy endpoint `default` PreFlow (at the very beginning of the flow), edit `<Rate>`, click Save. The source also shows these Console steps; they are not reproduced here.
- Corrected from the official docs: the tutorial attaches the policy in the **Response** pane ("Click the **+** button next to **PreFlow** in the **Response** pane"; "the Spike Arrest policy step in the **Response** element of the PreFlow"). In the response flow the request has already reached the target, so the policy only turns over-limit responses into `429` and does not protect the backend from the spike. The Quota / SpikeArrest comparison page (https://docs.cloud.google.com/apigee/docs/api-platform/develop/comparing-quota-and-spike-arrest-policies, retrieved 2026-11-30) says for SpikeArrest: "Attach it to the **ProxyEndpoint Request PreFlow**, generally at the very beginning of the flow. This provides spike protection at the entry point of your API proxy." The steps above follow that placement. See [comparing-quota-and-spike-arrest-policies.md](../apigee-policies-quota-spike-arrest/comparing-quota-and-spike-arrest-policies.md).
- `1pm` is a very low limit used only to demonstrate the policy; typically a much higher limit is used. The tutorial says SpikeArrest uses a smoothing algorithm across multiple message processors, which affects the actual behavior you see (this describes the default `false`; the example on this page uses `true`, see the notes below); the property inspector `Rate` value and the XML stay in sync.
- Source inconsistency: the tutorial says "The behavior of SpikeArrest involves a smoothing algorithm across multiple message processors", and its default policy XML has no `<UseEffectiveCount>` element (default `false`, smoothing); the SpikeArrest policy reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy, retrieved 2026-11-30) says for `<UseEffectiveCount>` "Although the default value is `false`, Apigee organizations should set this element to `true`." and "Rate smoothing is not supported for Apigee organizations.", and the Quota / SpikeArrest comparison page (https://docs.cloud.google.com/apigee/docs/api-platform/develop/comparing-quota-and-spike-arrest-policies, retrieved 2026-11-30) says "Smoothing is not coordinated across Message Processors." See [spike-arrest-policy.md](../apigee-policies-quota-spike-arrest/spike-arrest-policy.md).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/tutorials/add-spike-arrest (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). Policy reference: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy
- Corrected from the official docs: the tutorial's default policy XML has no `<UseEffectiveCount>` element, so it uses the default `false`. The SpikeArrest reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy, retrieved 2026-11-30) says "Although the default value is `false`, Apigee organizations should set this element to `true`." and "The use of `<UseEffectiveCount>` with a value or `false` is not supported for *any* Apigee organizations or for Apigee hybrid organizations running production workloads." The example on this page adds `<UseEffectiveCount>true</UseEffectiveCount>`.
- Corrected from the official docs: the default policy XML keys the limit on `request.header.some-header-name` and weights it by `request.header.weight`. A client sets both headers, so it could send a new identifier or a weight of `0` to avoid the limit. The SpikeArrest reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy, retrieved 2026-11-30) says that if `<Identifier>` is empty, "one rate limit is enforced for all requests into the API proxy"; the example leaves out both elements.
- Corrected from the official docs: the tutorial says `1pm` allows "roughly two requests allowed every 60 seconds in the cloud", which describes the per-message-processor smoothing of `<UseEffectiveCount>false</UseEffectiveCount>`. The SpikeArrest reference describes `true` as distributed in a region with counts synchronized across message processors, so the body describes the `true` case used by the example.

## Related

- [prompt-token-limit-policy.md](./prompt-token-limit-policy.md)
