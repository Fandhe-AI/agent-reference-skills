---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-add-policies
---

# Validate Gateway policy enforcement

Last part of the add-policies page (applies to Apigee and Apigee hybrid; Apigee Edge is documented separately): requests that confirm the AssignMessage, SpikeArrest, JavaScript, OASValidation, ServiceCallout and KVM policies are enforced on the GKE Gateway.

## Signature / Usage

`GATEWAY_IP_ADDRESS` is the Gateway IP address, `HOST_NAME` the hostname defined in the Gateway's `HTTPRoute`, and `API_KEY` the API key value from the testing setup on the security and quota page.

```bash
kubectl get gateways.gateway.networking.k8s.io GATEWAY_NAME -o=jsonpath="{.status.addresses[0].value}"
```

### AssignMessage (token injection)

```bash
curl http://GATEWAY_IP_ADDRESS/get -H "Host: HOST_NAME" -H "x-api-key: API_KEY"
```

A successful response includes an `Authorization` header with the generated bearer token, plus the `First`, `Second` and `Sum` headers set by the JavaScript policy.

### SpikeArrest

```bash
#!/bin/sh
for i in $(seq 1 11); do
    curl http://GATEWAY_IP_ADDRESS/get -H "Host: HOST_NAME" -H "x-api-key: API_KEY"
    sleep 1
done
```

```text
"fault":{"faultstring":"Spike arrest violation. Allowed rate : MessageRate{capacity=5, period=Minutes}","detail":{"errorcode":"policies.ratelimit.SpikeArrestViolation"}}}
```

### JavaScript

```bash
curl http://GATEWAY_IP_ADDRESS/get \
  -H "Host: HOST_NAME" \
  -H "x-api-key: API_KEY" \
  -H "X-Request-Type: external" -i
```

The policy sets three request headers, `First`, `Second` and `Sum`.

### OASValidation

An invalid `X-Request-Type` value fails:

```bash
curl "http://GATEWAY_IP_ADDRESS/get"  \
  -H "Host: HOST_NAME" \
  -H "x-api-key: API_KEY" \
  -H "X-Request-Type: badvalue"
```

```text
{"fault":{"faultstring":"OASValidation oas-validation-1 with resource \"oas:\/\/oas-validation-1.yaml\": failed with reason: \"[ERROR - Instance value (\"badvalue\") not found in enum (possible values: [\"internal\",\"external\"]): []]\"","detail":{"errorcode":"steps.oasvalidation.Failed"}}}
```

A valid value succeeds:

```bash
curl "http://GATEWAY_IP_ADDRESS/get"  \
  -H "Host: HOST_NAME" \
  -H "x-api-key: API_KEY" \
  -H "X-Request-Type: external" -i
```

### ServiceCallout

Open a debug session on the `global-ext-lb1-apim-policy` proxy in the environment created for the operator (filter: None (All transaction)), then send valid requests.

Adapted (not in the official docs): the URL `GATEWAY_IP_ADDRESSget` is written `http://GATEWAY_IP_ADDRESS/get`, as in every other request on this page.

```bash
curl "http://GATEWAY_IP_ADDRESS/get"  \
  -H "Host: HOST_NAME" \
  -H "x-api-key: API_KEY" \
  -H "X-Request-Type: external" -i
```

### KVM

Use `curl -i` to see the response headers. First request:

```bash
curl -i "http://GATEWAY_IP_ADDRESS/get" \
  -H "Host: HOST_NAME" \
  -H "x-api-key: API_KEY" \
  -H "X-Request-Type: external" \
  -H "KVM_NAME: next-value1" -i
```

The response header `mykvm: initvalue` shows the initial value. Second request:

Adapted (not in the official docs): the header text `-H "mykvm: next"X-Request-Type: external"` has unbalanced quotes; it is written `-H "X-Request-Type: external"`, as in the neighbouring requests.

```bash
curl -i "http://GATEWAY_IP_ADDRESS/get" \
  -H "Host: HOST_NAME" \
  -H "x-api-key: API_KEY" \
  -H "X-Request-Type: external" -H "mykvm: next-value2" -i
```

The response shows `mykvm: next-value2`. Third request:

```bash
curl -i "http://GATEWAY_IP_ADDRESS/get" \
  -H "Host: HOST_NAME" \
  -H "x-api-key: API_KEY" \
  -H "X-Request-Type: external" -H "mykvm: next-value3" -i
```

The response still shows the value stored by the previous transaction (`mykvm: next-value2`).

## Options / Props

| Policy | Expected result |
|--------|-----------------|
| SpikeArrest | Fault `policies.ratelimit.SpikeArrestViolation` once the rate of five per minute is exceeded |
| OASValidation | Fault `steps.oasvalidation.Failed` for an `X-Request-Type` value other than `internal` / `external` |
| JavaScript | Request headers `First`, `Second`, `Sum` set |
| KVM | `mykvm` response header carries the value stored by the previous transaction |

## Notes

- Corrected from the official docs: the ServiceCallout request was `curl "GATEWAY_IP_ADDRESSget"`; the KVM second request was `-H "mykvm: next"X-Request-Type: external" -H "mykvm: next-value2" -i`.
- Suspected error left as written: the first KVM request sends the header `KVM_NAME: next-value1`, and the source defines "`KVM_NAME` is the name of the KVM"; the KVM policy on the add-policies page puts the value of `request.header.mykvm`, and the second and third requests send a `mykvm` header.
- Source inconsistency: the add-policies page's banner says it applies to Apigee and Apigee hybrid, while the overview page's Requirements say the operator "can't be used with Apigee hybrid at this time" and the install page's banner says it applies to Apigee "but not to Apigee hybrid" (see [apigee-apim-operator-overview.md](./apigee-apim-operator-overview.md)).
- The source's SpikeArrest text says "ten times" while the script loops 11 times; the script is copied as written. The sample SpikeArrest output starts mid-document (`"fault":...}}}`), as in the source.
- The source also shows the Console steps for starting a debug session. The response example of the AssignMessage test (an `Authorization: Bearer` token and other headers) is omitted because it contains a real-looking token.
- Wait two minutes after deploying the Gateway policy before testing.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-add-policies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: the Apigee debug session and Trace are covered in `gcp-apigee-ops` debug pages; KVM and SpikeArrest semantics in `gcp-apigee`.

## Related

- [apigee-apim-operator-add-policies.md](./apigee-apim-operator-add-policies.md)
- [apigee-apim-operator-add-policies-template.md](./apigee-apim-operator-add-policies-template.md)
- [apigee-apim-operator-troubleshoot.md](./apigee-apim-operator-troubleshoot.md)
