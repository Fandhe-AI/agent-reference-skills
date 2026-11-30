---
source: https://docs.cloud.google.com/migration-center/docs/migration-center-overview
---

# Migration Center overview and getting started

Google Cloud Migration Center is a unified platform for the end-to-end move from on-premises or other cloud environments to Google Cloud: cloud spend estimation, asset discovery, assessment, migration planning and tooling for different migration scenarios. This page also covers the setup path: choosing how to get a project, activating Migration Center, consent for Google Cloud customer engineers, the Expert Request number, and an optional service perimeter.

## Signature / Usage

### Feature sets

- Estimate your cloud costs: a rapid cost estimate of future Google Cloud costs from the size and configuration of current resources (Preview).
- Discover your assets: inventory of servers and Microsoft SQL Server, MySQL and PostgreSQL databases, by automatic scanning or manual upload.
- Assess your infrastructure: total cost of ownership (TCO) reports, application and network dependencies, technical fit assessment with suggested Google Cloud products and costs.
- Plan your migration and Migrate: best practices, prescriptive recommendations, and tools for rehost, replatform and refactor strategies.

### Activate Migration Center

The first time you open Migration Center in a project in the Google Cloud console, you activate it (the source describes Console steps only):

1. Click **Enable APIs** if prompted.
2. Select the region where Migration Center stores and processes migration information. The region cannot be changed later.
3. Optionally enter an Expert Request number without the `ER-` prefix (or click **Skip**), accept or skip the default migration preferences, then click **Continue**.

A rapid, offline cost estimate can be generated from the **Estimate cost** page without activating Migration Center.

### Optional service perimeter

With VPC Service Controls you can configure service perimeters around Migration Center resources. The rule below is the data import ingress rule from the service perimeter guide (see [service-perimeter.md](./service-perimeter.md)). Replace `SERVICE_ACCOUNT` with the email of the Migration Center service account that uploads the data (`service-PROJECT_NUMBER@gcp-sa-migcenter.iam.gserviceaccount.com`) and `PERIMETER_PROJECT_NUMBER` with the project number of the project inside the perimeter.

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

## Options / Props

### Choose a path to a project

| Situation | Option |
|---|---|
| New to Google Cloud | Create a Google Cloud account and use the Free Trial and Free Tier; a cost estimate and an assessment cost nothing. |
| Partner assessment, no Google Cloud organization | Use the partner's organization (the partner creates a project), or ask the partner to request an Enterprise Trial (organization and project, no sign-up, no payment card, extra credits). |
| Existing organization | Use Migration Center at no extra cost in a new project. |
| Existing organization, customer engineer cannot be added because of organization policies | Request an Enterprise Trial. |

### Related access tasks

| Task | Where |
|---|---|
| Activate Migration Center | Permissions: <https://docs.cloud.google.com/migration-center/docs/roles-and-permissions#activate> |
| Approve Google Cloud customer engineer access | Console: **Configure Migration Center** > **Approve Google Cloud customer engineer access** > accept the terms (<https://cloud.google.com/terms/migration-center>), then grant permissions (<https://docs.cloud.google.com/migration-center/docs/roles-and-permissions#manage>) |
| Update the Expert Request number | **Configure Migration Center** > **I have an Expert Request number** > enter it without `ER-` > **Save** |
| Add users | Grant the permissions to manage resources; each user needs their own Google Account |

## Notes

- Corrected from the official docs: the source writes the identity as `- serviceAccount: SERVICE_ACCOUNT` and the resource as `- projects/PROJECT_ID`, with `PROJECT_ID` described as "the ID of the project inside the perimeter". In YAML `serviceAccount: SERVICE_ACCOUNT` is a mapping, but the Access Context Manager API (`accesscontextmanager.googleapis.com` v1) defines `IngressFrom.identities` as a list of strings ("A list of identities that are allowed access through [IngressPolicy]."), written `serviceAccount:EMAIL` as in `gcp-security`, and `IngressTo.resources` as resources "in the form `projects/{project_number}`, `folders/{folder_id}`, and `organizations/{organization_id}`". The examples write `- serviceAccount:SERVICE_ACCOUNT` and `- projects/PERIMETER_PROJECT_NUMBER`.
- Corrected from the official docs: "You can also take advantage of a connected StratoZone account to perform additional assessments at no extra cost." (option for an existing organization) — https://docs.cloud.google.com/migration-center/docs/get-started-with-migration-center. StratoZone was shut down on September 30, 2024 (see the Deprecated note), so the table leaves that clause out.
- Source: https://docs.cloud.google.com/migration-center/docs/migration-center-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/get-started-with-migration-center (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/migration-center/docs/service-perimeter
- Corrected from the official docs: the source writes `accessLevel: \"*\"`. In YAML a plain (unquoted) scalar has no escape sequences, so `\"*\"` is read as the four characters `\"*\"` rather than the wildcard `*` that the VPC Service Controls ingress rules use (https://docs.cloud.google.com/vpc-service-controls/docs/ingress-egress-rules, `accessLevel: "*"` allows any network origin); the backslashes look like an HTML-to-Markdown escape artifact, so the examples write `"*"`.
- The ingress rule accepts requests from any source (`accessLevel: "*"`) for the named service account.
- Corrected from the official docs: the source writes `- ingressTo:` as a separate list item after `- ingressFrom:`. The Access Context Manager API (`accesscontextmanager.googleapis.com` v1, `IngressPolicy`) says "IngressPolicies match requests based on `ingress_from` and `ingress_to` stanzas. For an ingress policy to match, both the `ingress_from` and `ingress_to` stanzas must be matched.", so the example puts both stanzas in one list item.
- Enterprise Trial: the source adds "**Note:** Google Cloud customer engineers have administrator access to the Enterprise Trial organization. To use an Enterprise Trial, you need to accept the terms and conditions." (https://docs.cloud.google.com/migration-center/docs/get-started-with-migration-center).
- Deprecated: "| Migration Center discovery client v5 (End of sale) | **July 30, 2024** | **June 30, 2025** | Migration Center discovery client v5 reached end of sale on July 30, 2024, and was shut down on June 30, 2025. |" (https://docs.cloud.google.com/migration-center/docs/deprecations.md.txt, retrieved 2026-11-30). This concerns the discovery client v5 only; Migration Center itself continues.
- Deprecated: "StratoZone reached end of sale on July 30, 2024, and was shut down on September 30, 2024." (https://docs.cloud.google.com/migration-center/docs/deprecations/stratozone-deprecation.md.txt, retrieved 2026-11-30). The Migration Center release notes (https://docs.cloud.google.com/migration-center/docs/release-notes.md.txt) say "StratoZone was shut down on September 30, 2024, and is no longer available."
- The source also shows a video, a decision diagram and Console click-paths for consent and the Expert Request number.
- Distance: IAM in general is in `gcp-foundation`; VPC Service Controls in `gcp-security`.

## Related

- [discovery-and-assessment.md](./discovery-and-assessment.md)
- [service-perimeter.md](./service-perimeter.md)
