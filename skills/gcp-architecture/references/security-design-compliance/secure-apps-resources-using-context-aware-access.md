---
source: https://docs.cloud.google.com/architecture/secure-apps-resources-using-context-aware-access
---

# Securing apps and resources by using context-aware access

How to use context-aware access to secure different types of apps and resources. Context-aware access controls access based on authentication strength, device posture, network location, geographic location or other attributes, going beyond basic user identities and helping implement a zero-trust security model. For security professionals responsible for IAM and the security of Google Cloud resources and apps who already know Access Context Manager, Google Cloud and IAM management.

## Signature / Usage

### Access levels

- Access levels define a set of requirements that users and their devices must satisfy to meet a certain level of trust. Access Context Manager access policies contain access levels and service parameters.
- Example levels: **Basic** (minimum requirements), **Medium** (more stringent requirements expected of employees and corporate devices; might exclude extended workforce users and non-corporate devices), **High** (strict requirements that only certain employees and devices meet).
- "An access level by itself doesn't have any immediate effect on users or devices." It is a reusable piece of configuration referred to when configuring access to specific apps or resources; it does not define the users, apps or resources that the requirements are enforced on.
- Supported targets covered below: Google Workspace and other apps outside Google Cloud; the Google Cloud console and Google Cloud APIs; VPC service perimeters; IAP for SSH and RDP access; IAP for web apps.

### Google Workspace and other apps and services outside of Google Cloud

- Supported: Google Admin console; Google Workspace apps such as Gmail, Google Meet, Google Calendar; other Google apps such as Gemini or Data Studio; custom SAML apps.
- Configure context-aware access for each service or app individually in the Admin console: define the scope (a specific service or SAML app plus an organizational unit (OU) or group of relevant users) and select the access level to apply.
- An assignment can apply only when users access the web app directly, or also when mobile apps and other apps access the API.
- If more than one assignment applies to a user and app (for example an OU and a group), Cloud Identity and Google Workspace apply only the one with the highest priority: group-based assignments have higher priority than OU-based ones; within groups you can customize relative priority; within OUs the root OU has the lowest priority.
- Review events in the Context Aware Access log.

### The Google Cloud console and Google Cloud APIs

- Configure with access bindings. Google Cloud APIs use OAuth 2.0; users need a valid Google-issued OAuth access token for a Google Cloud OAuth scope. Access bindings restrict the ability to acquire such tokens, so they limit access to the console and to all OAuth apps that use Google Cloud OAuth scopes (the gcloud CLI, third-party tools such as Terraform, your own OAuth apps that use a Google Cloud OAuth scope).
- An access binding links a group to an access level; each group can have only one access binding. A binding can define a `scopedAccessSettings` list (access levels for individual OAuth apps) and a default access level. If both are specified they are combined with `OR` semantics (the user needs to meet only one).
- A binding applies to direct and indirect group members. If a user is in multiple groups, multiple bindings might apply and the access levels are combined with `OR` semantics.
- Note in the source: evaluation here differs from other contexts. For Cloud Identity and Google Workspace only the highest-priority access level applies; for session length controls only the most recently created access binding applies.

### VPC service perimeters

- When you create a perimeter you specify restricted services: accessible from within the perimeter, but by default not from outside.
- To allow access from outside, use ingress rules; access levels in ingress rules enforce context-aware access.
- Multiple ingress rules requiring different access levels are evaluated with `OR` semantics (similar to access bindings for the console and APIs; different from the highest-priority behavior in Cloud Identity and Google Workspace).
- Access bindings combined with ingress rules that specify different access levels for the same user and app are combined with `AND` semantics: the user must meet both.
- Review attempts with VPC Service Controls audit logs or the violation analyzer.

### SSH and RDP access to VMs (IAP TCP forwarding)

- IAP TCP forwarding supports access bindings and perimeter ingress rules. Access bindings for the console and Cloud APIs automatically apply to IAP TCP forwarding.
- If the perimeter includes `iaptunnel.googleapis.com` as a restricted service, ingress rules automatically apply (see the source's best practice "Include IAP TCP forwarding as a restricted service").
- IAM conditions are an alternative to, or can be used together with, access bindings and ingress rules: grant the IAP-secured Tunnel User role (`roles/iap.tunnelResourceAccessor`) and add an IAM condition expression in the role binding that requires an access level; it can be customized to require multiple access levels or other checks. Example expression:

```text
"accessPolicies/123/accessLevels/fully-trusted" in request.auth.access_levels
```

- If an access binding, an ingress rule and an IAM condition all apply, access levels are combined with `AND` semantics: the user must meet all of them.
- To review attempts you must enable data access audit logs for IAP.

### Web apps (IAP)

- IAP for web apps differs from IAP TCP forwarding: access bindings don't apply (the OAuth app IAP uses has no Google Cloud OAuth scopes), and perimeter ingress rules don't apply (IAP isn't a Google Cloud API and can't be configured as a restricted service).
- Use IAM conditions: grant the IAP-secured Web App User role (`roles/iap.httpsResourceAccessor`) with a condition requiring an access level. Example expression:

```text
"accessPolicies/123/accessLevels/fully-trusted" in request.auth.access_levels
```

- Optionally customize the condition to require multiple access levels or include other checks.
- To review attempts you must enable data access audit logs for IAP.
- "You can't use context-aware access for instances that use external identities."

## Options / Props

| Target | Mechanism | How multiple access levels combine |
|---|---|---|
| Google Workspace and other non-Google Cloud apps | Admin console assignments (service or SAML app x OU or group) | Only the highest-priority assignment applies (groups above OUs; root OU lowest) |
| Google Cloud console and APIs | Access bindings (group to access level; one binding per group) | `OR` across scoped settings, default level and multiple bindings |
| VPC service perimeters | Ingress rules with access levels | `OR` across ingress rules; `AND` with access bindings |
| IAP TCP forwarding (SSH, RDP) | Access bindings, ingress rules, IAM conditions | `AND` across all that apply |
| IAP web apps | IAM conditions only | Conditions you write (multiple access levels allowed) |

## Notes

- Source: https://docs.cloud.google.com/architecture/secure-apps-resources-using-context-aware-access (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Example fence: the `text` blocks (IAM condition expressions, CEL) are the source's two IAM condition expressions (SSH and RDP section and web apps section); the source labels them "similar to the following" and uses the placeholder policy ID `accessPolicies/123`.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Context-aware access product setup (Access Context Manager, VPC Service Controls, IAP) belongs to the gcp-security skill; Workforce and IAM configuration to gcp-foundation.

## Related

- [secure-data-environments.md](./secure-data-environments.md)
