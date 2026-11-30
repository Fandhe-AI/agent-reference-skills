---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-add-policies
---

# Validate Gateway policy enforcement

Last part of the add-policies page (applies to Apigee and Apigee hybrid; Apigee Edge is documented separately): requests that confirm the AssignMessage, SpikeArrest, JavaScript, OASValidation, ServiceCallout and KVM policies are enforced on the GKE Gateway.

## Signature / Usage

`GATEWAY_IP_ADDRESS` is the Gateway IP address, `HOST_NAME` the hostname defined in the Gateway's `HTTPRoute`, and `API_KEY` the API key value from the testing setup on the security and quota page. The requests assume that the `HTTPRoute` points at a backend you control (see the routing step on [apigee-apim-operator-add-policies-template.md](./apigee-apim-operator-add-policies-template.md)), not at `httpbin`. The `OASValidation` policy runs first in the request `preflow` and its specification marks the `X-Request-Type` header `required: true`, so every request that should pass carries `X-Request-Type: external`.

```bash
kubectl get gateways.gateway.networking.k8s.io GATEWAY_NAME -o=jsonpath="{.status.addresses[0].value}"
```

### AssignMessage (token injection)

Adapted (not in the official docs): adds `-H "X-Request-Type: external"`, which the `OASValidation` policy in the `preflow` requires, and `-s -o /dev/null -w '%{http_code}\n'`, which prints only the status code instead of the response body; a backend that echoes the request headers (as httpbin's `/get` does in the source) returns the API key and the injected token in it.

```bash
curl -s -o /dev/null -w '%{http_code}\n' http://GATEWAY_IP_ADDRESS/get -H "Host: HOST_NAME" -H "x-api-key: API_KEY" -H "X-Request-Type: external"
```

The source confirms the injection by reading the `Authorization: Bearer` header that `httpbin`'s `/get` echoes back in the response. That check is omitted here: it returns an access token of the `ApigeeGatewayPolicy` service account to the API caller.

### SpikeArrest

Adapted (not in the official docs): adds `-H "X-Request-Type: external"`, which the `OASValidation` policy in the `preflow` requires; without it the requests fail OASValidation before SpikeArrest runs. Each response is passed through `jq -c '{fault}'`, which prints only the `fault` object (`null` for a request that passes), so request headers echoed by the backend, including the API key, are not printed.

```bash
#!/bin/sh
for i in $(seq 1 11); do
    curl -s http://GATEWAY_IP_ADDRESS/get -H "Host: HOST_NAME" -H "x-api-key: API_KEY" -H "X-Request-Type: external" | jq -c '{fault}'
    sleep 1
done
```

```text
"fault":{"faultstring":"Spike arrest violation. Allowed rate : MessageRate{capacity=5, period=Minutes}","detail":{"errorcode":"policies.ratelimit.SpikeArrestViolation"}}}
```

### JavaScript

The policy sets three request headers, `First`, `Second` and `Sum`; the source checks them in the request headers that httpbin's `/get` echoes in its response body, so select only those three instead of printing the whole response, which also contains the API key:

Adapted (not in the official docs): `-i` replaced by `-s` and a `jq` filter that prints only the `First`, `Second` and `Sum` request headers from the echoed `headers` object.

```bash
curl -s http://GATEWAY_IP_ADDRESS/get \
  -H "Host: HOST_NAME" \
  -H "x-api-key: API_KEY" \
  -H "X-Request-Type: external" \
  | jq '.headers | with_entries(select(.key | ascii_downcase | IN("first", "second", "sum")))'
```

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

Adapted (not in the official docs): `-i` replaced by `-s -o /dev/null -w '%{http_code}\n'`, so a response body that echoes the request headers (as httpbin's `/get` does in the source) is not printed.

```bash
curl -s -o /dev/null -w '%{http_code}\n' "http://GATEWAY_IP_ADDRESS/get"  \
  -H "Host: HOST_NAME" \
  -H "x-api-key: API_KEY" \
  -H "X-Request-Type: external"
```

### ServiceCallout

Open a debug session on the `global-ext-lb1-apim-policy` proxy in the environment created for the operator (filter: None (All transaction)), then send valid requests.

Adapted (not in the official docs): the URL `GATEWAY_IP_ADDRESSget` is written `http://GATEWAY_IP_ADDRESS/get`, as in every other request on this page, and `-i` is replaced by `-s -o /dev/null -w '%{http_code}\n'`, so a response body that echoes the request headers (as httpbin's `/get` does in the source) is not printed (the debug session shows the transaction).

```bash
curl -s -o /dev/null -w '%{http_code}\n' "http://GATEWAY_IP_ADDRESS/get"  \
  -H "Host: HOST_NAME" \
  -H "x-api-key: API_KEY" \
  -H "X-Request-Type: external"
```

### KVM

The source uses `curl -i` to see the response headers; the requests below print only the response headers (`-s -D - -o /dev/null`), because a response body that echoes the request headers (as httpbin's `/get` does in the source) contains the API key. First request:

Adapted (not in the official docs): the header `KVM_NAME: next-value1` is sent as `mykvm: next-value1`, the request header that the `KVM` policy's `put` reads (`request.header.mykvm`), as in the second and third requests. `-i` is replaced by `-s -D - -o /dev/null` in all three requests.

```bash
curl -s -D - -o /dev/null "http://GATEWAY_IP_ADDRESS/get" \
  -H "Host: HOST_NAME" \
  -H "x-api-key: API_KEY" \
  -H "X-Request-Type: external" \
  -H "mykvm: next-value1"
```

The response header `mykvm: initvalue` shows the initial value. Second request:

Adapted (not in the official docs): the header text `-H "mykvm: next"X-Request-Type: external"` has unbalanced quotes; it is written `-H "X-Request-Type: external"`, as in the neighbouring requests, and `-i` is replaced by `-s -D - -o /dev/null`.

```bash
curl -s -D - -o /dev/null "http://GATEWAY_IP_ADDRESS/get" \
  -H "Host: HOST_NAME" \
  -H "x-api-key: API_KEY" \
  -H "X-Request-Type: external" -H "mykvm: next-value2"
```

The response shows `mykvm: next-value2`. Third request:

Adapted (not in the official docs): `-i` replaced by `-s -D - -o /dev/null`.

```bash
curl -s -D - -o /dev/null "http://GATEWAY_IP_ADDRESS/get" \
  -H "Host: HOST_NAME" \
  -H "x-api-key: API_KEY" \
  -H "X-Request-Type: external" -H "mykvm: next-value3"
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

- Adapted from the official docs: in the source the backend is httpbin, whose `/get` echoes the request headers, including `x-api-key` and the token injected by AssignMessage, in its response body. The requests here print only the status code, only the response headers (KVM), or only allowlisted fields with `jq` (the SpikeArrest `fault` object, the JavaScript `First` / `Second` / `Sum` headers), instead of the whole response that the source prints with `curl` or `curl -i`.
- Corrected from the official docs: the ServiceCallout request was `curl "GATEWAY_IP_ADDRESSget"`; the KVM second request was `-H "mykvm: next"X-Request-Type: external" -H "mykvm: next-value2" -i`.
- Corrected from the official docs: the first KVM request sent `-H "KVM_NAME: next-value1"` ("`KVM_NAME` is the name of the KVM"); the source says the KVM policy "inserts the new value for `mykey` obtained from the request header `mykvm`", and the `KVM` resource puts `request.header.mykvm`.
- Source inconsistency: the source's expected KVM responses are kept as written. After the second request (`mykvm: next-value2`) it says the response shows `mykvm: next-value2` because "the value of the `mykvm` header is updated to the value of the request header `mykvm`", while after the third request (`mykvm: next-value3`) it shows `mykvm: next-value2` and says "the value displayed in the response is the values stored in the previous transaction". By the second explanation, the second response would show `next-value1`, the value sent by the first request.
- Corrected from the official docs: the AssignMessage request and the SpikeArrest script had no `X-Request-Type` header (`curl http://GATEWAY_IP_ADDRESS/get -H "Host: HOST_NAME" -H "x-api-key: API_KEY"`). The `OASValidation` resource marks `X-Request-Type` as `required: true`, the template runs `oas-validation-1` first in the request `preflow`, and the OASValidation policy "Validates that the required parameters are present in the request, including path, header, query and cookie parameters" (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/oas-validation-policy, retrieved 2026-11-30).
- Source inconsistency: the add-policies page's banner says it applies to Apigee and Apigee hybrid, while the overview page's Requirements say the operator "can't be used with Apigee hybrid at this time" and the install page's banner says it applies to Apigee "but not to Apigee hybrid" (see [apigee-apim-operator-overview.md](./apigee-apim-operator-overview.md)).
- The source's SpikeArrest text says "ten times" while the script loops 11 times; the script is copied as written. The sample SpikeArrest output starts mid-document (`"fault":...}}}`), as in the source.
- The source also shows the Console steps for starting a debug session.
- Adapted from the official docs: the source's AssignMessage check and its response example (httpbin's echoed headers with an `Authorization: Bearer` token) are omitted, because a backend that echoes request headers returns the service account's access token to every caller with an API key.
- The source's sample responses (JavaScript headers `First`, `Second`, `Sum` in the response body) come from `httpbin` echoing the request headers; a backend you control shows them only if it reports the request headers it received.
- Wait two minutes after deploying the Gateway policy before testing.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-add-policies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: the Apigee debug session and Trace are covered in `gcp-apigee-ops` debug pages; KVM and SpikeArrest semantics in `gcp-apigee`.

## Related

- [apigee-apim-operator-add-policies.md](./apigee-apim-operator-add-policies.md)
- [apigee-apim-operator-add-policies-template.md](./apigee-apim-operator-add-policies-template.md)
- [apigee-apim-operator-troubleshoot.md](./apigee-apim-operator-troubleshoot.md)
