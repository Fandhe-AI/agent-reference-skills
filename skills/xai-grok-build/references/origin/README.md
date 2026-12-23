# origin

| Name | Description | Path |
| --- | --- | --- |
| Origin overview | Origin, Grok Build's git forge for hosting, syncing, and browsing repositories (early beta) | [overview.md](./overview.md) |
| Install the Origin CLI | Installing, signing in to, and updating the `origin` CLI | [cli-install.md](./cli-install.md) |
| Origin CLI commands | Every `origin` command group with its options and environment variables, except pull requests and stacks | [cli-commands.md](./cli-commands.md) |
| Origin CLI pull request commands | Every `origin pr` subcommand with its options | [cli-pull-requests.md](./cli-pull-requests.md) |
| Origin CLI stack commands | The `origin stack` subcommands for chains of stacked pull requests | [cli-stacks.md](./cli-stacks.md) |
| Create an Origin repository | Creating an empty repository, pushing the first commit, and when to mirror instead | [create-repository.md](./create-repository.md) |
| Mirror a GitHub repository | Mirroring a GitHub repository into Origin, keeping GitHub as the source of truth | [mirror-github.md](./mirror-github.md) |
| Clone, push & pull | Cloning, pushing, and pulling over HTTPS or SSH, and `origin push local` on mirrored repos | [git.md](./git.md) |
| CloneKit in CI (`origin repo clone-fast`) | Using `origin repo clone-fast` instead of `git clone` in Buildkite and GitHub Actions jobs | [clonekit-ci.md](./clonekit-ci.md) |
| Origin pull requests | The pull request tab for opening and reviewing pull requests | [pull-requests.md](./pull-requests.md) |
| Code tours | Guided walkthroughs that group and explain the changes in a pull request | [code-tours.md](./code-tours.md) |
| Browse & search | Browsing files, searching code, and inspecting commit history in the Code tab | [browse.md](./browse.md) |
| Agents and automations on Origin | Using Grok Build Automations and cloud agents to review, change, and push code on Origin | [agents.md](./agents.md) |
| Origin apps | Adding third-party apps from the Origin App Marketplace or building a private app | [apps.md](./apps.md) |
| Build an Origin app | Registering a private app with an Ed25519 signing key and installing it on an owner | [build-app.md](./build-app.md) |
| Publish to the app marketplace | Making a partner app public, submitting it for review, and marketplace listing | [publish-app.md](./publish-app.md) |
| Origin settings | Repository settings and team-wide codebase settings, including notifications | [settings.md](./settings.md) |
| Custom access policies | Named sets of permissions for the codebase, beyond the built-in Read, Write, and Admin policies (preview) | [access-policies.md](./access-policies.md) |
| Origin API overview | The Origin REST API: its groups, purpose, and limits (early beta) | [api-overview.md](./api-overview.md) |
| Origin API: Endpoint Index | Operation names, paths, required scopes, and credential kinds of the Origin REST API | [api-endpoints.md](./api-endpoints.md) |
| Origin API installation and receipts | Sending a workspace admin to the installation URL and verifying the signed installation receipt | [api-installation.md](./api-installation.md) |
| Origin API authentication | Bearer credentials: app JWTs and installation access tokens for apps, and the Origin CLI for users | [api-authentication.md](./api-authentication.md) |
| Origin API scopes | The list of API scopes and the constraints on mirror repositories | [api-scopes.md](./api-scopes.md) |
| Origin API rate limits | The shared per-principal point budget, its one-minute window, and rate limit headers | [api-rate-limits.md](./api-rate-limits.md) |
| Origin API conventions | Pagination, errors, IDs, repository paths, and resource references shared by all endpoints | [api-conventions.md](./api-conventions.md) |
| Origin API check runs | Reporting CI results as check suites and check runs against a commit, and reading them back | [api-check-runs.md](./api-check-runs.md) |
| Origin API webhooks | Signed webhook delivery, at-least-once retries with `webhook-id`, and the event list | [api-webhooks.md](./api-webhooks.md) |
| Origin Migration API | Endpoints for migrating repositories between GitHub and Origin mirrors | [api-migrations.md](./api-migrations.md) |
| Origin Grants API | Binding a principal to a repository or namespace with one permission, and managing those grants | [api-grants.md](./api-grants.md) |
| Acting on behalf of users | Installation user tokens and the user-limited permissions that apply to each request | [api-acting-as-users.md](./api-acting-as-users.md) |
| Origin MCP server | The Origin MCP server endpoint and behavior for repositories and pull requests | [api-mcp.md](./api-mcp.md) |
| Origin MCP tool reference | The tools the Origin MCP server lists, with their JSON Schema parameters | [api-mcp-tools.md](./api-mcp-tools.md) |
| Origin API changelog | Recent changes to the Origin public API, labeled Breaking, Deprecated, Added, Changed, or Removed | [api-changelog.md](./api-changelog.md) |
| Origin CI | Running checks for Origin repositories with origin.ci.ts | [ci.md](./ci.md) |
| Origin CI: get started | A first origin.ci.ts, triggers, checking it and finding results | [ci-getting-started.md](./ci-getting-started.md) |
| Origin CI: choosing jobs | Path-scoped inputs, needs, conditional jobs, packages and concurrency | [ci-choosing-jobs.md](./ci-choosing-jobs.md) |
| Origin CI: inside a job | Images, git checkout, shell semantics, resources and timeouts | [ci-job-environment.md](./ci-job-environment.md) |
| Origin CI: network access | The egress allow list and raw TCP | [ci-network-access.md](./ci-network-access.md) |
| Origin CI: OIDC | Short-lived cloud credentials with OIDC | [ci-oidc.md](./ci-oidc.md) |
| Origin CI: caching and outputs | Caching, outputs, Cloud Agent environments and language version | [ci-caching-and-outputs.md](./ci-caching-and-outputs.md) |
| Origin CI: results and reruns | Checks, logs, reruns | [ci-results-and-reruns.md](./ci-results-and-reruns.md) |
| Origin CI: config reference | Every key an origin.ci.ts can set | [ci-config-reference.md](./ci-config-reference.md) |
| Origin CI: limits | Refused jobs, Docker and size and duration limits | [ci-limits.md](./ci-limits.md) |
| Origin gt CLI | Using the gt CLI with Origin | [gt-cli.md](./gt-cli.md) |
