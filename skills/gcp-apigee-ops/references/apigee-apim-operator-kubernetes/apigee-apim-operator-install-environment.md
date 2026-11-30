---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-install
---

# Create an Apigee environment for the Apigee Operator for Kubernetes

Last part of the install page (applies to Apigee, but not to Apigee hybrid): if the operator was installed with `generateEnv=FALSE`, create and attach an Apigee environment yourself with the Apigee REST API. With `generateEnv=TRUE` the operator creates the environment when the APIM Extension policy is created and applied; its name has the prefix `apim-enabled-dep-env`.

## Signature / Usage

`APIGEE_ORG` is the organization name exported in apigee-apim-operator-install.md.

### Create the environment

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export TOKEN="$(gcloud auth print-access-token)"
```

For Subscription 2021 and 2024 organizations:

```bash
curl -i -X POST "https://apigee.googleapis.com/v1/organizations/$APIGEE_ORG/environments" -H \
  "Authorization: Bearer $TOKEN" -H "Content-Type:application/json" \
    -d '{
      "name": "ENV_NAME",
      "displayName": "ENV_NAME",
      "state": "ACTIVE",
      "deploymentType": "PROXY",
      "apiProxyType": "PROGRAMMABLE",
      "properties": {
        "property": [
          {
            "name": "apigee-service-extension-enabled",
            "value": "true"
          }
        ]
      }
  }'
```

For Pay-as-you-go organizations:

```bash
curl -i -X POST -H "Authorization: Bearer $TOKEN"  "https://apigee.googleapis.com/v1/organizations/$APIGEE_ORG/environments" -H "Content-Type:application/json" -d '{
  "name": "ENV_NAME",
  "displayName": "ENV_NAME",
  "state": "ACTIVE",
  "deploymentType": "PROXY",
  "apiProxyType": "PROGRAMMABLE",
  "type" : "COMPREHENSIVE",
  "properties": {
    "property": [
      {
        "name": "apigee-service-extension-enabled",
        "value": "true"
      }
    ]
  }
}'
```

Check that the environment was created:

```bash
curl -i -H "Authorization: Bearer $TOKEN" \
  "https://apigee.googleapis.com/v1/organizations/$APIGEE_ORG/environments"
```

### Attach the environment to the instance

```bash
curl -i -X POST -H "Authorization: Bearer $TOKEN" \
  "https://apigee.googleapis.com/v1/organizations/$APIGEE_ORG/instances/INSTANCE_NAME/attachments" \
  -H "Content-Type:application/json" -d '{"environment": "ENV_NAME"}'
```

Check the attachment operation:

```bash
curl -X GET -H "Authorization: Bearer $TOKEN" \
  "https://apigee.googleapis.com/v1/organizations/$APIGEE_ORG/operations/OPERATION_ID"
```

## Options / Props

| Placeholder | Meaning |
|-------------|---------|
| `ENV_NAME` | Name of the environment to create |
| `INSTANCE_NAME` | Name of your Apigee instance |
| `OPERATION_ID` | ID of the environment attachment operation |

| Environment body field | Value used |
|------------------------|------------|
| `deploymentType` | `PROXY` |
| `apiProxyType` | `PROGRAMMABLE` |
| `type` | `COMPREHENSIVE` (Pay-as-you-go example only) |
| property `apigee-service-extension-enabled` | `true` |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- The environment created here, or by the operator, is an Intermediate or Comprehensive environment, to support Extensible proxies. The feature cannot be used with Base environments.
- Source inconsistency: this page names the generated environment prefix `apim-enabled-dep-env`; the security and quota page says it begins with `apigee-ext-proc-enabled-env`.
- Both create bodies send `"state": "ACTIVE"` as the source writes them; the Apigee v1 Discovery document marks `GoogleCloudApigeeV1Environment.state` as read-only: "Output only. State of the environment. Values other than ACTIVE means the resource is not ready to use."
- Apigee REST fields: see the Apigee REST reference for `organizations.environments.create` (`gcp-apigee` machine-generated pages).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-install (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [apigee-apim-operator-install.md](./apigee-apim-operator-install.md)
- [apigee-apim-operator-security-quota.md](./apigee-apim-operator-security-quota.md)
