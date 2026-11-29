---
source: https://docs.cloud.google.com/talent-solution/job-search/docs/before-you-begin
---

# Before You Begin (Enable Cloud Talent Solution)

Steps to enable the Cloud Talent Solution (CTS) API on a Google Cloud project: billing, the Data Logging Terms and Conditions, one or more service accounts with a credential key, then the authentication environment variable.

## Signature / Usage

### Set the authentication environment variable

Point the `GOOGLE_APPLICATION_CREDENTIALS` environment variable at the downloaded credential file:

```bash
export GOOGLE_APPLICATION_CREDENTIALS=PATH_TO_KEY_FILE
```

## Notes

- Console set-up steps from the source: select or create a Google Cloud project; link a billing account (or make sure billing is enabled for an existing project); enable the Cloud Talent Solution API (Talent Solution > Overview in the console; the **TRY THIS API** option lets you try the API without linking it to your project, see the Job Search API Explorer); accept the Data Logging Terms and Conditions; connect existing service accounts or create one and assign it a Cloud Talent Solution role; create a JSON or P12 private key for the service account; point `GOOGLE_APPLICATION_CREDENTIALS` at that file.
- You must enable billing, but you are not charged unless you exceed the free quota of 1-10,000 API calls per month (see the pricing page).
- If you do not accept the data logging terms, you can only use deletion API requests.
- The source downloads a JSON or P12 service account key file and says to store it in a specific location and note the file path; a private key is required for the authentication process. Service accounts and Application Default Credentials in general are covered by `gcp-foundation`.
- Roles available for the service account are listed on the IAM page ([iam.md](./iam.md)).
- The source's console click-paths and screenshots are condensed into the steps above.
- Snippet taken from https://docs.cloud.google.com/vision/product-search/docs/auth (replace `PATH_TO_KEY_FILE` with the path to your JSON service account file; `GOOGLE_APPLICATION_CREDENTIALS` is written as-is)
- Source: https://docs.cloud.google.com/talent-solution/job-search/docs/before-you-begin (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [iam.md](./iam.md)
- [basics.md](./basics.md)
