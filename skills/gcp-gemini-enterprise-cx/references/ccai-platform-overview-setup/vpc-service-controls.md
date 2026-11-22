---
source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/vpc-service-controls
---

# VPC Service Controls and Private Service Connect for CCAI Platform

VPC Service Controls helps mitigate the risk of data exfiltration from a CCAI Platform instance. The source says: "When you include a CCAI Platform instance within a VPC Service Controls perimeter, the instance is prevented from exchanging data with Google Cloud services (such as Cloud Storage or Dialogflow CX) that are outside of the perimeter." How far that protection reaches depends on which services the perimeter restricts and on its ingress and egress policies; the procedure on this page restricts only the CCAI Platform API (`contactcenteraiplatform.googleapis.com`). The source does not say that this restriction alone stops transfers to Cloud Storage or Dialogflow CX outside the perimeter, so add the services whose data must stay in the perimeter (for example `storage.googleapis.com` and `dialogflow.googleapis.com`) to the restricted services as well (see the agent adapter dependencies in Notes for the access this then requires). The source says: "Note that including an instance in your perimeter doesn't restrict the instance from exchanging data with third-party (non-Google Cloud) services. To restrict data exchange with third-party services, Google recommends using Private Service Connect to set up private ingress and private egress for your instance." Not in the official docs: Private Service Connect provides a private path to the destinations you configure; it does not by itself block the instance's existing egress to other destinations, so restricting egress to unapproved destinations needs separate egress controls.

## Signature / Usage

### Create a perimeter and restrict access to an instance

These steps restrict only the CCAI Platform API. The source states their effect as control over who can create or edit instances; it does not say that they also restrict Cloud Storage, Dialogflow CX or the other services the instance uses. To keep those services' data in the perimeter, also select them in **Restricted Services** (for example Cloud Storage and Dialogflow CX), and allow the access the agent adapter then needs (see Notes).

Not in the official docs: on a project in use, create the administrators' access level first and add the ingress rule in the same perimeter-creation flow before you click **Create**; the VPC Service Controls "Create a service perimeter" page says "If you want to configure external access to your protected services when you create your perimeter, create one or more access levels before you create the perimeter", and its console steps add ingress rules before the final step ("To allow access to resources within a perimeter from API clients outside the perimeter, do the following: In the **Ingress rules** pane, click **Add an ingress rule**."). The gcloud path below does the same with `--ingress-policies`.

Not in the official docs: before you enforce the perimeter on a project in use, identify the existing callers of the CCAI Platform API (such as CI and automation service accounts) and add the ingress rules they need, then stage the perimeter in dry run mode first (https://docs.cloud.google.com/vpc-service-controls/docs/dry-run-mode: "In the dry run mode, requests that violate the perimeter policy are not denied, only logged.") and check the dry run violation logs; enforce it only when no caller that you need appears there.

Follow Create a service perimeter in the VPC Service Controls documentation with these requirements:

- In **Resources to protect**, select the project that contains the CCAI Platform instance.
- In **Restricted Services**, select **CCAI Platform API**.

The source describes the result as: "This means that no user can create or edit a CCAI Platform instance within your perimeter unless you use an access level to explicitly grant them access to do so." Two separate controls apply here, and the CCAI Platform page does not separate them. The perimeter and its access levels decide whether a request may cross the perimeter: the VPC Service Controls overview says "A service perimeter allows free communication within the perimeter but, by default, blocks communication to Google Cloud services across the perimeter", that "Access from the internet to managed resources within a service perimeter is denied by default" ("you can create ingress rules or access levels to permit access"), and "To use the Google Cloud console to access resources within a perimeter, you must configure an access level". A request from inside the perimeter therefore does not need an access level. IAM decides who may create or edit an instance at all, inside or outside the perimeter: `roles/contactcenteraiplatform.admin` contains `contactcenteraiplatform.contactCenters.create` and `contactcenteraiplatform.contactCenters.update`, and `roles/contactcenteraiplatform.viewer` is read-only. Grant the Admin role only to the administrators who manage instances; the access level alone does not limit who can create or edit instances from inside the perimeter.

Not in the official docs: with gcloud, write the ingress rule first ("Allow access to your protected resources" below) and create the perimeter with it, so the perimeter is never enforced without the ingress rules it needs.

### Allow access to your protected resources

- Configure an access level with a condition that allows your administrators to access the restricted CCAI Platform API service, so they can manage instances in the console. The condition must include an access level attribute of your administrators. Not in the official docs: use that access level as the `sources` of an ingress rule whose `ingressTo.operations` lists only `contactcenteraiplatform.googleapis.com` (see below), not as an access level of the whole perimeter, which would let the same requests reach every restricted service in it. Not in the official docs: such an ingress rule allows API access to the CCAI Platform API only and does not by itself grant Google Cloud console access; for administrators who use the console from outside the perimeter, the VPC Service Controls overview says "To use the Google Cloud console to access resources within a perimeter, you must configure an access level that allows access from one or more IPv4 and IPv6 ranges, or to specific user accounts." Before you enforce the perimeter, decide which path the administrators use; if they need the console from outside the perimeter, do not enforce it until that console requirement is met for them.
- Optional, if you restricted Identity Platform, Cloud Storage or Firestore: add a condition that allows the users of the agent adapter to access those services, with an access level attribute of those users. Not in the official docs: use that access level, too, as the `sources` of an ingress rule whose `ingressTo.operations` lists only the services those users need (their service names are on the VPC Service Controls supported products page), not as an access level of the whole perimeter.
- Private Google Access is a network path, not a permission to cross the perimeter. The source says: "If your use case requires it, you can use Private Google Access to allow access to restricted resources within a perimeter instead of using an access level." The VPC Service Controls pages describe it as connectivity: "Private Google Access offers private connectivity for hosts in either a VPC network or an on-premises network that uses private IP addresses to access Google APIs and services", recommended "for VPC networks and on-premises hosts that are protected by a service perimeter". Use it for connections from networks inside the perimeter. A client outside the perimeter still needs an ingress rule (as below) or an access level, even over Private Google Access: "Access from the internet to managed resources within a service perimeter is denied by default", and "you can create ingress rules or access levels to permit access".

Not in the official docs: in the commands and the ingress rule below, `ACCESS_POLICY_ID` is the numeric ID of the access policy that governs the target project; the help and source examples use `9876543`.

An access level attached to the perimeter itself (`--add-access-levels`) has no field that selects services: the create-perimeter page applies access levels "to the service perimeter", so a request that meets the level can reach every restricted service in the perimeter, for example Cloud Storage if you restricted it (not stated in the official docs in these words). To let administrators reach only the CCAI Platform API, do not attach the access level to the perimeter; use it as the source of an ingress rule whose `ingressTo.operations` lists only `contactcenteraiplatform.googleapis.com` (the service name in the VPC Service Controls supported products list). Save the rule as `ingress.yaml` (`ADMIN_EMAIL_ADDRESS` is an administrator's user account, `ACCESS_LEVEL` the access level ID, `PROJECT_NUMBER` the project in the perimeter):

Adapted (not in the official docs): the first rule of the context-aware access example (`serviceAccount:my-sa@my-project.iam.gserviceaccount.com`, `accessPolicies/222/accessLevels/CorpDatacenters`, `bigquery.googleapis.com`, `resources: - "*"`) is changed to an administrator's user account, the access level of this page, `contactcenteraiplatform.googleapis.com` and the perimeter's project, and is written as a YAML file instead of `echo """...""" > ingress.yaml`.

```yaml
- ingressFrom:
    identities:
    - user:ADMIN_EMAIL_ADDRESS
    sources:
    - accessLevel: accessPolicies/ACCESS_POLICY_ID/accessLevels/ACCESS_LEVEL
  ingressTo:
    operations:
    - serviceName: contactcenteraiplatform.googleapis.com
      methodSelectors:
      - method: "*"
    resources:
    - projects/PROJECT_NUMBER
```

The gcloud equivalent of creating a perimeter that restricts the CCAI Platform API (service name `contactcenteraiplatform.googleapis.com`, see the audit logging page), created together with the ingress rule in `ingress.yaml` above:

Not in the official docs: the command below enforces the perimeter immediately. For a project already in use, follow the dry run stop condition above instead: first create the same perimeter in dry run mode with `gcloud access-context-manager perimeters dry-run create PERIMETER --policy=ACCESS_POLICY_ID --perimeter-title=my_perimeter_title --perimeter-type=regular --perimeter-resources=projects/PROJECT_NUMBER --perimeter-restricted-services="contactcenteraiplatform.googleapis.com" --perimeter-ingress-policies=ingress.yaml` (for a new perimeter the flags take the `--perimeter-` prefix; gcloud 593.0.0 help: "When a Service Perimeter with the specified name does not exist, a new Service Perimeter will be created. In this case, the newly created Service Perimeter will not have any enforcement mode configuration, and, therefore, all policy violations will be logged."), check the dry run violation logs, and then enforce it with `gcloud access-context-manager perimeters dry-run enforce PERIMETER --policy=ACCESS_POLICY_ID` instead of running the command below.

Adapted (not in the official docs): added the `PERIMETER` positional argument, which the help example omits although the SYNOPSIS requires it, replaced the help example's `--restricted-services="storage.googleapis.com"` with `contactcenteraiplatform.googleapis.com`, the CCAI Platform API that the steps above restrict, and replaced the help example's `--resources=projects/12345` with `projects/PROJECT_NUMBER`. The help example's `--policy=9876543` is replaced with `--policy=ACCESS_POLICY_ID`. `--ingress-policies=ingress.yaml` is added (GA help: "Path to a file containing a list of Ingress Policies."), so the perimeter is created with its ingress rules instead of being enforced without them; for this reason the gcloud steps write `ingress.yaml` first. `PROJECT_NUMBER` is the number of the project that contains the CCAI Platform instance; use the same number here and in the ingress rule above.

```bash
gcloud access-context-manager perimeters create PERIMETER \
    --title=my_perimeter_title --resources=projects/PROJECT_NUMBER \
    --restricted-services="contactcenteraiplatform.googleapis.com" --policy=ACCESS_POLICY_ID \
    --ingress-policies=ingress.yaml
```

To change the ingress rules of an existing perimeter later: `--set-ingress-policies` replaces all of the perimeter's ingress policies with the file contents. On an existing perimeter, first look at its current ingress policies and copy the ones you keep into `ingress.yaml` together with the new rule:

Adapted (not in the official docs): a `describe` step that shows the perimeter's current ingress policies (`status.ingressPolicies`) before they are replaced.

```bash
gcloud access-context-manager perimeters describe PERIMETER --policy=ACCESS_POLICY_ID \
  --format="yaml(status.ingressPolicies)"
```

Before you apply the file, check that every rule in that output that you want to keep is also in `ingress.yaml`; a rule that is not in the file is removed. Not in the official docs: `--set-ingress-policies` replaces the whole rule set, so on an existing perimeter run this step only if every other writer (other administrators and automation) is stopped from before the `describe` until the update has been applied and checked again; if another writer may have changed the perimeter in that time, start again from `describe`. Just before applying, run the `describe` command again and stop if its output differs from the copy you built the file from. Then apply it:

Adapted (not in the official docs): the source's `gcloud access-context-manager perimeters update Example --set-ingress-policies=ingress.yaml` has no `--policy` (the ingress and egress policies page says its gcloud commands "assume that a default access policy has been configured"); the page passes `--policy` and the policy ID of the create example above.

```bash
gcloud access-context-manager perimeters update PERIMETER --policy=ACCESS_POLICY_ID \
    --set-ingress-policies=ingress.yaml
```

### Private Service Connect (Preview)

With Private Service Connect you can set up private ingress into your instance, private egress out of it, or both, using your own internal IP address, keeping traffic private and within Google Cloud. The source points to separate pages, Set up private ingress and Set up private egress, which are not part of this page.

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/perimeters/create (gcloud 593.0.0 help); the source uses the console.
- Corrected from the official docs: the gcloud 593.0.0 help example `gcloud access-context-manager perimeters create --title=my_perimeter_title --resources=projects/12345 ...` has no perimeter ID, and the command fails with "argument --policy: PERIMETER must be specified." (SYNOPSIS: `gcloud access-context-manager perimeters create (PERIMETER : --policy=POLICY) --title=TITLE`; the PERIMETER positional "must be specified if any of the other arguments in this group are specified").
- Snippet taken from https://docs.cloud.google.com/vpc-service-controls/docs/context-aware-access (the ingress rule and the `perimeters update ... --set-ingress-policies=ingress.yaml` command); the `--add-access-levels` and `--set-ingress-policies` flags are from https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/perimeters/update (gcloud 593.0.0 help).
- Adapted from the official docs: the ingress rule replaces the source's service account, access level, `bigquery.googleapis.com` and `resources: - "*"` so that one administrator account, from the access level, reaches only the CCAI Platform API in the perimeter's project. The rule fields follow the ingress rules reference (`identities` or `identityType`, `sources`, `ingressTo.operations` with `serviceName` and `methodSelectors`, which is "Required if `serviceName` is not `"*"`", and `resources`); `user:USER_EMAIL_ADDRESS` is the user account identifier in the supported identities list. An earlier version of this page attached the access level with `--add-access-levels`, which applies to the whole perimeter.
- Corrected from the official docs: the help example restricts `--restricted-services="storage.googleapis.com"`, which leaves the CCAI Platform API outside the perimeter and restricts Cloud Storage instead. The page uses `contactcenteraiplatform.googleapis.com`, the service the console steps select as **CCAI Platform API** (the audit logging page names the API `contactcenteraiplatform.googleapis.com`). Add `storage.googleapis.com` and the other agent adapter services only if you also intend to restrict them (see the next line).
- The agent adapter depends on Identity Platform, Cloud Storage and Firestore. If you restrict those services in the perimeter, these APIs cannot be called from outside the perimeter, so you must allow access to them for your agent adapter users: `identitytoolkit.googleapis.com` and `securetoken.googleapis.com` (Identity Platform), `storage.googleapis.com` (Cloud Storage), `firestore.googleapis.com` (Firestore).
- Private Service Connect is a Preview feature subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support. Private access (Preview) also requires Private Service Connect for agents, managers and administrators to reach the instance (see https://docs.cloud.google.com/contact-center/ccai-platform/docs/get-started).
- Corrected from the official docs: the CCAI Platform page offers Private Google Access as an alternative to an access level ("instead of using an access level"). Private Google Access only provides the network path to Google APIs; whether a request may cross the perimeter is still decided by the perimeter, its access levels and its ingress rules (VPC Service Controls overview), so the page limits Private Google Access to networks inside the perimeter and keeps the ingress rule or access level for clients outside it. The source sentence is quoted as written.
- Source inconsistency: the CCAI Platform page says that after the perimeter is created "no user can create or edit a CCAI Platform instance within your perimeter unless you use an access level to explicitly grant them access to do so"; the VPC Service Controls overview says "A service perimeter allows free communication within the perimeter" and uses ingress rules or access levels for access from outside it (from the internet, and for the Google Cloud console). The source sentence is quoted as written; the page follows the overview for requests from inside the perimeter. The role permissions are from the IAM roles and permissions reference for `contactcenteraiplatform`.
- The intro's advice to add Cloud Storage, Dialogflow CX and other services to the restricted services is not stated on the CCAI Platform page, which selects only **CCAI Platform API**. The CX Agent Studio VPC Service Controls page says: "Include any services that you want to restrict (for example, `storage.googleapis.com`, `bigquery.googleapis.com`) under the **Restricted services** pane." The service names `storage.googleapis.com` and `dialogflow.googleapis.com` are the `rootUrl` hosts of the `storage.v1` and `dialogflow.v3` Discovery documents.
- The source shows the Console only; screenshots are omitted.
- Adapted from the official docs: the perimeter-create example's `--resources=projects/12345` (from the GA `gcloud access-context-manager perimeters create` help example) is replaced with `projects/PROJECT_NUMBER`, the same placeholder as in the ingress rule, for the project that contains the CCAI Platform instance.
- Adapted from the official docs: the access policy ID `9876543` of the help and source examples (in `perimeters create`, `describe`, `update` and in the ingress rule's `accessPolicies/.../accessLevels/...`) is replaced with the placeholder `ACCESS_POLICY_ID` everywhere on the page.
- Adapted from the official docs: the gcloud steps write `ingress.yaml` before creating the perimeter and pass it with `--ingress-policies=ingress.yaml` to `perimeters create`, so a new perimeter is not enforced without its ingress rules; the `describe` / `update --set-ingress-policies` steps are kept for changing the rules of an existing perimeter later.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/perimeters/dry-run/create and https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/perimeters/dry-run/enforce (checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/vpc-service-controls/docs/dry-run-mode (dry run mode; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vpc-service-controls/docs/create-service-perimeters (access levels before the perimeter, console ingress rules step; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/vpc-service-controls (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vpc-service-controls/docs/overview (perimeter and access level behavior; retrieved 2026-11-18; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vpc-service-controls/docs/private-connectivity (Private Google Access as private connectivity; retrieved 2026-11-18; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vpc-service-controls/docs/service-perimeters (Private Google Access for networks protected by a perimeter; retrieved 2026-11-18; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vpc-service-controls/docs/context-aware-access (ingress rule example; retrieved 2026-11-18; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vpc-service-controls/docs/configuring-ingress-egress-policies (default access policy note; retrieved 2026-11-18; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source applies `ingress.yaml` with `--set-ingress-policies` without reading the existing rules. In gcloud 593.0.0 the flag is one of a pair, `[--clear-ingress-policies | --set-ingress-policies=YAML_FILE]` ("These flags modify the enforced IngressPolicies of this ServicePerimeter."; `--clear-ingress-policies`: "Empties existing enforced Ingress Policies."; `--set-ingress-policies`: "Path to a file containing a list of Ingress Policies."), with no flag that adds or removes single ingress policies, and the command's code (`lib/googlecloudsdk/api_lib/accesscontextmanager/zones.py`) sets the field to the file's list with `_SetIfNotNone('ingressPolicies', ingress_policies, config, mask)`, so a file with only the new rule removes the other ingress policies. The page adds the `describe` step and the check before applying. `perimeters update` has an `--etag` flag (help: "The etag for the version of the Access Policy that this operation is to be performed on."), but the command's code sets it on the perimeter (`_SetIfNotNone('etag', etag, perimeter, update_mask)` in `zones.py`, whose docstring says "the version of the Perimeter"), so which etag to pass is unclear; the page relies on serializing the change and on the second `describe` instead (not stated in the official docs).
- Not in the official docs: both access-level steps point the access level at an ingress rule. The ingress rules reference describes `accessLevel` as "Specifies the access level from outside the perimeter to which access is given" and `operations` as "the list of accessible services and actions/methods that a client satisfying the `from` block conditions is allowed to access", so an ingress rule limits the access level to the services it lists, while an access level added to the perimeter applies "to the service perimeter" (create-perimeter page).
- Source: https://docs.cloud.google.com/vpc-service-controls/docs/ingress-egress-rules (ingress rules reference, `accessLevel` and `operations`; retrieved 2026-11-22 JST for the quoted lines, first retrieved 2026-11-18; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vpc-service-controls/docs/supported-identities (`user:USER_EMAIL_ADDRESS`; retrieved 2026-11-18; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vpc-service-controls/docs/supported-products (service name `contactcenteraiplatform.googleapis.com`; retrieved 2026-11-18; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vpc-service-controls/docs/create-service-perimeters (access levels "that you want to apply to the service perimeter"; retrieved 2026-11-18; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/contactcenteraiplatform (role permissions; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/vpc-service-controls (restricted services; retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/set-up-psc (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/audit-logging (service name `contactcenteraiplatform.googleapis.com`; retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://storage.googleapis.com/$discovery/rest?version=v1 (Discovery document `storage.v1`, revision 20261009)
- Source: https://dialogflow.googleapis.com/$discovery/rest?version=v3 (Discovery document `dialogflow.v3`, revision 20261106)

## Related

- [ccaip-custom-constraints.md](./ccaip-custom-constraints.md)
- [get-started.md](./get-started.md)
