---
source: https://docs.cloud.google.com/migration-center/docs/service-perimeter
---

# Secure Migration Center with a VPC Service Controls service perimeter

VPC Service Controls reduces the risk of unauthorized copying or transfer of data from Google-managed services. You can configure a service perimeter around Migration Center resources and control the movement of data across the perimeter boundary. By default a perimeter prevents inbound data transfer from services outside it, so data import and discovery client collection from outside need inbound data transfer (ingress) rules.

## Signature / Usage

Create the perimeter by following the VPC Service Controls guide (https://docs.cloud.google.com/vpc-service-controls/docs/create-service-perimeters) and include the services listed under Options / Props.

### Enable data import

Specify the inbound data transfer rules with this syntax. Replace `SERVICE_ACCOUNT` with the per-product, per-project service account that uploads data to Migration Center, in the format `service-PROJECT_NUMBER@gcp-sa-migcenter.iam.gserviceaccount.com`, where `PROJECT_NUMBER` is the unique identifier of the project where you enabled the Migration Center API. Replace `PERIMETER_PROJECT_NUMBER` with the project number (not the project ID) of the project inside the perimeter that you upload the data to.

Adapted (not in the official docs): replaced the escaped quotes `\"*\"` with `"*"`; the backslashes are a Markdown-escape artifact in a YAML block. Moved `ingressTo` into the same list item as `ingressFrom`, because one IngressPolicy holds both stanzas. Removed the space after `serviceAccount:` (identities are strings of the form `serviceAccount:EMAIL`) and changed `projects/PROJECT_ID` to `projects/PERIMETER_PROJECT_NUMBER` (ingress resources take the project number).

```yaml
- ingressFrom:
    identities:
    - serviceAccount:SERVICE_ACCOUNT
    sources:
    - accessLevel: "*"
  ingressTo:
    operations:
    - serviceName: storage.googleapis.com
      methodSelectors:
      - method: google.storage.buckets.testIamPermissions
      - method: google.storage.objects.create
    resources:
    - projects/PERIMETER_PROJECT_NUMBER
```

### Enable data collection with the discovery client

Replace `SERVICE_ACCOUNT` with the email of the service account used to create the discovery client, and `PERIMETER_PROJECT_NUMBER` with the project number of the project inside the perimeter.

Adapted (not in the official docs): replaced the escaped quotes `\"*\"` with `"*"` in both places, same reason. Moved `ingressTo` into the same list item as `ingressFrom`, because one IngressPolicy holds both stanzas. Removed the space after `serviceAccount:` (identities are strings of the form `serviceAccount:EMAIL`) and changed `projects/PROJECT_ID` to `projects/PERIMETER_PROJECT_NUMBER` (ingress resources take the project number).

```yaml
- ingressFrom:
    identities:
    - serviceAccount:SERVICE_ACCOUNT
    sources:
    - accessLevel: "*"
  ingressTo:
    operations:
    - serviceName: storage.googleapis.com
      methodSelectors:
      - method: "*"
    resources:
    - projects/PERIMETER_PROJECT_NUMBER
```

This rule allows every Cloud Storage method (`method: "*"`) in the project to that service account, from any source (`accessLevel: "*"`). Create it in dry-run mode first and check which methods the discovery client calls; the data import rule above needs only `google.storage.buckets.testIamPermissions` and `google.storage.objects.create`, while the source does not list the methods the discovery client needs. Ingress rules and dry-run mode are in `gcp-security`.

## Options / Props

### Services to include in the perimeter

| Service | API |
|---|---|
| Migration Center API | `migrationcenter.googleapis.com` |
| Cloud Storage API | `storage.googleapis.com` |
| Resource Manager API | `cloudresourcemanager.googleapis.com` |
| Cloud Logging API | `logging.googleapis.com` |

## Notes

- Corrected from the official docs: the source writes the identity as `- serviceAccount: SERVICE_ACCOUNT` and the resource as `- projects/PROJECT_ID`, with `PROJECT_ID` described as "the ID of the project inside the perimeter". In YAML `serviceAccount: SERVICE_ACCOUNT` is a mapping, but the Access Context Manager API (`accesscontextmanager.googleapis.com` v1) defines `IngressFrom.identities` as a list of strings ("A list of identities that are allowed access through [IngressPolicy]."), written `serviceAccount:EMAIL` as in `gcp-security`, and `IngressTo.resources` as resources "in the form `projects/{project_number}`, `folders/{folder_id}`, and `organizations/{organization_id}`". The examples write `- serviceAccount:SERVICE_ACCOUNT` and `- projects/PERIMETER_PROJECT_NUMBER`.
- Source: https://docs.cloud.google.com/migration-center/docs/service-perimeter (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source writes `accessLevel: \"*\"` and `method: \"*\"` in these blocks. In YAML a plain (unquoted) scalar has no escape sequences, so `\"*\"` is read as the four characters `\"*\"` rather than the wildcard `*` that the VPC Service Controls ingress rules use (https://docs.cloud.google.com/vpc-service-controls/docs/ingress-egress-rules, `accessLevel: "*"` allows any network origin); the backslashes look like an HTML-to-Markdown escape artifact, so the examples write `"*"`.
- Both rules accept requests from any source (`accessLevel: "*"`) for the named service account; the second also allows every method (`method: "*"`) of `storage.googleapis.com` in the project, so it opens the project's Cloud Storage API to that account.
- Corrected from the official docs: the source writes `- ingressTo:` as a separate list item after `- ingressFrom:` in both blocks. The Access Context Manager API (`accesscontextmanager.googleapis.com` v1, `IngressPolicy`) says "IngressPolicies match requests based on `ingress_from` and `ingress_to` stanzas. For an ingress policy to match, both the `ingress_from` and `ingress_to` stanzas must be matched.", so the examples put both stanzas in one list item.
- You cannot use the `ANY_SERVICE_ACCOUNT` and `ANY_USER_ACCOUNT` identity types with signed URLs (https://docs.cloud.google.com/vpc-service-controls/docs/ingress-egress-rules#unsupported-features); see https://docs.cloud.google.com/vpc-service-controls/docs/use-access-levels.
- Ingress rules reference: https://docs.cloud.google.com/vpc-service-controls/docs/ingress-egress-rules#ingress-rules-reference. Project numbers: https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects.
- Distance: service perimeters and access levels in general are in `gcp-security`; IAM and service accounts are in `gcp-foundation`.

## Related

- [migration-center-overview.md](./migration-center-overview.md)
- [discovery-client-overview-and-setup.md](./discovery-client-overview-and-setup.md)
