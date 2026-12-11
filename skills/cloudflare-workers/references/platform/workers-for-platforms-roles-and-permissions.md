---
source: https://developers.cloudflare.com/workers/authorization/workers-for-platforms/
---

# Workers for Platforms roles and permissions

Grant members, User Groups, and API tokens access to the Workers in specific dispatch namespaces with Workers Namespace roles.

## Signature / Usage

Create an account-owned API token scoped to a namespace. Use the namespace ID without dashes in the resource key:

```json
{
	"name": "Namespace editor",
	"policies": [
		{
			"effect": "allow",
			"permission_groups": [{ "id": "<WORKERS_NAMESPACE_EDITOR_ID>" }],
			"resources": {
				"com.cloudflare.api.account.<ACCOUNT_ID>": {
					"com.cloudflare.edge.worker.namespace.<NAMESPACE_ID>": "*"
				}
			}
		}
	]
}
```

To find permission group IDs, use the list permission groups endpoint (https://developers.cloudflare.com/api/resources/accounts/subresources/tokens/subresources/permission_groups/methods/list/). To find a namespace ID, use the `namespace_id` field returned by the list dispatch namespaces endpoint (https://developers.cloudflare.com/api/resources/workers_for_platforms/subresources/dispatch/subresources/namespaces/methods/list/).

## Options / Props

Workers Namespace roles:

| Role | Description |
| --- | --- |
| Workers Namespace Metadata Read-Only | View Workers, settings, and bindings in a namespace. Cannot view script code or secrets. |
| Workers Namespace Content Read-Only | Everything in Metadata Read-Only, plus script code and secret names. Cannot make changes. |
| Workers Namespace Editor | Create, update, deploy, and delete Workers in a namespace, including their code, settings, and secrets. Cannot view, update, or delete the namespace itself. |
| Workers Namespace Admin | Everything in Editor, plus view, update, and delete the namespace itself. |

## Notes

- A namespace role applies to every current and future Worker in the selected namespaces, and only to those Workers. Workers in other namespaces, account Workers, and your dynamic dispatch Worker use Workers roles (see workers-roles-and-permissions.md).
- Namespace roles apply to the namespace as a whole. Unlike Workers Editor, which cannot create or delete Workers, Workers Namespace Editor can upload new Workers to the namespace and delete existing ones. Creating and listing dispatch namespaces requires account-level Workers access.
- Grant access to members and User Groups: in the Cloudflare dashboard go to the Members page and select a member; add a permission policy, set the scope to **Individual Namespaces**, and select the namespaces and a Workers Namespace role. To give several people the same access, assign the policy to a User Group.
- Create a scoped API token: in the dashboard go to Account API Tokens and create an account-owned API token, select a Workers Namespace role, set the scope to **Specified Namespaces**, and select the namespaces the token can access.
- Limitations: you cannot scope a namespace role to an individual user Worker; the dynamic dispatch Worker and outbound Workers are regular Workers, so they use Workers roles; the `wrangler login` OAuth flow does not support namespace roles (to use them with Wrangler, authenticate with an account-owned API token); namespace roles do not include observability data such as logs, metrics, and traces for user Workers.
- Source: https://developers.cloudflare.com/workers/authorization/workers-for-platforms/ (cloudflare-docs production 9849621, fetched 2026-12-10)

## Related

- [roles-and-permissions.md](./roles-and-permissions.md)
- [workers-roles-and-permissions.md](./workers-roles-and-permissions.md)
