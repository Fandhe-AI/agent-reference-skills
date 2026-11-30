---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-add-policies
---

# Add policies to the GKE Gateway (policy resources)

How to add Apigee runtime policies and a Google token injection policy to the GKE Gateway with the Apigee Operator for Kubernetes, going beyond API product enforcement. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). The template rule, template and gateway policy steps are on [apigee-apim-operator-add-policies-template.md](./apigee-apim-operator-add-policies-template.md); testing is on [apigee-apim-operator-add-policies-validate.md](./apigee-apim-operator-add-policies-validate.md).

## Signature / Usage

### Service account for token creation (optional)

Needed only if you create Google tokens. Skip the first command if you already created `apigee-apim-gsa` during installation.

```bash
gcloud iam service-accounts create apigee-apim-gsa --project=$PROJECT_ID
```

```bash
gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member "serviceAccount:apigee-apim-gsa@$PROJECT_ID.iam.gserviceaccount.com" \
  --role "roles/iam.serviceAccountTokenCreator"
```

```bash
gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member "serviceAccount:apigee-apim-gsa@$PROJECT_ID.iam.gserviceaccount.com" \
  --role "roles/iam.serviceAccountUser"
```

### Define the policies

The following file (`apigee-policies.yaml`, in the `apim` namespace) specifies SpikeArrest (peak rate five per minute), JavaScript (adds request headers), the Google token injection policy (an `AssignMessage` with a `googleAccessToken`), KVM, OASValidation and ServiceCallout policies.

```yaml
# apigee-policies.yaml
apiVersion: apim.googleapis.com/v1
kind: SpikeArrest
metadata:
  name: spike-arrest
  namespace: apim
spec:
  identifier:
    ref: request.header.name
  useEffectiveCount: true
  peakMessageRate:
    value: "5pm"
---
apiVersion: apim.googleapis.com/v1
kind: Javascript
metadata:
  name: js-add-headers
  namespace: apim
spec:
  timeLimit: 2000
  source: |
    var sum = 1+1;
    context.setVariable("request.header.first", 1);
    context.setVariable("request.header.second", 1);
    context.setVariable("request.header.sum", sum);
---
apiVersion: apim.googleapis.com/v1
kind: AssignMessage
metadata:
  name: google-token-policy
  namespace: apim
spec:
  setActions:
    - authentication:
        googleAccessToken:
          scopes:
            - 'https://www.googleapis.com/auth/cloud-platform'
  AssignTo:
    createNew: false
    type: request
---
apiVersion: apim.googleapis.com/v1
kind: KVM
metadata:
  name: kvm-1
  namespace: apim
spec:
  delete:
  - keys:
    - value: mykey
  exclusiveCache: true
  expiryTimeInSecs: 3600
  get:
  - assignTo: response.header.mykvm
    keys:
    - value: mykey
  initialEntries:
  - keys:
    - key1
    values:
    - val1
  - keys:
    - mykey
    values:
    - initvalue
  isEncrypted: false
  put:
  - keys:
    - value: mykey
    values:
    - value: request.header.mykvm
  scope: environment
---
apiVersion: apim.googleapis.com/v1
kind: OASValidation
metadata:
  name: oas-validation-1
  namespace: apim
spec:
  openApiSpec: |
    openapi: 3.0.4
    info:
      title: Sample API
      description: Optional multi/single line description.
      version: 0.1.9
    servers:
      - url: http://apigee-apim-operator-test.apigee.net
        description: Optional server description, our main host in httproute
    paths:
      /get:
        get:
          summary: just for test
          description: Optional extended description in CommonMark or HTML.
          parameters:
            - name: X-Request-Type
              in: header
              description: Must be 'internal' or 'external'.
              required: true
              schema:
                type: string
                enum:
                  - internal
                  - external
          responses:
            '200': # status code
              description: A JSON object
              content:
                application/json:
                  schema:
                    type: object
                    properties:
                      headers:
                        type: object
  source: request
---
apiVersion: apim.googleapis.com/v1
kind: ServiceCallout
metadata:
  name: service-callout-1
  namespace: apim
spec:
  request:
    clearPayload: true
    variable: myRequest
    ignoreUnresolvedVariables: true
    removeActions:
      - payload: true
      - queryParams:
        - name: rq-param1
        - name: rq-param2
    copyActions:
      - version: true
      - verb: true
    addActions:
      - headers:
        - name: X-header1
          value: value1
        - name: X-header2
          value: value2
      - queryParams:
        - name: q-param1
          value: value1
        - name: q-param2
          value: value2
    setActions:
      - verb: PUT
      - formParams:
        - name: f-param1
          value: value1
        - name: f-param2
          value: value2
  response: calloutResponse
  timeout: 30000
  httpTargetConnection:
    URL: https://httpbin.org/put
    properties:
      - name: success.codes
        value: 1xx,2xx,3xx,400
      - name: supports.http11
        value: "true"
```

```bash
kubectl -n apim apply -f apigee-policies.yaml
```

## Options / Props

### Policies the operator can add to the Gateway

| Policy | Kind in the example |
|--------|---------------------|
| SpikeArrest | `SpikeArrest` |
| JavaScript | `Javascript` |
| Google token injection (via AssignMessage) | `AssignMessage` |
| GenerateJWT | listed in the template rule (`GenerateJWT`); no resource shown |
| KVM | `KVM` |
| OASValidation | `OASValidation` |
| ServiceCallout | `ServiceCallout` |
| OAuthv2 | listed in the template rule (`OAuthv2`); no resource shown |
| ResponseCache | listed; no resource shown |
| VerifyAPIKey | listed; no resource shown |

## Notes

- All resources use `apiVersion: apim.googleapis.com/v1`.
- Source inconsistency: this page's banner says it applies to Apigee and Apigee hybrid, while the overview page's Requirements say the operator "can't be used with Apigee hybrid at this time" and the install page's banner says it applies to Apigee "but not to Apigee hybrid" (see [apigee-apim-operator-overview.md](./apigee-apim-operator-overview.md)).
- Google token injection uses either Google OAuth access tokens or OpenID Connect tokens to authenticate with Google services; the example requests a `googleAccessToken` with the `https://www.googleapis.com/auth/cloud-platform` scope, which is a broad scope. The service account needs `roles/iam.serviceAccountTokenCreator` and `roles/iam.serviceAccountUser`; the source grants them at project level.
- The `ServiceCallout` example calls `https://httpbin.org/put` over HTTPS and accepts `1xx,2xx,3xx,400` as success codes; the KVM example sets `isEncrypted: false`.
- Policy reference pages (SpikeArrest, JavaScript, GenerateJWT, KVM, OASValidation, ServiceCallout, OAuthv2, ResponseCache, VerifyAPIKey) are covered by `gcp-apigee`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-add-policies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [apigee-apim-operator-add-policies-template.md](./apigee-apim-operator-add-policies-template.md)
- [apigee-apim-operator-add-policies-validate.md](./apigee-apim-operator-add-policies-validate.md)
- [apigee-apim-operator-security-quota.md](./apigee-apim-operator-security-quota.md)
