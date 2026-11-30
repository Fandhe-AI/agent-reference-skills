---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/iam/iam-overview
---

# IAM-based access control for API proxies

Applies to **Apigee**, but not to **Apigee hybrid** (Apigee Edge is documented separately). Apigee supports IAM-based authentication and authorization for API proxies. Add the VerifyIAM policy to the request flow of the proxy, and give the API consumer's Google Cloud principal the `roles/apigee.deploymentInvoker` role (or a custom role with the `apigee.deployments.invoke` permission). The API request must carry a valid Google Cloud access token for that principal, generated with the `https://www.googleapis.com/auth/cloud-platform` scope.

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

### Grant and revoke invoke access to all APIs in an organization

Add the `deploymentInvoker` role at the project level:

Adapted (not in the official docs): the email variable is `USER_EMAIL` instead of `USER`, which the shell already sets to the login name, and `--member` takes the `user:` prefix that gcloud requires.

```bash
APIGEE_ORG=GCP_PROJECT
USER_EMAIL=USER_EMAIL_HERE
gcloud projects add-iam-policy-binding "${APIGEE_ORG}" --member="user:${USER_EMAIL}" \
    --role='roles/apigee.deploymentInvoker'
```

Remove it:

Adapted (not in the official docs): the email variable is `USER_EMAIL` instead of `USER`, which the shell already sets to the login name, and `--member` takes the `user:` prefix that gcloud requires.

```bash
APIGEE_ORG=GCP_PROJECT
USER_EMAIL=USER_EMAIL_HERE
gcloud projects remove-iam-policy-binding "${APIGEE_ORG}" --member="user:${USER_EMAIL}" \
    --role='roles/apigee.deploymentInvoker'
```

### Grant invoke access to one deployment

Caution: `setIamPolicy` replaces the whole policy on the deployment, and these requests send no `etag`. The Apigee v1 Discovery document says that systems "are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy"; without it, a change made by someone else between your `getIamPolicy` and this call is overwritten. Read the current policy with `getIamPolicy` first, keep every binding that must stay, and put the `etag` from that response in `policy.etag` of the request.

Adapted (not in the official docs): the email variable is `USER_EMAIL` instead of `USER`, which the shell already sets to the login name. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
APIGEE_ORG=GCP_PROJECT
ENV=APIGEE_ENVIRONMENT
API=APIPROXY_NAME
USER_EMAIL=USER_EMAIL_HERE
TOKEN="$(gcloud auth print-access-token)"
curl "https://apigee.googleapis.com/v1/organizations/${APIGEE_ORG}/environments/${ENV}/deployments/${API}:setIamPolicy" \
  --header "Authorization: Bearer $TOKEN" \
  --header 'Content-Type: application/json' \
  --data '{
  "policy": {
    "bindings": [
      {
        "members": [
          "user:'"$USER_EMAIL"'"
        ],
        "role": "roles/apigee.deploymentInvoker"
      }
    ]
  }
}'
```

A success response looks like:

```json
{
    "version": 1,
    "etag": "BwYT8i40Vwo=",
    "bindings": [
      {
        "role": "roles/apigee.deploymentInvoker",
        "members": [
          "user:user-email@example.com"
        ]
      }
    ]
  }
```

### Query the policy and test the permission

```bash
curl "https://apigee.googleapis.com/v1/organizations/${APIGEE_ORG}/environments/${ENV}/deployments/${API}:getIamPolicy" \
  --header "Authorization: Bearer $TOKEN"
```

The API consumer can check the permission without invoking the API, using their own access token:

Adapted (not in the official docs): the email variable is `USER_EMAIL` instead of `USER`, which the shell already sets to the login name. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
APIGEE_ORG=GCP_PROJECT
ENV=APIGEE_ENVIRONMENT
API=APIPROXY_NAME
USER_EMAIL=USER_EMAIL_HERE
TOKEN="$(gcloud auth print-access-token)"
curl "https://apigee.googleapis.com/v1/organizations/${APIGEE_ORG}/environments/${ENV}/deployments/${API}:testIamPermissions" \
    --header "Authorization: Bearer $TOKEN" \
    --header 'Content-Type: application/json' \
    --data '{"permissions":["apigee.deployments.invoke"]}'
```

### Revoke access on a deployment

To remove one user, call `setIamPolicy` with the users who keep access (here USER2 and USER3). Caution: `setIamPolicy` replaces the whole policy on the deployment, and these requests send no `etag`. The Apigee v1 Discovery document says that systems "are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy"; without it, a change made by someone else between your `getIamPolicy` and this call is overwritten. Read the current policy with `getIamPolicy` first, keep every binding that must stay, and put the `etag` from that response in `policy.etag` of the request.

Adapted (not in the official docs): `USER2` and `USER3`, which the source uses without defining them, are set first.

```bash
USER2=USER2_EMAIL_HERE
USER3=USER3_EMAIL_HERE
curl "https://apigee.googleapis.com/v1/organizations/${APIGEE_ORG}/environments/${ENV}/deployments/${API}:setIamPolicy" \
  --header "Authorization: Bearer $TOKEN" \
  --header 'Content-Type: application/json' \
  --data '{
  "policy": {
    "bindings": [
      {
        "members": [
        "user:'"$USER2"'",
        "user:'"$USER3"'"
        ],
        "role": "roles/apigee.deploymentInvoker"
      }
    ]
  }
}'
```

To remove the binding for all users on the deployment, send an empty policy (the source says "specify an empty payload"):

Adapted (not in the official docs): the request body is `{"policy":{"bindings":[]}}` instead of the source's `{}`, because the Apigee v1 Discovery document marks `SetIamPolicyRequest.policy` as "REQUIRED" and says "An empty policy is a valid policy".

```bash
curl "https://apigee.googleapis.com/v1/organizations/${APIGEE_ORG}/environments/${ENV}/deployments/${API}:setIamPolicy" \
  --header "Authorization: Bearer $TOKEN" \
  --header 'Content-Type: application/json' \
  --data '{"policy":{"bindings":[]}}'
```

To verify that the binding was removed, run the `testIamPermissions` request above as the removed user; the source says it should return "an empty output if no users have the permission to invoke the API".

## Options / Props

### Admin operations and required permissions

| Admin operation | Action | IAM permission needed | IAM resource on which the permission is needed |
|---|---|---|---|
| GetDeployment | Retrieve information for a deployment in an Apigee environment | `apigee.deployments.get` | Google Cloud project or Apigee environment |
| ListDeployments | List the deployments in an Apigee environment | `apigee.deployments.list` | Project or Apigee environment |
| SetIamPolicy | Set invoke access for API consumer(s) at a particular API deployment | `apigee.deployments.setIamPolicy` | Google Cloud project or Apigee environment |
| GetIamPolicy | Fetch the set of invoke access settings for an API deployment | `apigee.deployments.getIamPolicy` | Google Cloud project or Apigee environment |
| TestIamPermissions | Check whether the user calling this API has the permission mentioned in the payload | No IAM permission needed | N/A |

### Characteristics and limits

| Item | Value |
|---|---|
| VerifyIAM latency | Typically 10 to 50 ms; in `asia-east2` the average can rise to 50 ms and some calls take around 100 ms. Not guaranteed. |
| Role bindings per policy | Maximum 1,500 (see IAM quotas and limits) |
| IAM conditions | Not supported on the deployment resource |
| Environment-level invoke access | Does not convey invoke access on all deployments in the environment |
| Hybrid | IAM-based authentication and authorization is not available in Apigee hybrid |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- The Google Cloud project is the project used to provision Apigee. Environment-level permissions are set on the environment with `setIamPolicy`.
- VerifyIAM should be the first policy in the request flow, after only traffic management policies. It is a verified / not verified check only; the consumer's specific roles are not considered later in the flow.
- Adding the role on shared flow deployments does not create a VerifyIAM check on the shared flow; apply permissions to proxies only. With proxy chaining, grant the permission on the proxy that has the policy.
- Only `apigee.deployments.invoke` is effective at the deployment-level `setIamPolicy`; other `apigee.deployments` permissions (for example `apigee.deployments.delete`) are accepted without an error but have no effect.
- Access on a deployment is deleted when the proxy is undeployed or deleted; re-add it on redeployment. IAM changes are subject to propagation delays.
- Granting `roles/apigee.deploymentInvoker` at project level opens every hosted API in the organization to that principal; per-deployment grants are narrower. Revoking removes access; try both in a disposable project first.
- Corrected from the official docs: the `gcloud projects add-iam-policy-binding` / `remove-iam-policy-binding` examples pass `--member="${USER}"` with `USER=USER_EMAIL_HERE`. The gcloud 593.0.0 help for `gcloud projects add-iam-policy-binding` describes `--member` as "The principal to add the binding for. Should be of the form user|group|serviceAccount:email or domain:domain.", so the value is `user:${USER_EMAIL}` (the `setIamPolicy` body adds `user:` itself). The variable is renamed from `USER`, which shells set to the login name, to `USER_EMAIL` in every example.
- Corrected from the official docs: the revoke example uses `$USER2` and `$USER3` without defining them; `USER2=USER2_EMAIL_HERE` and `USER3=USER3_EMAIL_HERE` are added.
- Destructive: the Apigee v1 Discovery document says the deployment `setIamPolicy` method "Sets the IAM policy on a deployment, if the policy already exists it will be replaced.", and describes `Policy.etag` with "It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform policy updates in order to avoid race conditions". The single-binding grant above replaces any existing bindings on the deployment; read the policy with `getIamPolicy` first if other bindings must be kept.
- Destructive: the empty-policy call removes every binding on the deployment.
- Corrected from the official docs: for removing the binding for all users, the source sends `{}`, a request with no `policy` field. The Apigee v1 Discovery document describes `SetIamPolicyRequest.policy` as "REQUIRED: The complete policy to be applied to the `resource`. ... An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them.", so the page sends an explicit empty policy, `{"policy":{"bindings":[]}}`.
- The source also shows the Console steps and a multi-user `setIamPolicy` example and a second `getIamPolicy` / `testIamPermissions` pair; they are omitted here.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/iam/iam-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- IAM in general and principals are owned by `gcp-foundation`; the VerifyIAM policy reference is in `gcp-apigee`.

## Related

- [google-auth-overview.md](./google-auth-overview.md)
- [vpc-sc.md](./vpc-sc.md)
