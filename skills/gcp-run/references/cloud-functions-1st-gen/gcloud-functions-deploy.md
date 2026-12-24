---
source: https://docs.cloud.google.com/run/docs/functions/comparison
---

# Deploy a function with gcloud functions deploy (Cloud Run functions)

Deploy a Cloud Run function (formerly Cloud Functions 2nd gen) from source with the `gcloud functions` command, for backward compatibility with the Cloud Functions v2 API. For the `gcloud run` path see https://docs.cloud.google.com/run/docs/quickstarts/functions/deploy-functions-gcloud.

## Signature / Usage

```sh
gcloud functions deploy YOUR_FUNCTION_NAME \
   --region=YOUR_REGION \
   --runtime=YOUR_RUNTIME \
   --source=YOUR_SOURCE_LOCATION \
   --entry-point=YOUR_CODE_ENTRYPOINT \
   TRIGGER_FLAGS...
```

If you pass neither `--gen2` nor `--no-gen2`, the command uses the `functions/gen2` configuration property; if that property is not set, it looks up the given function and uses its generation.

## Options / Props

| Flag | Description |
| --- | --- |
| `YOUR_FUNCTION_NAME` | Starts with a letter, followed by up to 62 letters, numbers, hyphens, or underscores; ends with a letter or number. The Cloud Run service name replaces underscores with hyphens and lowercases (`Function_1` becomes `function-1`) |
| `--region` | Region; see Cloud Run locations (https://docs.cloud.google.com/run/docs/locations) |
| `--runtime` | Runtime ID (https://docs.cloud.google.com/functions/docs/runtime-support) |
| `--source` | Location of the function source code |
| `--entry-point` | Function name or fully-qualified class name in your source |

A new function needs one of the triggers below (the reference also lists `--trigger-event` with `--trigger-resource`). If you do not specify a trigger when you update an existing function, it keeps its current trigger.

| Trigger flags | Trigger |
| --- | --- |
| `--trigger-http` | HTTP request (POST, PUT, GET, DELETE, or OPTIONS) to the function's endpoint |
| `--trigger-topic=TRIGGER_TOPIC` | Every message published to the Pub/Sub topic. Give only the topic ID, not `projects/PROJECT_ID/topics/TOPIC_ID` |
| `--trigger-bucket=TRIGGER_BUCKET` | Object created or overwritten in the Cloud Storage bucket |
| `--trigger-event-filters=[ATTRIBUTE=VALUE,...]` | Eventarc event matching the filters, which must include the `type` attribute; optionally add `--trigger-event-filters-path-pattern` |

## Notes

- Deploying users need `roles/cloudfunctions.developer` or a role that includes the same permissions.
- URLs: functions created with `gcloud functions` or the Cloud Functions v2 API get a `cloudfunctions.net` endpoint in addition to the `run.app` URL.
- Functions created with the v2 API can be managed by both the Cloud Run Admin API and the Cloud Functions v2 API; functions created with `gcloud run` or the Cloud Run Admin API cannot be managed with `gcloud functions` or the v2 API.
- Configuration limits (Cloud Run functions vs 1st gen) and trigger / retry differences between the two APIs: see the comparison guide in the `cloud-run-functions` category. Settings available when you deploy on Cloud Run: https://docs.cloud.google.com/run/docs/deploy-functions.
- Terraform examples: https://docs.cloud.google.com/functions/docs/tutorials/terraform and https://docs.cloud.google.com/functions/docs/tutorials/terraform-pubsub.
- The former source of this page, https://docs.cloud.google.com/functions/docs/deploy, now redirects to the comparison guide; statements not found on the pages listed below (deployment duration, traffic migration and behavior of the previous version after a deployment, identical behavior of the two URLs) were removed.
- Source: https://docs.cloud.google.com/run/docs/functions/comparison#v2-deploy (command and placeholders) (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/functions/deploy (`--gen2` and trigger flags) (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/functions/docs/managing (which API can manage a function) (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-1st-gen.md](./deploy-1st-gen.md)
- [concepts-overview.md](./concepts-overview.md)
- [runtime-support.md](./runtime-support.md)
