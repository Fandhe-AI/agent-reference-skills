---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/sensitive-data-protection-overview
---

# Sensitive Data Protection Overview

Sensitive Data Protection (formerly Cloud Data Loss Prevention / Cloud DLP; the API stays `dlp.googleapis.com`) helps you discover, classify, and de-identify sensitive data inside and outside Google Cloud. Its services are sensitive data discovery (data profiles), inspection (inspection jobs, hybrid jobs, `content.inspect`), de-identification, and risk analysis; the Cloud Data Loss Prevention API (DLP API) lets you use them programmatically.

## Signature / Usage

### Inspect a string synchronously with `content.inspect` (Python)

To authenticate to Sensitive Data Protection, set up Application Default Credentials. The `content.inspect` method sends data directly to the DLP API and the response contains the inspection findings; the findings are not stored in Google Cloud.

```python
import google.cloud.dlp


def inspect_phone_number(
    project: str,
    content_string: str,
) -> None:
    """Uses the Data Loss Prevention API to analyze strings for protected data.
    Args:
        project: The Google Cloud project id to use as a parent resource.
        content_string: The string to inspect phone number from.
    """

    # Instantiate a client.
    dlp = google.cloud.dlp_v2.DlpServiceClient()

    # Prepare info_types by converting the list of strings into a list of
    # dictionaries (protos are also accepted).
    info_types = [{"name": "PHONE_NUMBER"}]

    # Construct the configuration dictionary.
    inspect_config = {
        "info_types": info_types,
        "include_quote": True,
    }

    # Construct the `item`.
    item = {"value": content_string}

    # Convert the project id into a full resource id.
    parent = f"projects/{project}"

    # Call the API.
    response = dlp.inspect_content(
        request={"parent": parent, "inspect_config": inspect_config, "item": item}
    )

    # Print out the results.
    if response.result.findings:
        for finding in response.result.findings:
            print(f"Quote: {finding.quote}")
            print(f"Info type: {finding.info_type.name}")
            print(f"Likelihood: {finding.likelihood}")
    else:
        print("No findings.")

```

## Notes

- Services: the discovery service generates data profiles (metrics and metadata about your data assets) across an organization, folder, or project; you use a scan configuration to specify the resource to scan, the infoTypes to look for, the profiling frequency, and the actions to take when profiling is complete. The inspection service performs a deep scan of an individual resource and reports every instance of data that matches the infoType you specify (for example, how many credit card numbers are in a Cloud Storage bucket and the exact location of each instance). The de-identification service obfuscates instances of sensitive data with transformation methods including masking, redaction, bucketing, date shifting, and tokenization. The risk analysis service analyzes structured BigQuery data to identify and visualize the risk that sensitive information will be revealed (re-identified); use it before de-identification to help determine a strategy, or after de-identification to monitor for any changes or outliers. You perform risk analysis by creating a risk analysis job.
- Ways to inspect: create an inspection or hybrid job through the Google Cloud console or the DLP API (results are stored in Google Cloud; you can specify actions to take when the job is complete, for example saving the findings to a BigQuery table or sending a Pub/Sub notification), or send a `content.inspect` request (the response contains the findings; use it if you require a synchronous operation or don't want to store the findings in Google Cloud). Inspection jobs have built-in support for a BigQuery table, a Cloud Storage bucket or folder, and a Datastore kind; a hybrid job scans payloads of data sent from any source and stores the findings in Google Cloud.
- Ways to de-identify: create a de-identified copy of Cloud Storage data using an inspection job, or send a `content.deidentify` request to the DLP API.
- DLP API operation styles: to asynchronously inspect or analyze data at rest, create a `DlpJob` (the equivalent of creating an inspection job, hybrid job, or risk analysis job through the Google Cloud console; its results are stored in Google Cloud). To inspect, de-identify, or re-identify data synchronously, use the inline `content` methods; to de-identify data in images, use the `image.redact` method. The results of `content` methods and `image.redact` aren't stored in Google Cloud.
- Common use cases: discover shadow data across enterprise cloud repositories (BigQuery, Cloud SQL, Cloud Storage); prevent sensitive data exposure in real-time applications (streaming API payloads, user forms, LLM prompt inputs); de-identify analytical datasets while preserving utility (pseudonymization, date shifting, bucketing); automate compliance auditing and regulatory reporting (PHI and financial records under GDPR, HIPAA, and PCI DSS); stream security findings into incident response pipelines (Pub/Sub and Security Command Center).
- Data profiling suits scanning large amounts of data at a high level; for the exact location of every instance, also run an inspection. For unstructured data such as user-provided comments, or a single resource such as one BigQuery table, use inspection. For automated scans of multiple resources across projects, folders, or the organization, use discovery.
- Source inconsistency: the overview links its `content.deidentify` reference to `https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.content/inspect`; the REST page for the method is `https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.content/deidentify` (the URL that the method types page uses).
- REST references: `https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.content/inspect`, `https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.dlpJobs`, `https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.image/redact`.
- Pricing is not copied; see https://docs.cloud.google.com/sensitive-data-protection/pricing.
- Distance lines: BigQuery is covered by `gcp-bigquery`, Cloud Storage by `gcp-storage`, Pub/Sub by `gcp-messaging-workflows`, and Security Command Center by `gcp-security-compliance`; this page only describes how Sensitive Data Protection connects to them.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/sensitive-data-protection-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-infotypes

## Related

- [concepts-method-types.md](./concepts-method-types.md)
- [concepts-infotypes.md](./concepts-infotypes.md)
- [likelihood.md](./likelihood.md)
- [data-profiles.md](../sdp-discovery-profiles/data-profiles.md)
- [concepts-risk-analysis.md](../sdp-risk-analysis-access/concepts-risk-analysis.md)
