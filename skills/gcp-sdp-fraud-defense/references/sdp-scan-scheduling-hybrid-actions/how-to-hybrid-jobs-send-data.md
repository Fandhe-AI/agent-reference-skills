---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/how-to-hybrid-jobs
---

# Sending data to hybrid jobs and hybrid job triggers

How to send `hybridInspect` requests to a hybrid job or hybrid job trigger, require labels, and the Python sample that activates a hybrid job trigger and sends data to it. Creating the job or trigger is on [how-to-hybrid-jobs.md](./how-to-hybrid-jobs.md).

## Signature / Usage

### Send data (`hybridInspect`)

```text
POST https://dlp.googleapis.com/v2/projects/PROJECT_ID/locations/REGION/dlpJobs/JOB_ID:hybridInspect
```

```text
https://dlp.googleapis.com/v2/projects/PROJECT_ID/locations/REGION/jobTriggers/TRIGGER_NAME:hybridInspect
```

Request body (`item` holds the content, `findingDetails` the metadata):

```json
{
  "hybridItem": {
    "item": {
      "value": "My email is test@example.org"
    },
    "findingDetails": {
      "containerDetails": {
        "fullPath": "10.0.0.2:logs1:app1",
        "relativePath": "app1",
        "rootPath": "10.0.0.2:logs1",
        "type": "logging_sys",
        "version": "1.2"
      },
      "labels": {
        "env": "prod",
        "appointment-bookings-comments": ""
      }
    }
  }
}
```

### Require labels

Set `requiredFindingLabelKeys` when creating the job or trigger, then include each required label as a key in `labels` of every request (the value can be an empty string).

```text
"hybridOptions": {
  ...
  "requiredFindingLabelKeys": [
    "appointment-bookings-comments"
  ],
  "labels": {
    "env": "prod"
  },
  ...
}
```

### Python: create trigger data and send it

Adapted (not in the official docs): the polling loop gets a `timeout` parameter (default 300 seconds) and raises when the job is `FAILED` or `CANCELED` or no bytes are processed before the deadline.

```python
import time

import google.cloud.dlp


def inspect_data_to_hybrid_job_trigger(
    project: str,
    trigger_id: str,
    content_string: str,
    timeout: int = 300,
) -> None:
    """
    Uses the Data Loss Prevention API to inspect sensitive information
    using Hybrid jobs trigger that scans payloads of data sent from
    virtually any source and stores findings in Google Cloud.
    Args:
        project: The Google Cloud project id to use as a parent resource.
        trigger_id: The job trigger identifier for hybrid job trigger.
        content_string: The string to inspect.
        timeout: The number of seconds to wait for processed bytes.
    """

    # Instantiate a client.
    dlp = google.cloud.dlp_v2.DlpServiceClient()

    # Construct the `item` to inspect.
    item = {"value": content_string}

    # Construct the container details that contains metadata to be
    # associated with the content. For more details, please refer to
    # https://cloud.google.com/dlp/docs/reference/rest/v2/Container
    container_details = {
        "full_path": "10.0.0.2:logs1:app1",
        "relative_path": "app1",
        "root_path": "10.0.0.2:logs1",
        "type_": "logging_sys",
        "version": "1.2",
    }

    # Construct hybrid inspection configuration.
    hybrid_config = {
        "item": item,
        "finding_details": {
            "container_details": container_details,
            "labels": {
                "env": "prod",
                "appointment-bookings-comments": "",
            },
        },
    }

    # Convert the trigger id into a full resource id.
    trigger_id = f"projects/{project}/jobTriggers/{trigger_id}"

    # Activate the job trigger.
    dlp_job = dlp.activate_job_trigger(request={"name": trigger_id})

    # Call the API.
    dlp.hybrid_inspect_job_trigger(
        request={
            "name": trigger_id,
            "hybrid_item": hybrid_config,
        }
    )

    # Get inspection job details.
    job = dlp.get_dlp_job(request={"name": dlp_job.name})

    # Wait for dlp job to get finished.
    deadline = time.monotonic() + timeout
    while job.inspect_details.result.processed_bytes <= 0:
        if job.state in (
            google.cloud.dlp_v2.DlpJob.JobState.FAILED,
            google.cloud.dlp_v2.DlpJob.JobState.CANCELED,
        ):
            raise RuntimeError(f"Job {dlp_job.name} ended in state {job.state.name}")
        if time.monotonic() > deadline:
            raise TimeoutError(f"No processed bytes for {dlp_job.name} after {timeout}s")
        time.sleep(5)
        job = dlp.get_dlp_job(request={"name": dlp_job.name})

    # Print the results.
    print(f"Job name: {dlp_job.name}")
    if job.inspect_details.result.info_type_stats:
        for finding in job.inspect_details.result.info_type_stats:
            print(f"Info type: {finding.info_type.name}; Count: {finding.count}")
    else:
        print("No findings.")
```

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- `REGION` in the `hybridInspect` endpoint must be the same as the hybrid job's region. `JOB_ID` is the ID that you gave the hybrid job, prefixed with `i-`; `TRIGGER_NAME` is the name that you gave the hybrid job trigger.
- The endpoint for hybrid job triggers has no `POST` prefix in the source.
- A request that doesn't include a required label is rejected with an error like `"code": 400`, `"message": "Trigger required labels that were not included: [appointment-bookings-comments]"`, `"status": "INVALID_ARGUMENT"` (the full error JSON is omitted).
- The required-labels snippet is a fragment with `...` elisions, so it is shown as `text`.
- Corrected from the official docs: the source loop is `while job.inspect_details.result.processed_bytes <= 0:` with `time.sleep(5)` and no other exit, so it polls forever when nothing is processed (for example an empty string) or the job fails first. The sample here stops with `RuntimeError` on `FAILED` / `CANCELED` (the `DlpJob.state` values in Discovery `dlp.v2.json` `GooglePrivacyDlpV2DlpJob`; the `google.cloud.dlp_v2.DlpJob.JobState` spelling is from the source's Python samples on https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-storage, retrieved 2026-11-28) and with `TimeoutError` after `timeout` seconds. Use a disposable project; the sample sends real requests and creates a job.
- The source also shows C#, Go, Java, Node.js and PHP samples (omitted).
- Sample data (an email address) is the source's example data.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/how-to-hybrid-jobs (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [how-to-hybrid-jobs.md](./how-to-hybrid-jobs.md)
- [concepts-hybrid-jobs.md](./concepts-hybrid-jobs.md)
- [concepts-actions.md](./concepts-actions.md)
