# vercel networking

Manage your team's networking from the command line. The `privatelink` subcommands manage AWS PrivateLink interface endpoints for a project (Advanced Networking) or a dedicated Secure Compute network.

## Signature / Usage

```bash
vercel networking [command]
vercel networking privatelink [subcommand]
```

```bash
vercel networking privatelink list --project my-app --scope my-team
vercel networking privatelink context --project my-app
vercel networking privatelink context --network your_network_id_here --json
vercel networking privatelink create payments --project my-app --region iad1 --aws-service-name com.amazonaws.us-east-1.s3
vercel networking privatelink create payments --network your_network_id_here --aws-service-name com.amazonaws.us-east-1.s3
vercel networking privatelink list --project my-app --limit 10 --next your_cursor_here --json
vercel networking privatelink inspect ple_example --project my-app
vercel networking privatelink inspect ple_example --project my-app --wait --timeout 30m
vercel networking privatelink update ple_example --project my-app --name payments-api
vercel networking privatelink update ple_example --project my-app --private-dns --confirm-name ple_example
vercel networking privatelink update ple_example --project my-app --no-private-dns --confirm-name ple_example
vercel networking privatelink delete ple_example --project my-app --confirm-name ple_example
vercel networking privatelink list --project my-app --json | jq -r '.endpoints[].endpointId'
```

## Options / Props

### privatelink subcommands

| Subcommand | Description |
|------------|-------------|
| `context` | Show PrivateLink prerequisites and the receiving AWS account |
| `create [name]` | Create an interface endpoint |
| `list` | List PrivateLink endpoints (alias `ls`) |
| `inspect <endpoint>` | Inspect an endpoint |
| `update <endpoint>` | Rename an endpoint or change its private DNS setting |
| `delete <endpoint>` | Delete an endpoint (aliases `rm`, `del`) |

Subcommands that take `<endpoint>` need the full endpoint ID such as `ple_example`, not the endpoint name.

### Shared options

| Option | Description |
|--------|-------------|
| `--project <NAME_OR_ID>` (`-p`) | Project name or ID. Defaults to the project linked to the current directory |
| `--network <NETWORK>` | Complete dedicated Secure Compute network ID |
| `--json` | Output as JSON |

### create

| Option | Description |
|--------|-------------|
| `--aws-service-name <AWS_SERVICE_NAME>` | AWS endpoint service name, such as `com.amazonaws.vpce.us-east-1.vpce-svc-example`; AWS-owned interface services such as `com.amazonaws.us-east-1.s3` also work |
| `--region <REGION>` | Vercel region. Required for project endpoints, not allowed with `--network` |
| `--private-dns` | Resolve the service's own private DNS names to the endpoint. Off by default |

### list

| Option | Description |
|--------|-------------|
| `--limit <NUMBER>` (`-n`) | Endpoints per page. Default 20, maximum 100 |
| `--next <CURSOR>` | Next page, using `pagination.next` from the previous output |

### update

| Option | Description |
|--------|-------------|
| `--name <NAME>` | New endpoint name, 1 to 255 characters |
| `--private-dns` | Turn on private DNS |
| `--no-private-dns` | Turn off private DNS |
| `--confirm-name <NAME>` | Full endpoint ID (not the endpoint name). Approves a private DNS change |

### Wait options

| Option | Commands | Description |
|--------|----------|-------------|
| `--no-wait` | `create`, `delete` | Return once the API accepts the request. Cannot be combined with `--timeout` |
| `--wait` | `inspect` | Wait until the endpoint is available |
| `--timeout <DURATION>` | `create`, `delete`, `inspect` | Maximum wait, such as `30s` or `10m`. Default 5 minutes. With `inspect` it requires `--wait` |

### Exit codes

| Exit code | `reason` | Meaning |
|-----------|----------|---------|
| `0` | None | Succeeded, or the API accepted a `--no-wait` change |
| `1` | `not_linked`, `project_not_found`, `scope_not_accessible`, `not_found`, `permission_denied`, `login_required`, `not_authorized`, `rate_limited`, `conflict`, `api_error`, `unknown_outcome`, `timeout`, `provisioning_failed`, `incomplete_operation` | The CLI could not resolve the project or team, the API refused or failed the request, provisioning failed, the wait timed out, or the outcome is unknown |
| `2` | `invalid_arguments`, `missing_arguments`, `unknown_command`, `conflict`, `missing_scope`, `confirmation_required` | Stopped before sending a request because of arguments, team, or a missing approval |
| `130` | `canceled` | Canceled by the user. Changes the API already accepted may continue |

## Notes

- Each endpoint belongs to either a project that uses Advanced Networking or a dedicated Secure Compute network. Pass `--project` or `--network`, not both. Without either, the CLI uses the linked project (or the project named by `VERCEL_ORG_ID` and `VERCEL_PROJECT_ID`). The CLI never links or creates a project.
- Endpoints belong to a team, so a personal account cannot use them. Use `--scope` to choose the team.
- The command does not turn on Advanced Networking, upgrade your plan, deploy your project, or change anything in your AWS account. The AWS service owner still allowlists your team's principal and approves the connection when required. `context` shows the receiving AWS account, regions, and the principal (`teamPrincipalRoleArn`) to allowlist; a region marked Incompatible uses an older Advanced Networking configuration and must be updated from the dashboard (Settings, Networking, Advanced Networking, AWS PrivateLink, Update Regions), then redeployed.
- `create` waits until the endpoint is available or `pending-acceptance`; `delete` waits until Vercel removes it; checks run every five seconds. In a non-interactive shell `create` fails and names the missing options.
- Advanced Networking includes one PrivateLink endpoint per project and each Secure Compute network includes one. Each additional endpoint adds a monthly charge, and `create` does not ask you to confirm it.
- Private DNS changes and deletions require approval. In a terminal the CLI previews and asks; in a non-interactive shell pass `--confirm-name` with the full endpoint ID. A mismatch exits `2` and changes nothing. `--yes` still approves but prints a deprecation warning, and agents cannot use `--yes`. Existing deployments keep their previous DNS configuration, so deploy again after a private DNS change. Deleting an endpoint does not delete data in the AWS service; deleting a network endpoint removes the connection for every project using the network.
- JSON output: `context` returns `{ context }`, `list` returns `{ endpoints, pagination: { next } }`, `inspect` returns `{ endpoint }`, and `create` / `update` / `delete` return `{ endpoint, outcome, next }` with `outcome` one of `accepted`, `created`, `updated`, `unchanged`, `deleted`. Endpoint `status` is one of `creating`, `provisioning`, `pending-acceptance`, `available`, `rejected`, `failed`, `deleting`. Errors write one JSON document to stderr with `status`, `reason`, `message`, `data`, `hint`, `next`, `retryable`, `retryAfterMs`, `userActionRequired`. Without `--json`, a write to a pipe prints only the endpoint ID (`list` prints tab-separated values).
- The CLI never retries or rolls back a change. When the outcome is unknown, run `inspect` before repeating the command.
- Release notes (vercel@68.1.0): added `vercel networking privatelink` to manage AWS PrivateLink endpoints for a project or a Secure Compute network.
- Source: https://vercel.com/docs/cli/networking (fetched 2026-12-10)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-10)

## Related

- [link.md](./link.md)
- [deploy.md](./deploy.md)
- [global-options.md](./global-options.md)
