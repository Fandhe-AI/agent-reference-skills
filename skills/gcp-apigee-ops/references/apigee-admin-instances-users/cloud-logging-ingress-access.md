---
source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/cloud-logging-ingress-access
---

# Cloud Logging ingress access logs

This page applies to Apigee, but not to Apigee hybrid. The feature is in Preview ("Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support). Apigee Subscription and Pay-as-you-go customers can enable Cloud Logging ingress access logs per instance to view logs from ingress gateways (such as an external Application Load Balancer or an Anthos gateway) when troubleshooting Apigee API calls.

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

`TOKEN` in the commands on this page is your OAuth 2.0 access token; set it with `TOKEN="$(gcloud auth print-access-token)"`, which stores the token without printing it.

### Enable (update an existing instance)

```bash
curl "https://apigee.googleapis.com/v1/organizations/ORG_NAME/instances/INSTANCE_NAME?updateMask=access_logging_config.enabled,access_logging_config.filter" \
    -X PATCH -H "Authorization: Bearer $TOKEN" \
    -H 'Accept: application/json' -H 'Content-Type: application/json' \
    -d '{
      "name": "INSTANCE_NAME",
      "accessLoggingConfig":
        {
          "enabled": "true",
          "filter": "status_code >= 0 && status_code < 600 "
        }
      }'
```

The `filter` above returns all logs; adjust it to filter by HTTP or other status codes. Logs for the instance should be available in your project within minutes.

### Disable

```bash
curl "https://apigee.googleapis.com/v1/organizations/ORG_NAME/instances/INSTANCE_NAME?updateMask=access_logging_config.enabled,access_logging_config.filter" \
    -X PATCH -H "Authorization: Bearer $TOKEN" \
    -H 'Accept: application/json' -H 'Content-Type: application/json' \
    -d '{
      "name": "INSTANCE_NAME",
      "accessLoggingConfig":
        {
            "enabled": "false"
        }
        }'
```

### View the logs

In **Logging > Logs Explorer**, use the log name `ingress_instance` (Log name select box) or enter `logName="projects/ORG_NAME/logs/apigee.googleapis.com/ingress_instance"` in the Query editor.

## Options / Props

| Item | Description |
|---|---|
| Role | Apigee Organization Admin (`roles/apigee.admin`) |
| Permissions | `apigee.instances.create`, `apigee.instances.update` |
| `accessLoggingConfig.enabled` | Turns the feature on or off for the instance. |
| `accessLoggingConfig.filter` | Status-code filter, format `status_code > XX && status code <= YY`, for example `status_code >= 500 && status_code < 504`. UI: `None (all HTTP responses)` or `Custom`. |
| Log name | `ingress_instance` |
| Query for connectivity problems | Filter for `ingress status_code 0`, which often indicates a network or connectivity issue preventing the client from receiving a server response. |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Cost: if the feature is enabled for one or more instances you are charged for logs shipped to your project (see Cloud Logging pricing). Disabling the feature turns off access to the `ingress_instance` logs in your project and stops billing.
- Enable it from the **Enable logging** toggle when you create or edit an instance in the UI; the source also shows the Console steps for checking and granting roles and for the Logs Explorer.
- Troubleshooting options named by the source: Cloud Logging query language, log-based metrics and log-based alerting policies, filtering by HTTP status codes in the query even if no filter was set at enable time.
- Distance: Cloud Logging, Logs Explorer and log-based metrics are covered by `gcp-observability`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/cloud-logging-ingress-access (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [instances.md](./instances.md)
