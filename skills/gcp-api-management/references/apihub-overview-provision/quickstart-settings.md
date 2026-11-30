---
source: https://docs.cloud.google.com/apigee/docs/apihub/quickstart-settings
---

# Quickstart: create and edit attributes

System attributes are predefined by API hub for each resource type and their default values can be edited; user-defined attributes are name/value pairs you define. Set them up before registering APIs so entities are metadata-rich and searchable. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### List attributes

```bash
gcloud apihub attributes list --project=my-project \
    --location=us-central1
```

## Options / Props

### User-defined attribute form

| Field | Value |
|---|---|
| Name | Name of the attribute, for example Latency. |
| Description | Brief description. |
| Maximum allowed values | Number of elements the attribute can hold: minimum one, maximum 20. |
| Resource type | Version, Spec, Operation, Deployment and Dependency. |
| Data type | `String`, `Enum` or `JSON`. `Enum` needs at least one allowed value; `JSON` needs a valid JSON value. |

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apihub/attributes/list (gcloud 593.0.0 help)
- The quickstart is Console based: edit system attributes in **API hub > Settings > System attributes** (for example add an allowed value to **Lifecycle**), then create attributes under **User Defined Attributes**. API hub must be provisioned first. The source also shows the Console steps and continues with creating an Eventarc trigger.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/quickstart-settings (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [register-api.md](./register-api.md)
- [api-hub-resource-concepts.md](./api-hub-resource-concepts.md)
