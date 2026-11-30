---
source: https://docs.cloud.google.com/apigee/docs/apihub/vpc-service-control
---

# VPC Service Controls for API hub

API hub integrates with VPC Service Controls so that a service perimeter can constrain ingress and egress traffic around API hub resources. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### Verify a service perimeter

Adapted (not in the official docs): the stray period after `PERIMETER_NAME` (written `PERIMETER_NAME. `) is removed.

```bash
gcloud access-context-manager perimeters describe PERIMETER_NAME
```

## Options / Props

### Benefits of a perimeter

| Benefit | Description |
|---|---|
| Limit unauthorised access | Control which Google Cloud services and VPC networks can access API hub resources. |
| Prevent data exfiltration | Mitigate unauthorized download or export of API definitions, metadata and other data stored in API hub. |
| Meet compliance requirements | Enforce strict access controls. |

### Configuration steps

| Step | Detail |
|---|---|
| 1 | Create an access policy for API hub. |
| 2 | Create a service perimeter that includes the API hub service `apihub.googleapis.com`. |

### Limitations

| Limitation |
|---|
| All Apigee runtime projects associated with an API hub instance must reside within the same VPC Service Controls service perimeter as the API hub host project. |

## Notes

- Corrected from the official docs: the source writes `gcloud access-context-manager perimeters describe PERIMETER_NAME. ` with a trailing period and space.
- Configure the perimeter with the Google Cloud console, the `gcloud` tool, or the Access Context Manager APIs. Prerequisites: read about service perimeters and VPC network management in perimeters, and hold the IAM roles needed to configure perimeters. VPC Service Controls belongs to `gcp-security`.
- Optionally configure VPC Service Controls before provisioning API hub (see `provision-cli.md`).
- Source: https://docs.cloud.google.com/apigee/docs/apihub/vpc-service-control (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [provision-cli.md](./provision-cli.md)
- [manage-project-associations.md](./manage-project-associations.md)
