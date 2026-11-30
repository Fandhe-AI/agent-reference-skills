---
source: https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-quickstart
---

# Apigee Extension Processor quickstart

Configure the Apigee Extension Processor so that API policies are applied to traffic through a Service Extensions-enabled global external Application Load Balancer. The source's sample fronts `httpbin.org`; this page uses a backend you control (`BACKEND_FQDN`) instead, because the AssignMessage step injects a Google access token into the requests forwarded to the backend. Create the load balancer, an Apigee environment and environment group, a no-target Extension Processor proxy, and the traffic extension through the Extension Processor provisioning API (`apimServiceExtensions`), then attach VerifyAPIKey and AssignMessage policies. Applies to Apigee; Apigee Edge is documented separately.

## Signature / Usage

### Set environment variables and token

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export PROJECT_ID=PROJECT_ID
export ORG_NAME="${PROJECT_ID}"
export REGION=REGION
export INSTANCE=INSTANCE
export VPC_NETWORK_NAME=VPC_NETWORK_NAME
export SUBNET=SUBNET
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also, `echo $TOKEN` is removed so the access token is not printed to the terminal or its logs.

```bash
export TOKEN="$(gcloud auth print-access-token)"
```

### Configure a load balancer for the backend service

```bash
gcloud compute addresses create IP_ADDRESS --ip-version=IPV4 --global
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
IP="$(gcloud compute addresses describe IP_ADDRESS --format="get(address)" --global)"
```

Adapted (not in the official docs): the certificate domain is changed from `nip.io` to `"${IP}.nip.io"`, the host name that resolves to the load balancer address saved in `IP` above.

```bash
gcloud compute ssl-certificates create SSL_CERT_NAME \
  --domains="${IP}.nip.io"
```

```bash
gcloud compute network-endpoint-groups create NEG_NAME \
  --network-endpoint-type=INTERNET_FQDN_PORT \
  --default-port=443 \
  --global
```

Adapted (not in the official docs): the NEG endpoint is changed from `httpbin.org` to `BACKEND_FQDN`, the FQDN of a backend you control, because the AssignMessage policy below sends a Google access token to the backend and `httpbin.org` is a third-party service that returns the request headers in its response.

```bash
gcloud compute network-endpoint-groups update NEG_NAME \
  --add-endpoint=fqdn=BACKEND_FQDN,port=443 \
  --global
```

```bash
gcloud compute backend-services create BACKEND_SERVICE_NAME \
  --load-balancing-scheme=EXTERNAL_MANAGED \
  --protocol=HTTPS \
  --global
```

```bash
gcloud compute backend-services add-backend BACKEND_SERVICE_NAME \
  --network-endpoint-group=NEG_NAME \
  --global-network-endpoint-group \
  --global
```

```bash
gcloud compute url-maps create URL_MAP_NAME \
  --default-service BACKEND_SERVICE_NAME \
  --global
```

```bash
gcloud compute target-https-proxies create TARGET_PROXY_NAME \
  --global \
  --ssl-certificates SSL_CERT_NAME \
  --global-ssl-certificates \
  --url-map URL_MAP_NAME \
  --global-url-map
```

```bash
gcloud compute forwarding-rules create FORWARDING_RULE_NAME \
  --load-balancing-scheme=EXTERNAL_MANAGED \
  --network-tier=PREMIUM \
  --address=IP_ADDRESS \
  --target-https-proxy=TARGET_PROXY_NAME \
  --ports=443 \
  --global
```

### Create the Apigee environment, attach it, and create the environment group

```bash
curl -i -X POST -H  "Authorization: Bearer $TOKEN" \
    "https://apigee.googleapis.com/v1/organizations/$ORG_NAME/environments" -H "Content-Type:application/json" -d \
    '{
        "name": "ENV_NAME",
        "displayName": "ENV_NAME",
        "state": "ACTIVE",
        "deploymentType": "PROXY",
        "apiProxyType": "PROGRAMMABLE",
        "type": "COMPREHENSIVE",
        "properties":
        {"property": [
            {
            "name": "apigee-service-extension-enabled",
            "value": "true"
            }
          ]
        }
    }'
```

```bash
curl -i -X POST -H "Authorization: Bearer $TOKEN" \
    "https://apigee.googleapis.com/v1/organizations/$ORG_NAME/instances/$INSTANCE/attachments" -H "Content-Type:application/json" -d \
    '{
        "environment": "ENV_NAME"
        }'
```

```bash
curl -H "Authorization: Bearer $TOKEN" -X POST \
    "https://apigee.googleapis.com/v1/organizations/$ORG_NAME/envgroups" -H "Content-Type:application/json" -d \
    '{
        "name": "ENV_GROUP_NAME",
        "hostnames": ["ENV_GROUP_HOSTNAME"]
        }'
```

Adapted (not in the official docs): added the missing space between `POST` and the line-continuation backslash, which otherwise glues `POST` to the URL.

```bash
curl -H "Authorization: Bearer $TOKEN" -X POST \
    "https://apigee.googleapis.com/v1/organizations/$ORG_NAME/envgroups/ENV_GROUP_NAME/attachments" -H "content-type:application/json" -d \
        '{
            "name": "ENV_GROUP_NAME",
            "environment": "ENV_NAME"
        }' 
```

### No-target Extension Processor proxy

The proxy XML shown by the source for a **No target** proxy with any base path (the path is not used):

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<APIProxy revision="1" name="extproc-sample">
    <DisplayName/>
    <Description/>
    <CreatedAt>1739581781912</CreatedAt>
    <LastModifiedAt>1739582447868</LastModifiedAt>
    <BasePaths>/</BasePaths>
    <Policies></Policies>
    <ProxyEndpoints>
        <ProxyEndpoint>default</ProxyEndpoint>
    </ProxyEndpoints>
</APIProxy>
```

### Create the traffic extension (provisioning API)

Adapted (not in the official docs): added the missing comma after `"extensionProcessor"`, and replaced `$REGION`, `$SUBNET`, and `project/my-project` (shell variables are not expanded inside the single-quoted body; the resource path starts with `projects/`) with placeholders. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
curl -X POST -H  "Authorization: Bearer $TOKEN" \
    "https://apigee.googleapis.com/v1/organizations/${ORG_NAME}/apimServiceExtensions?apimServiceExtensionId=TRAFFIC_EXT_NAME" \
    -H "Content-Type:application/json" -d \
    '{
      "extensionProcessor": "TARGET_PROXY_NAME",
      "lbForwardingRule": "LB_FORWARDING_RULE",
      "network" : "NETWORK",
      "networkConfigs": [
        {
          "region": "REGION",
          "subnet": "projects/PROJECT_ID/regions/REGION/subnetworks/SUBNET"
        }
      ],
      "extensions": [
        {
          "name": "TARGET_PROXY_NAME",
          "matchCondition": "CEL_EXPRESSION",
          "failOpen": FAIL_OPEN,
          "hostname": "ENV_GROUP_HOSTNAME",
          "supportedEvents": [
            "REQUEST_HEADERS",
            "RESPONSE_HEADERS"
          ]
        }
      ]
    }'
```

Update the `extensions` attribute with `PATCH` and `updateMask`:

Adapted (not in the official docs): added the missing comma after `NEW_FAIL_OPEN`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
curl -X PATCH -H  "Authorization: Bearer $TOKEN" \
  "https://apigee.googleapis.com/v1/organizations/${ORG_NAME}/apimServiceExtensions/TRAFFIC_EXT_NAME?updateMask=extensions" \
  -H "Content-Type:application/json" -d \
  '{
    "extensions": [
      {
        "name": "TARGET_PROXY_NAME",
        "matchCondition": "NEW_CEL_EXPRESSION",
        "failOpen": NEW_FAIL_OPEN,
        "hostname": "NEW_ENV_GROUP_HOSTNAME",
        "supportedEvents": [
          "REQUEST_HEADERS",
          "RESPONSE_HEADERS"
        ]
      }
    ]
  }'
```

### Use policies: VerifyAPIKey and AssignMessage

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<VerifyAPIKey continueOnError="false" enabled="true" name="VA-verify-api-key">
  <DisplayName>VA-verify-api-key</DisplayName>
  <Properties/>
  <APIKey ref="request.queryparam.x-api-key"/>
</VerifyAPIKey>
```

Adapted (not in the official docs): the query parameter in the test request was changed from `key` to `x-api-key` to match the `APIKey ref` above.

```bash
curl "https://LB_DOMAIN_NAME/get?x-api-key=API_KEY"
```

`LB_DOMAIN_NAME` is the domain name you used for the load balancer and SSL certificate (`${IP}.nip.io` above).

The AssignMessage policy (for example `AM-auth`, deployed with a Google service account) sets an access token with the `cloud-platform` scope in the `Authorization` header of every request forwarded to the backend. The source describes this for "a backend service like Vertex AI". Add it only when `BACKEND_FQDN` is a Google service that needs the token and does not return or log request headers; the source's `httpbin.org` backend would receive the token and echo it back to every caller with an API key.

```xml
<Set>
    <Authentication>
    <HeaderName>Authorization</HeaderName>
    <GoogleAccessToken>
        <Scopes>
        <Scope>https://www.googleapis.com/auth/cloud-platform</Scope>
        </Scopes>
    </GoogleAccessToken>
    </Authentication>
</Set>
```

## Options / Props

### Prerequisites

| Item | Requirement |
|---|---|
| Google Cloud CLI | Installed; run `gcloud components update`. |
| Apigee instance | Version `1-15-0-apigee-2` or later; Subscription or Pay-as-you-go Apigee organization. |
| Network | A VPC and subnet enabled in the Apigee instance. |

### Required IAM roles (all on organization unless noted)

| Purpose | Role |
|---|---|
| Service accounts | Service Account Admin (`roles/iam.serviceAccountAdmin`) |
| Service extensions | Service Extensions Admin (`roles/networkservices.serviceExtensionsAdmin`) |
| NEGs | Compute Instance Admin (`roles/compute.instanceAdmin`) |
| Networking resources | Compute Network Admin (`roles/compute.networkAdmin`) |
| Backend services | Compute Load Balancer Admin (`roles/compute.loadBalancerAdmin`) |
| Apigee resources | Apigee Org Admin (`roles/apigee.admin`) |
| Traffic extensions (create / manage) | Apigee APIM Service Extension Admin (`roles/apigee.apimServiceExtensionAdmin`) |
| Traffic extensions (view) | Apigee APIM Service Extension Viewer (`roles/apigee.apimServiceExtensionViewer`) |
| Long-running operations | Apigee APIM Service Extension Service Agent (`roles/apigee.apimServiceExtensionServiceAgent`), on the service agent in the project |

### Traffic extension request fields

| Field | Description |
|---|---|
| `extensionProcessor` | Name of the proxy that processes extension traffic (Discovery: name of the proxy deployed in the Apigee X instance; required). |
| `lbForwardingRule` | Forwarding rule created earlier (required). |
| `network` | Network used (required). |
| `networkConfigs[].region`, `networkConfigs[].subnet` | Region and subnet (required list). |
| `extensions[].name` | Name of the extension (the proxy that processes extension traffic). |
| `extensions[].matchCondition` | CEL expression; see the CEL matcher language reference. |
| `extensions[].failOpen` | Boolean `true` or `false`: whether the traffic extension fails open or closed. |
| `extensions[].hostname` | Hostname (FQDN) of the environment group. |
| `extensions[].supportedEvents` | For example `REQUEST_HEADERS`, `RESPONSE_HEADERS`; the API enum also has `REQUEST_BODY`, `RESPONSE_BODY`, `REQUEST_TRAILERS`, `RESPONSE_TRAILERS`. |
| `updateMask` values | `networkConfigs` (Global Application Load Balancers only; delete and recreate for Regional), `extensions`, `extensionProcessor`. |

## Notes

- Adapted from the official docs: the source's `echo $TOKEN` after `export TOKEN=$(gcloud auth print-access-token)` is removed, because it prints a live access token to the terminal and its logs.
- Corrected from the official docs: `gcloud compute ssl-certificates create SSL_CERT_NAME --domains="nip.io"`. A certificate for `nip.io` does not cover the load balancer's host name; the source itself says the domain name "will look similar to `IP_ADDRESS.nip.io`", so the certificate is requested for `"${IP}.nip.io"`, using the `IP` variable that the source sets with `IP=$(gcloud compute addresses describe IP_ADDRESS --format="get(address)" --global)`.
- Adapted from the official docs: the source's NEG endpoint is `--add-endpoint=fqdn=httpbin.org,port=443`. With the AssignMessage `<GoogleAccessToken>` policy in the same quickstart, every request forwarded to `httpbin.org` (a third-party service) would carry an access token with the `cloud-platform` scope, and its `/get` response returns the request headers, including that token, to the caller. `BACKEND_FQDN` is a placeholder for a backend you control; the test requests' `/get` path is the `httpbin.org` path used by the source, so replace it with a path of your backend.
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee; Apigee Edge is documented separately. Pages in this category show the Console steps (creating the proxy, deploying, creating the API product with operations `GET /get` and `GET /TARGET_PROXY_NAME`, creating a developer and app) only in the source; they are omitted here.
- Environment name: 2 to 32 characters (lowercase letters, numbers, hyphens), begins with a letter, cannot end with a hyphen, and must be unique in the organization. Attaching the environment to the instance can take up to 10 minutes. The environment group hostname must be an FQDN and does not need to be resolvable. Review the limits (one environment per environment group, 50 proxies, one proxy type) in the overview page before creating them.
- After creation the `name`, `lbForwardingRule`, and `network` fields of the traffic extension cannot be changed; creation can take a few minutes. Deploy the AssignMessage proxy revision with a Google service account so that access tokens can be generated and injected.
- Omitted blocks: `gcloud config set project`, the `echo` check of the variables, the SSE-enabled proxy XML, the get-traffic-extension request and response, the `networkConfigs`, `extensionProcessor` and multi-attribute `PATCH` examples, and the sample responses. The response sample that shows a Google token in an `Authorization` header is left out because it contains a token value.
- Security: the source creates a public global load balancer (static IPv4 address, HTTPS on port 443) in front of its backend, and without the VerifyAPIKey policy any caller can reach it. `roles/apigee.admin`, the Compute `*.Admin` roles, and `roles/iam.serviceAccountAdmin` are listed on organization level. The API key is passed in a query parameter, which can appear in logs.
- Costly: the load balancer, static IP, and Private Service Connect incur charges. Try the steps in a disposable project first.
- Source inconsistency: the source's test call used `?key=API_KEY` while the VerifyAPIKey policy reads `request.queryparam.x-api-key`; corrected from the official docs: the original fragment `curl "https://LB_DOMAIN_NAME/get?key=API_KEY"` is now `?x-api-key=API_KEY`.
- Corrected from the official docs: the original had `"extensionProcessor": "TARGET_PROXY_NAME"` without a trailing comma, `"failOpen": NEW_FAIL_OPEN` without a trailing comma in the `extensions` PATCH example, `-X POST\` in the environment group attachment request, and `"region": "$REGION"` / `"subnet": "project/my-project/regions/$REGION/subnetworks/$SUBNET"` inside a single-quoted body.
- Corrected from the official docs: the test request was `curl "https://LB_DOMAIN_NAME/get?key=API_KEY"`, while the VerifyAPIKey policy in the same section reads `<APIKey ref="request.queryparam.x-api-key"/>`; the query parameter is written `x-api-key`.
- Suspected error left as written: the source's sample response shows an `extensions[].name` of the form `organizations/my-org/apis/my-api-proxy` while the request uses `TARGET_PROXY_NAME`; the stated regular expression for the IP address name (`(?:a-z?)`) is truncated in the source.
- Distance line: the load balancer resources are covered by `gcp-load-balancing` and `gcp-compute`; API products, VerifyAPIKey, AssignMessage policy references are covered by `gcp-apigee` pages elsewhere; Google authentication with Vertex AI is covered by `gcp-agent-platform`.
- Renamed: Vertex AI is now Agent Platform (Gemini Enterprise Agent Platform), covered by `gcp-agent-platform` (see `gcp-services-index`). The source names "a backend service like Vertex AI"; that name is kept here.
- Suspected error left as written: the environment-creation body sets "\"state\": \"ACTIVE\"" — the Apigee API Discovery document (`GoogleCloudApigeeV1Environment.state`) says "Output only. State of the environment. Values other than ACTIVE means the resource is not ready to use."
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-quickstart (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Not verified: `roles/apigee.apimServiceExtensionAdmin` and `roles/apigee.apimServiceExtensionViewer` are not in the IAM roles and permissions reference (https://docs.cloud.google.com/iam/docs/roles-permissions/apigee, retrieved 2026-11-14), which lists only `roles/apigee.apimServiceExtensionServiceAgent` with that prefix. Check `gcloud iam roles describe` before granting them.

## Related

- [extension-processor-overview.md](./extension-processor-overview.md)
