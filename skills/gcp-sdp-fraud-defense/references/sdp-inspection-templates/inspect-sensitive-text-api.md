---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/inspect-sensitive-text-api
---

# Inspect Sensitive Text with the DLP API (JSON Quickstart)

Scan a sample string for sensitive information by sending a JSON request to the `projects.content.inspect` REST method of the Cloud Data Loss Prevention API (DLP API) of Sensitive Data Protection. The request body is saved to a file named `inspect-request.json` and sent with `curl`.

## Signature / Usage

### Request

Replace `PROJECT_ID` with your Google Cloud project ID. Project IDs are alphanumeric strings, like `my-project`.

```text
POST https://dlp.googleapis.com/v2/projects/PROJECT_ID/content:inspect
```

Request JSON body:

```json
{
  "item": {
    "value": "My phone number is (800) 555-0123."
  },
  "inspectConfig": {
    "infoTypes": [
      {
        "name": "PHONE_NUMBER"
      },
      {
        "name": "US_TOLLFREE_PHONE_NUMBER"
      }
    ],
    "minLikelihood": "POSSIBLE",
    "limits": {
      "maxFindingsPerItem": 0
    },
    "includeQuote": true
  }
}
```

### Send the request with curl (Linux, macOS, or Cloud Shell)

Save the request body in a file named `inspect-request.json`, and execute the following command:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @inspect-request.json \
     "https://dlp.googleapis.com/v2/projects/PROJECT_ID/content:inspect"
```

### Response

```json
{
  "result": {
    "findings": [
      {
        "quote": "(800) 555-0123",
        "infoType": {
          "name": "US_TOLLFREE_PHONE_NUMBER"
        },
        "likelihood": "LIKELY",
        "location": {
          "byteRange": {
            "start": "19",
            "end": "33"
          },
          "codepointRange": {
            "start": "19",
            "end": "33"
          }
        },
        "createTime": "2022-09-23T01:53:05.303Z",
        "findingId": "2022-09-23T01:53:05.306348Z5328915744504121862"
      }
    ]
  }
}
```

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API is still `dlp.googleapis.com`.
- The source also shows a PowerShell (Windows) variant of the request, the project cleanup (`gcloud projects delete PROJECT_ID`, which deletes everything in the project; try it in a disposable project only) and `gcloud auth revoke`; these are not repeated here.
- The source states that the `curl` command assumes you have logged in to the `gcloud` CLI with your user account (`gcloud init` or `gcloud auth login`) or are using Cloud Shell.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/inspect-sensitive-text-api (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [inspecting-text.md](./inspecting-text.md)
- [inspecting-structured-text.md](./inspecting-structured-text.md)
- [concepts-templates.md](./concepts-templates.md)
