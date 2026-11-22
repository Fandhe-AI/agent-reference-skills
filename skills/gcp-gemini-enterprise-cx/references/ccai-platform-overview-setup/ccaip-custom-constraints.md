---
source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/ccaip-custom-constraints
---

# Custom organization policy constraints for CCAI Platform

Organization Policy custom constraints for CCAI Platform give fine-grained control over ingress and egress network paths that VPC Service Controls does not cover, by partitioning traffic into components. Implementing a custom constraint requires the instance to be configured for private access, which restricts public internet access and requires Private Service Connect for agents, managers and administrators. Not in the official docs: in this page's examples, only the `privateAccess` conditions evaluate network settings (for example `resource.privateAccess.ingressSettings.exists(private_component, private_component.name == 'AGENT')`); the `name` conditions, such as `resource.name.contains("us-central1/contactCenters/myContactCenter")`, check only the instance name. The source states the private access requirement for custom constraints in general and does not say whether a name-only constraint needs it, so if you only restrict instance names, confirm that before you change network settings.

## Signature / Usage

### Create a custom constraint

Conditions are written in Common Expression Language (CEL) against the `ContactCenter` resource. Write the YAML file and use its path as `CONSTRAINT_PATH` below.

Adapted (not in the official docs): `methodTypes` lists `CREATE` only; the source's block also lists `UPDATE`, but the same page's Console and gcloud instructions say the constraint can only be enforced on `CREATE`. Also, the source's `condition: "CONDITION"` becomes a folded block scalar (`condition: >-` with `CONDITION` indented on the next line), so a CEL expression that contains double quotes, such as the ones in the table below, can be pasted in as it is.

```yaml
name: organizations/ORGANIZATION_ID/customConstraints/CONSTRAINT_NAME
resourceTypes:
- contactcenteraiplatform.googleapis.com/ContactCenter
methodTypes:
- CREATE
condition: >-
  CONDITION
actionType: ACTION_TYPE
displayName: "DISPLAY_NAME"
description: "DESCRIPTION"
```

- `ORGANIZATION_ID`: your organization ID.
- `CONSTRAINT_NAME`: must start with a `custom.` prefix and can only include uppercase letters, lowercase letters, or numbers, for example `custom.requirePrivateAccess`; maximum length of 70 characters, not counting the prefix.
- `CONDITION`: a CEL condition, for example `resource.privateAccess.ingressSettings.exists(private_component, private_component.name == 'AGENT')`; maximum length of 1,500 characters.
- `ACTION_TYPE`: specify `ALLOW`.
- `DISPLAY_NAME`: maximum length of 200 characters. `DESCRIPTION`: shown as the error message when the policy is violated; maximum length of 2000 characters.

### Set up a custom constraint

Not in the official docs: the GA `gcloud org-policies set-custom-constraint` help says "The custom constraint will be created if it does not exist, or updated if it already exists." Not in the official docs: a `NOT_FOUND` result only shows that the constraint or policy is absent at the time of the check, so run `set-custom-constraint` and `set-policy` only while no other administrator or automation can write the same constraint or policy until your step has been applied. Before you set it, check that no custom constraint with this name exists in the organization: run the next command and go on only if it fails because the constraint is not found. If it returns a constraint, or fails for any other reason, stop and do not run `set-custom-constraint`; choose a new name.

Adapted (not in the official docs): the GA `gcloud org-policies describe-custom-constraint` help example (`gcloud org-policies describe-custom-constraint custom.myCustomConstraint --organization=1234`) with this page's constraint name and organization.

```bash
gcloud org-policies describe-custom-constraint CONSTRAINT_NAME \
    --organization=ORGANIZATION_ID
```

Adapted (not in the official docs): `CONSTRAINT_PATH` is in double quotes, so a path that contains spaces stays one argument.

```bash
gcloud org-policies set-custom-constraint "CONSTRAINT_PATH"
```

Replace `CONSTRAINT_PATH` with the full path to your custom constraint file, for example `/home/user/customconstraint.yaml`. Then verify it exists:

```bash
gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
```

### Enforce a custom constraint

Create a policy YAML file that references the constraint:

```yaml
name: projects/PROJECT_ID/policies/CONSTRAINT_NAME
spec:
  rules:
  - enforce: true
```

`PROJECT_ID` is the project on which you enforce the constraint and `CONSTRAINT_NAME` the name you defined, for example `custom.requirePrivateAccess`. Then run the following; the policy takes up to 15 minutes to take effect.

Not in the official docs: before `set-policy`, check whether the project already has a policy for this constraint. The GA `gcloud org-policies set-policy` help says "The policy will be created if it does not exist, or updated if it already exists.", and the file above contains only the rule `enforce: true`, so an existing policy for the constraint would be updated from it as is. Apply the file only if the command below fails with `NOT_FOUND` (no policy for the constraint is set on the project). If it returns a policy, or fails with any other error, stop; this page gives no procedure for combining the file with existing rules. `NOT_FOUND` only means that no policy is set on the project itself, so also run the second command (`--effective`; gcloud 593.0.0 help: "Describe the effective policy."): if the effective policy shows rules inherited from the organization or a folder, conditions or exceptions, stop and review their impact instead of applying the unconditional `enforce: true`.

Adapted (not in the official docs): the GA `gcloud org-policies describe` help example (`gcloud org-policies describe gcp.resourceLocations --project=foo-project`, "To describe the policy associated with the constraint") with this page's constraint and project, run once without and once with `--effective` (SYNOPSIS: `gcloud org-policies describe CONSTRAINT (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --project=PROJECT_ID) [--effective]`).

```bash
gcloud org-policies describe CONSTRAINT_NAME \
    --project=PROJECT_ID
gcloud org-policies describe CONSTRAINT_NAME \
    --project=PROJECT_ID --effective
```

Adapted (not in the official docs): `POLICY_PATH` (the full path to the policy YAML file above) is in double quotes, so a path that contains spaces stays one argument.

```bash
gcloud org-policies set-policy "POLICY_PATH"
```

### Test the constraint

With the `AGENT` example condition enforced on `CREATE`, creating an instance configured for private access (with a component of type `AGENT`) succeeds, and you then need a Private Service Connect connection to access it; attempting to create an instance without configuring private access fails, because creation that does not match the condition is blocked. The example constraint applies to `CREATE` only: the Action column of the supported resources table below reads "Create or update an instance." as the source writes it, but this page does not state that updates of existing instances are checked (see Notes).

## Options / Props

### Components

| Component | Description | Traffic direction | Example value |
|---|---|---|---|
| `AGENT` | The group of all ingress network paths related to the tasks that an agent, manager, or CCAI Platform administrator does. | Ingress | `AGENT` |
| `CRM` | Egress traffic to a customer relationship management (CRM) app. | Egress | `CRM` |
| `MEDIA` | Media egress traffic. | Egress | `MEDIA` |
| `DIRECT_ACCESS_POINT` | Egress traffic to a direct access endpoint (DAP). | Egress | `DIRECT_ACCESS_POINT` |
| `EMAIL` | Email egress traffic. | Egress | `EMAIL` |
| `COBROWSE` | Screen Share egress traffic. | Egress | `COBROWSE` |

### Supported resources and operations (as the source writes them; the example constraint on this page sets `methodTypes` to `CREATE` only and does not check updates)

| Resource | Action | Attribute | Operator | Example condition |
|---|---|---|---|---|
| ContactCenter | Create or update an instance. For more information, see [Create a CCAI Platform instance](https://docs.cloud.google.com/contact-center/ccai-platform/docs/get-started#create-ccaip-instance). | name | contains | `resource.name.contains("us-central1/contactCenters/myContactCenter")` Partial match only: it also matches `myContactCenter2` and the same name in other projects. To allow one instance, use `resource.name == "projects/my-project/locations/us-central1/contactCenters/myContactCenter"`. |
| ContactCenter | Create or update an instance. For more information, see [Create a CCAI Platform instance](https://docs.cloud.google.com/contact-center/ccai-platform/docs/get-started#create-ccaip-instance). | name | matches | `resource.name.matches("^projects/my-project/locations/us-central1/contactCenters/myContactCenter$")` |
| ContactCenter | Create or update an instance. For more information, see [Create a CCAI Platform instance](https://docs.cloud.google.com/contact-center/ccai-platform/docs/get-started#create-ccaip-instance). | name | startsWith | `resource.name.startsWith("projects/my-project/")` |
| ContactCenter | Create or update an instance. For more information, see [Create a CCAI Platform instance](https://docs.cloud.google.com/contact-center/ccai-platform/docs/get-started#create-ccaip-instance). | name | endsWith | `resource.name.endsWith("/contactCenters/myContactCenter")` |
| ContactCenter | Create or update an instance. For more information, see [Create a CCAI Platform instance](https://docs.cloud.google.com/contact-center/ccai-platform/docs/get-started#create-ccaip-instance). | privateAccess | exists | `resource.privateAccess.ingressSettings.exists(private_component, private_component.name == 'AGENT')` Checks that the `AGENT` component is enabled. |

## Notes

- Required roles: Organization policy administrator (`roles/orgpolicy.policyAdmin`) on the organization resource; for full access to CCAI Platform resources, Contact Center AI Platform Admin (`roles/contactcenteraiplatform.admin`) on the project; Service Usage Admin (`roles/serviceusage.serviceUsageAdmin`) on the project. Permissions: `orgpolicy.customConstraints.get`, `.list`, `.create`, `.update`, `.delete`. If you use an external identity provider, first sign in to the gcloud CLI with your federated identity, then run `gcloud init`.
- Organization Policy Service, including predefined and custom organization policies, is offered at no charge. Policies are inherited by descendants of the resource on which they are enforced.
- Limitations: CCAI Platform is not integrated with Cloud Asset Inventory, so the Policy Simulator feature of Policy Intelligence is not available for CCAI Platform Organization Policy. Most resource types support up to 20 custom constraints; creating more fails.
- The supported resources and operations table is kept as the source writes it: every row gives the Action "Create or update an instance.", but the example constraint on this page sets `methodTypes` to `- CREATE` only, so it applies to instance creation and does not check updates of existing instances. Whether `UPDATE` is supported is stated inconsistently in the source: its first YAML block lists `- UPDATE` and its Console instructions say "the operation to create or update the resource is permitted only if the condition evaluates to true", while the same Console instructions say "This constraint can only be enforced on the REST `CREATE` method." and its gcloud instructions say `methodTypes` "Can only be `CREATE`." (full quotes in the source inconsistency note below).
- With the `ALLOW` action and `methodTypes` `CREATE`, creating an instance is permitted only if the condition evaluates to true; every other creation not explicitly listed in the condition is blocked.
- Source inconsistency: the source covers both create and update in several places: its first YAML block lists `methodTypes` `- CREATE` and `- UPDATE`; its Console instructions say "The allow action means that the operation to create or update the resource is permitted only if the condition evaluates to true. Every other case except those explicitly listed in the condition is blocked."; its gcloud instructions say "The allow action means that if the condition evaluates to true, the operation to create or update the resource is permitted."; every row of its supported resources table gives the Action "Create or update an instance."; and its test section says "Creating or updating an instance without a component of type `AGENT`fails", that for an instance that existed before enforcement "updates to the instance fail (unless the updates include adding a component of type `AGENT`" and that changing the deployment schedule of a private instance "The update succeeds.". But the same Console instructions say "This constraint can only be enforced on the REST `CREATE` method." and the same gcloud instructions say `methodTypes` "Can only be `CREATE`." The source does not settle whether `UPDATE` is accepted or enforced, so the page applies the constraint to `CREATE` only and does not state that updates of existing instances are checked. The source's gcloud-specific YAML block writes `resourceTypes: RESOURCE_NAME` as a scalar and is omitted; use the list form shown above.
- Corrected from the official docs: the first YAML block writes `methodTypes:` with `- CREATE` and `- UPDATE`; the page keeps `- CREATE` only, the value the same page's Console and gcloud instructions allow.
- In the supported resources table, the retrieved page has six more rows after the `privateAccess` / `exists` row, all truncated: one row has only the Resource, Action and Attribute cells (`ContactCenter`, the same Action text, `privateAccess`) and five rows have only the Resource and Action cells (`ContactCenter`, the same Action text). They carry no operator or example condition and are left out (they would also break the five-column table). The "Example custom organization policies" table holds its YAML only as collapsed single-line cell text and is not reproduced. The second example in the source also has an unbalanced parenthesis in its condition.
- The source shows the Console and gcloud only; the Console steps for creating a constraint and the `gcloud init` block are omitted.
- Creating private access instances is covered on the get-started page; Private Service Connect is covered on the VPC Service Controls page.
- Discovery (`contactcenteraiplatform.v1alpha1`): `ContactCenter.privateAccess` is a `PrivateAccess` object with `ingressSettings` and `egressSettings` (lists of `Component` with `name` and `serviceAttachmentNames`) and `pscSetting`.
- Corrected from the official docs: the Supported resources and operations table writes the `startsWith` example as `resource.name.startsWith("projects/my-project")` and the `endsWith` example as `resource.name.endsWith("myContactCenter")`. That prefix also matches other projects whose ID begins with `my-project` (for example `projects/my-project2`), and that suffix also matches contact centers whose ID ends with `myContactCenter` (for example `.../contactCenters/xmyContactCenter`); the table ends the prefix with `/` and starts the suffix at `/contactCenters/` so each matches one project or one contact center ID. The `contains` example `resource.name.contains("us-central1/contactCenters/myContactCenter")` is kept as written because the row shows the `contains` operator, but it is a partial match: it also matches longer IDs such as `myContactCenter2` and the same location and ID in any other project the policy is inherited by, so the row adds the full-name equality `resource.name == "projects/my-project/locations/us-central1/contactCenters/myContactCenter"` for allowing a single instance (built from the `matches` row's resource name). Use `contains` only where a partial match is intended.
- Corrected from the official docs: the table writes the `matches` example as `resource.name.matches("projects/my-project/locations/us-central1/contactCenters/myContactCenter")`. CEL regular expressions are RE2 and "Regular expression matches succeed if they match a substring of the argument. Use explicit anchors (`^` and `$`) in the pattern to force full-string matching, if desired." (CEL language definition), so that pattern also matches `.../contactCenters/myContactCenter2` and other names that contain it, and an `ALLOW` constraint with it would also allow those instances. The table anchors the pattern with `^` and `$` so it matches only that full resource name; `resource.name == "projects/my-project/locations/us-central1/contactCenters/myContactCenter"` is equivalent.
- Adapted from the official docs: the source writes `gcloud org-policies set-custom-constraint CONSTRAINT_PATH` and `gcloud org-policies set-policy POLICY_PATH` without quotes; the page quotes both placeholders, so a replaced path with spaces is passed as one argument.
- Adapted from the official docs: a `gcloud org-policies describe` check comes before `set-policy`; if the project already has a policy for the constraint, the page stops instead of applying the file, because `set-policy` updates an existing policy (GA help) and the file holds only `enforce: true`.
- Adapted from the official docs: a `gcloud org-policies describe-custom-constraint` check comes before `set-custom-constraint`, because that command updates a constraint that already has the name (GA help); the page stops unless the constraint is not found. The `set-policy` step runs only after `describe` fails with `NOT_FOUND`.
- Adapted from the official docs: the source writes `condition: "CONDITION"`; pasting an expression such as `resource.name.startsWith("projects/my-project/")` between those double quotes breaks the YAML string, so the page uses `condition: >-` with the expression on the next line. Checked with PyYAML 6.0.2: the parsed `condition` equals the pasted expression exactly.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/describe-custom-constraint (checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/set-custom-constraint ("created if it does not exist, or updated if it already exists"; checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/describe (checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/set-policy ("created if it does not exist, or updated if it already exists"; checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/ccaip-custom-constraints (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://github.com/google/cel-spec/blob/v0.26.0/doc/langdef.md#regular-expressions (CEL language definition; retrieved 2026-11-21, pinned at tag v0.26.0)
- Source: https://contactcenteraiplatform.googleapis.com/$discovery/rest?version=v1alpha1 (Discovery document `contactcenteraiplatform.v1alpha1`, revision 20260423)

## Related

- [vpc-service-controls.md](./vpc-service-controls.md)
- [get-started.md](./get-started.md)
