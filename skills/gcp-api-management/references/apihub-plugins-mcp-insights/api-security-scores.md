---
source: https://docs.cloud.google.com/apigee/docs/apihub/view-api-security-scores
---

# View API Security Scores

This page applies to **Apigee** and **Apigee hybrid**. It describes the risk assessment available for each API resource in API hub: you can drill down into the security scores of one API across all of its deployments, understand its specific risks and see actionable recommendations. The assessment data is aggregated using Apigee Advanced API Security for multi-gateway projects.

## Signature / Usage

### View security scores (REST)

Make a `POST` request to the Apigee API method `securityAssessmentResults:batchCompute` to get the scores of each deployment of an API.

Adapted (not in the official docs): added the missing `\` line continuations so the shell runs one `curl` command, and the host `apihub.googleapis.com` is replaced with `apigee.googleapis.com`, where the method is defined.

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://apigee.googleapis.com/v1/organizations/APIGEE_ORG/securityAssessmentResults:batchCompute" \
-X POST -H "Content-Type: application/json" -d '
{
  "profile": "PROFILE_ID",
  "api_hub_apis": {
    "apis": ["API_HUB_API_NAME"]
  },
  "include": {"resources": [{"type": "API_HUB_DEPLOYMENT", "name": "DEPLOYMENT_ID"}]}
}'
```

### View in the Console

Go to **API hub > APIs**, click the API, open the **Security** tab and choose a **Security profile** to filter the scores. The **Security scores** tab shows the assessment details and recommendations. To view recommendations, click the count under the **Recommendations** column; optionally click **Edit proxy** to fix the deployment.

## Options / Props

### Placeholders

| Name | Description |
|---|---|
| `APIGEE_ORG` | Name of the Apigee organization provisioned in your Google Cloud project. |
| `PROFILE_ID` | The name of the security profile. |
| `API_HUB_API_NAME` | The name of the API registered in API hub. The Apigee Discovery document describes `apis` as "The array of API Hub API IDs. Format: `projects/{project}/locations/{location}/apis/{api}`". |
| `DEPLOYMENT_ID` | The UUID of the API deployment. |

### Deployments by severity

The severity of a deployment is a direct mapping of its score range against the selected security profile. For example, a calculated score of 45% falls into the 0% - 50% range, so its severity is High.

| Severity | Score range | Meaning |
|---|---|---|
| **High** | 0% - 50% | Significant configuration issues or severe risk. |
| **Medium** | 51% - 90% | Moderate compliance with the profile. |
| **Low** | 91% - 99% | Near full compliance with the profile. |
| **Minimal** | 100% | Full compliance with the profile. |

### API deployments card

| Assessment | Description |
|---|---|
| **Deployment** | The specific API proxy name being assessed. |
| **Gateway type** | The type of gateway hosting the deployment (for example, `Apigee X`). |
| **Gateway name** | The instance name or ID of the gateway hosting the deployment (for example, `instance_name`). |
| **Severity** | The risk level of the deployment. |
| **Score** | The compliance percentage of the deployment against the selected security profile. |
| **Failed assessment by weight** | Number of failed assessment checks grouped by significance. **Major** failures carry approximately 15 points, **Moderate** approximately 5 points and **Minor** approximately 1 point towards the weighted score. |
| **Recommendations** | The count of actionable steps needed to fix identified security vulnerabilities and improve the score. |

### Key terms

| Term | Description |
|---|---|
| Gateway | A specific API hub plugin instance, combining the plugin type and instance name (for example, `Apigee X - instance_name`). |
| Gateway type | The type of API hub plugin (for example, `Apigee X`). |
| Gateway name | The instance name or ID of the API hub plugin; for Apigee gateways it corresponds to the Apigee organization name. |
| Deployment | A specific API proxy deployment. A single API proxy can have multiple deployments (using the same name); API hub creates a new deployment for each new API version. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/view-api-security-scores (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Before you begin: enable and configure the Apigee Advanced API Security add-on for your API hub instance, and grant the required IAM roles and permissions to your principal account (see the multi-gateway Advanced API Security pages in API hub documentation).
- The weight points assigned to each failure may vary based on the number of assessment checks in your security profile.
- The **Edit proxy** button is only available for Apigee X and Apigee hybrid deployments; for Apigee Edge Public Cloud, edit the deployment in the Apigee Edge Management Console (Apigee Edge documentation).
- Corrected from the official docs: the source sends the request to `https://apihub.googleapis.com/v1/organizations/APIGEE_ORG/securityAssessmentResults:batchCompute`. The apihub Discovery document has no such method; the Apigee API Discovery document defines `apigee.organizations.securityAssessmentResults.batchCompute` with root URL `https://apigee.googleapis.com/` and path `v1/organizations/{organizationsId}/securityAssessmentResults:batchCompute` (POST), so the example uses that host. The request body fields (`profile`, `apiHubApis.apis`, `include.resources[].type` with `API_HUB_DEPLOYMENT`) are in its `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequest`; the source's snake_case `api_hub_apis` is kept.
- Corrected from the official docs: the block was written as `curl -H "Authorization: ..."` / `"https://..."` / `-X POST -H "Content-Type: application/json" -d '` on separate lines without `\`.
- The source also shows the Console steps and a screenshot of the security scores.
- Distance: Advanced API Security profiles and the Apigee API are covered by `gcp-apigee`.

## Related

- [api-insights.md](./api-insights.md)
- [google-cloud-plugins.md](./google-cloud-plugins.md)
