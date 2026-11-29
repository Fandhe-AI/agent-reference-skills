---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/vpc-service-controls
---

# VPC Service Controls

VPC Service Controls can mitigate the risk of data exfiltration from Dialogflow. A service perimeter protects the resources and data you specify; when Dialogflow is protected, agent data and detect intent requests and responses cannot leave the perimeter.

## Signature / Usage

When you create a service perimeter, include Dialogflow (`dialogflow.googleapis.com`) as a protected service, and add any services you want to restrict (for example `storage.googleapis.com`, `bigquery.googleapis.com`) under the **Restricted services** pane. A perimeter is a virtual security boundary: services inside communicate freely, while access to or from external resources is blocked.

Webhooks can connect to services integrated with Service Directory private network access. For that setup, the webhook page requires the **Dialogflow CX Service Agent** service account with the following address to exist for your agent project (replace `PROJECT_NUMBER` with your agent project number):

```text
service-PROJECT_NUMBER@gcp-sa-dialogflow.iam.gserviceaccount.com
```

## Notes

- Limitation: integrations let third-party applications directly connect to agents regardless of whether the agent is within a service perimeter.
- Limitation: webhooks can directly connect to a Cloud Function or Cloud Run endpoint within the same service perimeter as the agent, and to services integrated with Service Directory private network access. Any other type of webhook service is not supported and is blocked.
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/webhook#sd
- Distance line: perimeter creation and VPC Service Controls in general belong to `gcp-security`.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/vpc-service-controls (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/webhook (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [mtls.md](./mtls.md)
- [cmek.md](./cmek.md)
