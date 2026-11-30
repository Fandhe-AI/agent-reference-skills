---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/environmentgroups-working-with
---

# Working with environment groups

Create, edit, and delete environment groups, add or remove environments, and add hostnames, with the Apigee UI or the Apigee API. Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately. Operations on a group may take up to five minutes to complete.

## Signature / Usage

### Create an environment group

A new group contains no environments and gets a default hostname, example.GROUP_NAME. Send a `POST` request to the Create environment groups API (`https://apigee.googleapis.com/v1/organizations/ORG_NAME/envgroups`).

Adapted (not in the official docs): the token is passed as an `Authorization: Bearer` header (as the source's other examples do) instead of a bare `$TOKEN` argument, the URL is quoted, and a JSON body with the required `hostnames` field (and a `Content-Type: application/json` header) is added; the source sends no body.

```bash
curl -i -H "Authorization: Bearer $TOKEN" -X POST \
  -H "Content-Type: application/json" \
  "https://apigee.googleapis.com/v1/organizations/ORG_NAME/envgroups?name=new-group-name" \
  -d '{
    "hostnames": ["ENV_GROUP_HOSTNAME"]
  }'
```

`hostnames` is a required field of the EnvironmentGroup resource, so list at least one host name (`ENV_GROUP_HOSTNAME`) in the request body; the next example assigns several.

Adapted (not in the official docs): the bare `$TOKEN` argument became an `Authorization: Bearer` header, a `Content-Type: application/json` header is added, the URL is quoted, and the backslash line continuations that sat inside the single-quoted JSON body (which made the body invalid JSON) were removed.

```bash
curl -i -H "Authorization: Bearer $TOKEN" -X POST \
  -H "Content-Type: application/json" \
  "https://apigee.googleapis.com/v1/organizations/org_name/envgroups?name=my-group" \
  -d '{
    "hostnames": ["server1.mycompany.com", "server2.mycompany.com", "10.1.142.8"]
  }'
```

Host names can be changed later with a `PATCH` request to the Patch environment groups API.

### Add an environment to an environment group

Environments not in a group cannot be accessed, because host names are defined on the group. Send a `POST` request to the Environment group attachment API; the body is an EnvironmentGroupAttachment resource (a wrapper around a single environment).

Adapted (not in the official docs): added the missing `\` line continuations after `-X POST` and the URL, and a `Content-Type: application/json` header for the JSON body.

```bash
curl -H "Authorization: Bearer $TOKEN" -X POST \
  -H "Content-Type: application/json" \
  "https://apigee.googleapis.com/v1/organizations/my-org/envgroups/test-group/attachments" \
  -d '{
    "name": "my-attachment",
    "environment": "test"
  }'
```

If successful, the response contains details about the new attachment, including the creation timestamp.

Adapted (not in the official docs): added the comma missing after `"environment": "test"`, so the response is valid JSON.

```json
{
  "name": "my-attachment",
  "environment": "test",
  "createdAt": "42"
}
```

### Remove an environment, or delete a group

- Remove an environment: use the `delete` method of the EnvironmentGroupAttachment resource to delete the attachment for that environment.
- Delete an environment group: use the `delete` method of the EnvironmentGroup resource, or the UI.

### Add host names to a group

Send a `PATCH` request to the Patch environment groups API with `updateMask` set to `hostnames`. The list you send replaces the existing list, so specify the entire list. A successful response contains an Operation resource.

Adapted (not in the official docs): added the missing `\` line continuations after `-X PATCH` and the URL, and a `Content-Type: application/json` header for the JSON body.

```bash
curl -H "Authorization: Bearer $TOKEN" -X PATCH \
  -H "Content-Type: application/json" \
  "https://apigee.googleapis.com/v1/organizations/my-org/envgroups/test-group?updateMask=hostnames" \
  -d '{
    "name": "my-hostnames",
    "hostnames": [
      "test-1.example.com",
      "test-2.example.com",
      "test-3.example.com"
    ]
  }'
```

### Call a proxy through a group hostname

The Cloud Load Balancer must be configured for the environment group hostname (usually done when Apigee is first provisioned).

```bash
curl -v https://YOUR_ENV_GROUP_HOSTNAME/myproxy
```

## Options / Props

### Rules

| Item | Rule |
|---|---|
| Group name (UI) | Starts and ends with an alphanumeric character; up to 63 characters of alphanumeric characters and hyphens; different from any existing group name in the organization |
| Group name (API) | Only lower case letters, numbers, and hyphens; must start with a lower case letter; no upper case letters or other special characters |
| Hostnames | Unique across all environment groups in an organization; wildcards are not supported; base paths must be unique within a host |
| Default hostname | `example.GROUP_NAME`, added when a group is created |
| Environment without a group | Cannot be accessed; no host name is associated with it |

### Check whether the load balancer is configured for a hostname

| Step | Detail |
|---|---|
| Open the group | Console: Apigee Management > Environments > Environment Groups; More > Edit; Configure Google Load Balancer with these domains |
| Provisioning wizard load balancer name | `apigee-proxy-url-map` (otherwise contact the administrator who provisioned Apigee) |
| Certificate check | In the Frontend table open the certificate; if the Certificate type is MANAGED check the DNS Hostnames field, otherwise download the certificate and check that its Common Name matches the hostname |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/environmentgroups-working-with (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the first two `curl` examples read `curl -i $TOKEN -X POST` (a bare token as an argument); the other examples and the source's "Where `$TOKEN` is set to your OAuth 2.0 access token" use `-H "Authorization: Bearer $TOKEN"`. The second example's body was written as `-d '{ \` ... `\ }'` with backslashes inside the single quotes.
- Corrected from the official docs: the attachment and PATCH examples were written without `\` after `-X POST` / `-X PATCH` and after the URL (the original ends `-X POST` then a new line with the URL), and the response example read `"environment": "test"` followed by `"createdAt": "42"` with no comma.
- Source inconsistency: the source says the API group name must use "only lower case letters, numbers, and hyphens (`a-z`, `A-Z`, and `-`)" and "You cannot use upper case letters", while listing `A-Z`; the UI rule allows alphanumeric characters and hyphens. Use lower case letters.
- Apigee hybrid: every environment group created with an attached environment must be included in all override files where the environment is used.
- Deleting an environment group and removing an environment affect routing for every proxy reachable through the group; try them in a disposable project first. The source also shows the Console steps for each operation.
- Load balancing for group hostnames belongs to `gcp-load-balancing`; the provisioning wizard is covered in the provisioning pages of this category.
- Corrected from the official docs: the source's first create example sends no request body and says "If you don't specify any additional parameters, this command creates a new group with no host names assigned to it."; the Apigee API Discovery document (`GoogleCloudApigeeV1EnvironmentGroup.hostnames`, apigee v1) says "Required. Host names for this environment group.", so the example sends `hostnames` and the text says to list at least one host name.
- Adapted from the official docs: the source's `curl -d` examples send JSON without a `Content-Type` header (curl then sends `application/x-www-form-urlencoded`); `-H "Content-Type: application/json"` is added, as in the environment group creation step of the Apigee Extension Processor quickstart (https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-quickstart, retrieved 2026-11-30).
- Source inconsistency: the source says a new group does "define a default hostname: example.group-name", but also that the create command without parameters "creates a new group with no host names assigned to it".
- Source inconsistency: the source says "Base paths must be unique within a host (no two proxies can have the same base path within a host)"; the environments overview (https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/environments-overview, retrieved 2026-11-30) says "Base paths must be unique within an environment group (no two proxies can have the same base path within an environment group)". See [environments-overview.md](./environments-overview.md).
- Suspected error left as written: the PATCH body sets "\"name\": \"my-hostnames\"" — the Apigee API Discovery document (`GoogleCloudApigeeV1EnvironmentGroup.name`) says "ID of the environment group.", so the field names the group (`test-group` in the URL), not the host name list.

## Related

- [environments-overview.md](./environments-overview.md)
- [provisioning-overview.md](./provisioning-overview.md)
