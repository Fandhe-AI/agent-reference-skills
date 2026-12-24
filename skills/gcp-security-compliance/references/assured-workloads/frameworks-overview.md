---
source: https://docs.cloud.google.com/assured-workloads/docs/frameworks-overview
---

# Overview of Assured Workloads frameworks

Frameworks for Assured Workloads provide cloud controls for data residency, access and personnel, similar to those in Assured Workloads folders, and are built from software-defined controls that assess support for multiple compliance programs within a folder or project.

## Signature / Usage

### Create a V2 workload with a compliance framework

The page has no code block. In the gcloud help, `gcloud assured workloads create --version=v2` takes a compliance framework (`--framework`) and cloud control configurations. This help example creates an environment in organization `123` and `us-central1` that onboards the existing project `projects/456` with the compliance framework `fedramp-moderate` and a control configuration from `controls.yaml`.

```bash
gcloud assured workloads create my-workload --organization=123 \
    --location=us-central1 --description="My Workload" \
    --target-project=projects/456 --framework=fedramp-moderate \
    --cloud-control-configs-from-file=controls.yaml --version=v2
```

## Options / Props

### Components

| Component | Description |
|---|---|
| Rule | A technical item within a cloud control that lets you meet a compliance, security or privacy requirement. Rules can be organization policies, IAM policies, cloud settings, and detection logic based on Common Expression Language (CEL). |
| Cloud control | A set of rules and associated metadata (remediation instructions, finding severity) that defines the security or compliance intent for a folder or project. A library of built-in cloud controls is included and you can create your own. Some cloud controls need extra information, for example the permitted regions for a control that checks where workloads run. |
| Framework | A collection of cloud controls and regulatory controls that represent security best practices or industry-defined standards; may map cloud controls to regulatory controls such as data boundaries like FedRAMP Moderate or IL2. Built-in frameworks can be customized, or you can create your own. |
| Framework deployment | The binding between a particular framework and a folder or project when you deploy the framework. |
| Violation and exception | A violation occurs when an organization policy or individual resource drifts from a deployed cloud control's requirements. If it is intentional for business reasons, acknowledge it with an immutable business justification, which marks its status as an exception in Cloud Audit Logs. |

### Cloud control modes

| Mode | Behavior |
|---|---|
| Detective | The cloud control is applied to the defined resources for monitoring; violations are detected and findings generated, and no preventive action is taken automatically. |
| Preventive | The cloud control is applied and the rules actively enforced; any resource activity that violates it is blocked. |

### Supported Assured Workloads data boundary frameworks

| Family | Frameworks |
|---|---|
| Regional | Data Boundary: Australia, Brazil, Canada, Chile, EU, Hong Kong, India, Indonesia, Israel, Japan, Qatar, Singapore, South Africa, South Korea, Switzerland, Taiwan, UK, US |
| Regional, Data Boundary and Support | Australia, Canada, EU, Israel, US |
| Regional, with Access Justifications | EU, Kingdom of Saudi Arabia (KSA), Switzerland |
| Regional, with EU Support | Switzerland |
| Regulatory | Canada Controlled Goods Program (CGP), Canada Protected B, CJIS, FedRAMP High, FedRAMP Low 20x, FedRAMP Moderate, IL2, IL4, IL5, ITAR, IRS Publication 1075, NATO, India Data Boundary for MeitY, US Healthcare and Life Sciences (with or without Support) |

### Pricing

| Deployment | Charge |
|---|---|
| Premium tier built-in data boundary framework in preventive mode | Assured Workloads Premium tier charges |
| Monitor-only (detective) deployment, or a custom framework | No additional Assured Workloads charges |

## Notes

- Cloud controls based on organization policies support both modes; those for personnel access, technical support and cloud security settings support only preventive mode.
- The Preview label and the allowlist sign-up that this page carried on 2026-11-18 are gone from the source on 2026-12-24.
- Ways to use frameworks: choose a predefined data boundary to enforce and monitor compliance, define your own compliant and secure configuration, view dashboards of your environment's alignment, and audit cloud environments including evidence collection and reports.
- The Assured Workloads Frameworks page in the Google Cloud console lists all available frameworks, which can be deployed in Assured Workloads or, depending on your Audit Manager subscription tier, audited.
- Key Access Transparency (KAT): `gcloud assured workloads create` / `update --version=v2` accept `--kaj-enrollment-type` (`key-access-transparency-enabled` or `key-access-transparency-disabled`). If omitted on create, KAT is enabled by default for eligible frameworks deployed in preventive mode; at least one cloud control must use `PREVENTIVE` enforcement.
- The create example onboards an existing project into an Assured Workloads environment, which applies the framework's controls to it; try it on a disposable project first.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/assured/workloads/create (gcloud 593.0.0 help).
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/assured/workloads/create (`--kaj-enrollment-type`; retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/assured-workloads/docs/frameworks-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [control-packages.md](./control-packages.md)
- [eu-data-boundary.md](./eu-data-boundary.md)
