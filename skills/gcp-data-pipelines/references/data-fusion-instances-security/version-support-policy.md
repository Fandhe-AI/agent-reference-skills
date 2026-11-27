---
source: https://docs.cloud.google.com/data-fusion/docs/version-support-policy
---

# Cloud Data Fusion version support policy

A major or minor version of the Cloud Data Fusion environment is supported for a specific period after release. After that period, instances that continue to use the version are no longer supported: existing instances continue to work, but no new instances can be created, no additional fixes are made, and Cloud Customer Care recommends upgrading to the latest version.

## Signature / Usage

Upgrade to a supported version (command taken from the upgrade guide):

```bash
gcloud beta data-fusion instances update INSTANCE_ID \
  --project=PROJECT_ID \
  --location=LOCATION_NAME \
  --version=AVAILABLE_INSTANCE_VERSION
```

### Support definition

- 0-18 months after a major or minor version of the Cloud Data Fusion environment is released: instances running the version are supported.
- Beyond 18 months after a major or minor version is released: instances running the version are unsupported and need to be updated to regain support.

## Options / Props

### Support timelines

| Cloud Data Fusion minor version | GA release date | Last day of support |
|---|---|---|
| 6.11.1 | August 27, 2025 | February 28, 2027 |
| 6.10 | May 21, 2024 | March 31, 2026 |
| 6.9 | September 7, 2023 | March 31, 2025 |
| 6.8 | February 28, 2023 | August 31, 2024 |
| 6.7 | August 15, 2022 | February 29, 2024 |
| 6.6 | April 1, 2022 | October 31, 2023 |
| 6.5 | November 5, 2021 | May 31, 2023 |
| 6.4 | May 27, 2021 | November 30, 2022 |
| 6.3 (*) | January 21, 2021 | July 31, 2022 |
| 6.2 (*) | September 30, 2020 | March 31, 2022 |
| 6.1 (*) | December 10, 2019 | June 30, 2021 |

## Notes

- Versions are not supported after the dates in the table. (*) Versions 6.1 through 6.3 use an unsupported version of Managed Service for Apache Spark.
- No emergency bug fixes or security fixes are provided for unsupported versions.
- Managed Service for Apache Spark is the name used in the source for what was formerly called Dataproc.
- The upgrade command is from the upgrade guide; `data-fusion` is available only in the beta track of gcloud 593.0.0.
- Source: https://docs.cloud.google.com/data-fusion/docs/version-support-policy (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/data-fusion/docs/how-to/upgrading

## Related

- [versioning.md](./versioning.md)
- [upgrading.md](./upgrading.md)
