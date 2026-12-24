# cli-amplifygen3

| Name | Description | Path |
| --- | --- | --- |
| access-control-disable | Turn off access control for one or more environments, so their deployments are public again and no sign-in is needed. | [access-control-disable.md](./access-control-disable.md) |
| access-control-edit | Set up the app’s identity provider, or change who can open an environment. | [access-control-edit.md](./access-control-edit.md) |
| access-control-enable | Turn on access control for one or more environments, so visitors must sign in before they can open a deployment. | [access-control-enable.md](./access-control-enable.md) |
| access-control-get | Show the access control setup of an app or of one environment. | [access-control-get.md](./access-control-get.md) |
| access-control-list | List the environments of an app that have access control on, with the identity provider, rule, scope, and status of each. | [access-control-list.md](./access-control-list.md) |
| access-control | Control who can open the deployments of an Amplify app. | [access-control.md](./access-control.md) |
| amplifygen3 | Build, deploy, and manage web apps on Amplify. | [amplifygen3.md](./amplifygen3.md) |
| app-create | Initialize a new Amplify app by resolving an app name, validating AWS credentials, provisioning cloud resources (IAM roles, app creation), and writing an amplify.jsonc configuration file. | [app-create.md](./app-create.md) |
| app-delete | Delete an Amplify app after asking for confirmation. | [app-delete.md](./app-delete.md) |
| app-edit | Display or update app-level settings for an Amplify app. | [app-edit.md](./app-edit.md) |
| app-get | Show an app: its name and ARN, its Git repository and production branch if one is connected, its build settings, its firewall, when it was created and last updated, and each environment with its URL. | [app-get.md](./app-get.md) |
| app-list | List the Amplify apps in your account, with the time each one was last updated. | [app-list.md](./app-list.md) |
| app | Commands for managing Amplify apps. | [app.md](./app.md) |
| backend-gen-types | Emit the TypeScript "Database" type for the backend client SDK by introspecting the backend database’s pg_catalog: the Tables/Views/Functions/Enums/CompositeTypes shape the SDK’s PostgREST query engine consumes. | [backend-gen-types.md](./backend-gen-types.md) |
| backend-info | Print an environment’s backend URL and publishable key: the two values a deployed app receives as AMPLIFY_BACKEND_URL and AMPLIFY_BACKEND_PUBLISHABLE_KEY. | [backend-info.md](./backend-info.md) |
| backend-publishable-key-get | Print one key of a backend branch: its value, status and auth scheme. | [backend-publishable-key-get.md](./backend-publishable-key-get.md) |
| backend-publishable-key-list | List the keys of an environment’s backend branch: id, status and last update time. | [backend-publishable-key-list.md](./backend-publishable-key-list.md) |
| backend-publishable-key-revoke | Revoke a key of a backend branch, after asking for confirmation. | [backend-publishable-key-revoke.md](./backend-publishable-key-revoke.md) |
| backend-publishable-key | Read and revoke the publishable keys of an environment’s backend branch. | [backend-publishable-key.md](./backend-publishable-key.md) |
| backend-restore-window | Show the time range the production branch can be restored to: the earliest and latest points a `backend restore` may target. | [backend-restore-window.md](./backend-restore-window.md) |
| backend-restore | Restore the production branch to a point in time, into a new branch. | [backend-restore.md](./backend-restore.md) |
| backend-resume | Resume the app’s paused backend. | [backend-resume.md](./backend-resume.md) |
| backend-seed | Run seed (data) SQL against the backend database of a cloud environment. | [backend-seed.md](./backend-seed.md) |
| backend-user-create | Create a sign-in user of an environment’s backend branch with an email and a password, as signing up does, without sending a verification email. | [backend-user-create.md](./backend-user-create.md) |
| backend-user-delete | Delete a sign-in user of an environment’s backend branch, by `--id` or `--email`, after asking for confirmation. | [backend-user-delete.md](./backend-user-delete.md) |
| backend-user-edit | Change a sign-in user of an environment’s backend branch, by `--id` or `--email`: its name, its email (`--new-email`), whether the email is verified, or its password. | [backend-user-edit.md](./backend-user-edit.md) |
| backend-user-get | Show one sign-in user of an environment’s backend branch, by `--id` or `--email`: id, email and its verification, name, role, whether the user is banned, and creation and update times. | [backend-user-get.md](./backend-user-get.md) |
| backend-user-list | List the sign-in users of an environment’s backend branch: id, email, whether the email is verified, last update time and name, sorted by email. | [backend-user-list.md](./backend-user-list.md) |
| backend-user | Manage the sign-in users of an environment’s backend branch: `create` one with a password, `list` them, `get`, `edit` or `delete` one by id or email. | [backend-user.md](./backend-user.md) |
| backend | Manage the app’s cloud backend. | [backend.md](./backend.md) |
| branch-delete | Delete a branch of an environment’s backend, after asking for confirmation. | [branch-delete.md](./branch-delete.md) |
| branch-get | Show one branch of an environment’s backend: its ARN, the git branch it was created for, its creation time, its backend URL, its status (`CREATING` while a `backend restore` copies the data in, `READY` once it serves; `FAILED_TO_CREATE`, `PAUSING`, `PAUSED`, `RESUMING` or `DELETING` otherwise), the database capacity and backup retention applied to its database, and its database usage (BCU-hours this month, storage, connections, last use, and when the service sampled them). | [branch-get.md](./branch-get.md) |
| branch-list | List the branches of an environment’s backend. | [branch-list.md](./branch-list.md) |
| branch | Inspect and delete the branches of an app environment’s backend. | [branch.md](./branch.md) |
| cache-purge | Drop the cache entries that have any of the given tags, so the next request for each one rebuilds it from scratch and waits for the result. | [cache-purge.md](./cache-purge.md) |
| cache-revalidate | Mark the cache entries that have any of the given tags as stale. | [cache-revalidate.md](./cache-revalidate.md) |
| cache | Clear or refresh a deployment’s server-side data cache, the cache behind incremental static regeneration (ISR). | [cache.md](./cache.md) |
| create | Initialize a new Amplify app by resolving an app name, validating AWS credentials, provisioning cloud resources (IAM roles, app creation), and writing an amplify.jsonc configuration file. | [create.md](./create.md) |
| db-connect | Open an interactive psql shell against the backend database. | [db-connect.md](./db-connect.md) |
| db-dump | Run pg_dump against the backend database. | [db-dump.md](./db-dump.md) |
| db-inspect | Run one read-only Postgres diagnostic against the backend database and render its rows. | [db-inspect.md](./db-inspect.md) |
| db-lint | Type-check the backend database’s schema. | [db-lint.md](./db-lint.md) |
| db-query | Run a SQL statement against the backend database and render the result set. | [db-query.md](./db-query.md) |
| db-report | Run every read-only Postgres diagnostic against the backend database and write one \<name>.csv per diagnostic into `--output-dir` (default: current directory). | [db-report.md](./db-report.md) |
| db-token | Generate a short-lived password for the backend database and print the connection details so you can connect with your own psql or GUI client: an AWS Sign-In token, the password the branch’s Postgres relay takes. | [db-token.md](./db-token.md) |
| db | Connect to and inspect a cloud environment’s backend database through the branch’s Postgres relay, signed in with an AWS Sign-In token. | [db.md](./db.md) |
| deploy | Deploy your app to an Amplify environment (preview by default). | [deploy.md](./deploy.md) |
| deployment-abort | Stop a gradual rollout that is in progress in an environment and send all traffic back to the previous deployment. | [deployment-abort.md](./deployment-abort.md) |
| deployment-authorize | Authorize a pull request from a forked repository so its preview deployment can build. | [deployment-authorize.md](./deployment-authorize.md) |
| deployment-create | Deploy your app to an Amplify environment (preview by default). | [deployment-create.md](./deployment-create.md) |
| deployment-disable | Remove the branch and pull-request preview URLs that point at a deployment, so they stop serving it. | [deployment-disable.md](./deployment-disable.md) |
| deployment-get | Show details for one deployment: its ID, status, the status reason code and reason when there is one, creation time, commit (for git deployments), the backend branch it ran against (for an app with a backend), the migrations it applied and skipped, environment variables (sensitive values masked), and a deployment URL that reaches this deployment directly, bypassing any traffic split. | [deployment-get.md](./deployment-get.md) |
| deployment-list | List the deployments of an Amplify app, across all environments or for one environment with `--env`. | [deployment-list.md](./deployment-list.md) |
| deployment-promote | Make an earlier deployment the environment’s active deployment, the one its environment URL serves. | [deployment-promote.md](./deployment-promote.md) |
| deployment | Manage the deployments of an Amplify app. | [deployment.md](./deployment.md) |
| domain-add | Add a custom domain to an app. | [domain-add.md](./domain-add.md) |
| domain-edit | Change where a custom domain points. | [domain-edit.md](./domain-edit.md) |
| domain-get | Show one custom domain: its status, the environment it serves or the domain it redirects to, how its DNS is managed, the state of its ownership check and certificate, and the DNS records to set up. | [domain-get.md](./domain-get.md) |
| domain-list | List the domains of an app: its custom domains and the default URL Amplify gives each environment. | [domain-list.md](./domain-list.md) |
| domain-remove | Remove a custom domain from an app, after asking for confirmation. | [domain-remove.md](./domain-remove.md) |
| domain-verify | Check whether a custom domain is active, meaning it is set up and serving. | [domain-verify.md](./domain-verify.md) |
| domain | Manage the custom domains of an Amplify app. | [domain.md](./domain.md) |
| env-create | Add an environment, such as staging or qa, to an Amplify app. | [env-create.md](./env-create.md) |
| env-delete | Delete an environment from an Amplify app, after asking for confirmation. | [env-delete.md](./env-delete.md) |
| env-edit | Change the settings of one environment: its IAM role and permissions, how new deployments roll out, log sampling, its backend auth settings, database size and backup retention, and which Git branches it deploys from. | [env-edit.md](./env-edit.md) |
| env-get | Show one environment: its URL, its active deployment and that deployment’s status, its rollout strategy, its permission mode, the git branches it tracks and which git events deploy it, its firewall log rates, and its backend config. | [env-get.md](./env-get.md) |
| env-list | List the environments of an Amplify app. | [env-list.md](./env-list.md) |
| env | Manage the named environments attached to an Amplify app. | [env.md](./env.md) |
| integration-connect-bedrock | Register Amazon Bedrock as an integration and connect it to an app environment. | [integration-connect-bedrock.md](./integration-connect-bedrock.md) |
| integration-connect-custom | Register an integration that holds the environment variables your app needs to use a resource, such as a queue URL or the URL and key of a third-party service, and connect it to an app environment. | [integration-connect-custom.md](./integration-connect-custom.md) |
| integration-connect-dsql | Register an existing Aurora DSQL cluster as an integration and connect it to an app environment. | [integration-connect-dsql.md](./integration-connect-dsql.md) |
| integration-connect-s3 | Register an existing S3 bucket as an integration and connect it to an app environment. | [integration-connect-s3.md](./integration-connect-s3.md) |
| integration-connect | Connect an integration to one or more environments of an app. | [integration-connect.md](./integration-connect.md) |
| integration-delete | Delete an integration, after asking for confirmation. | [integration-delete.md](./integration-delete.md) |
| integration-disconnect | Disconnect an integration from an app’s environment. | [integration-disconnect.md](./integration-disconnect.md) |
| integration-edit | Change an existing integration. | [integration-edit.md](./integration-edit.md) |
| integration-get | Show one integration: its type, when it was created, the resource it points to, the environment variables it passes to your app (with the deployed name when a prefix renames one), and the environments of each app it is connected to. | [integration-get.md](./integration-get.md) |
| integration-list | List the integrations in your AWS account and Region. | [integration-list.md](./integration-list.md) |
| integration | Manage integrations. | [integration.md](./integration.md) |
| local-backend-add | Add a backend to the app in the current directory: activate the backend block in amplify.jsonc and scaffold the local backend beside it (the migrations/ and .secrets/ directories, an amplify.local.json app file, and a gitignored local database password), then install the backend client SDK when the directory has a package.json. | [local-backend-add.md](./local-backend-add.md) |
| local-backend-seed | Run seed (data) SQL against the local development stack started by `aws amplifygen3 local run`. | [local-backend-seed.md](./local-backend-seed.md) |
| local-backend-user-create | Create a sign-in user of the local stack with an email and a password, as signing up does, without sending a verification email. | [local-backend-user-create.md](./local-backend-user-create.md) |
| local-backend-user-delete | Delete a sign-in user of the local stack, by `--id` or `--email`, after asking for confirmation. | [local-backend-user-delete.md](./local-backend-user-delete.md) |
| local-backend-user-edit | Change a sign-in user of the local stack, by `--id` or `--email`: its name, its email (`--new-email`), whether the email is verified, or its password. | [local-backend-user-edit.md](./local-backend-user-edit.md) |
| local-backend-user-get | Show one sign-in user of the local stack, by `--id` or `--email`: id, email and its verification, name, role, whether the user is banned, and creation and update times. | [local-backend-user-get.md](./local-backend-user-get.md) |
| local-backend-user-list | List the sign-in users of the local stack: id, email, whether the email is verified, last update time and name, sorted by email. | [local-backend-user-list.md](./local-backend-user-list.md) |
| local-backend-user | Manage the sign-in users of the local stack: `create` one with a password, `list` them, `get`, `edit` or `delete` one by id or email. | [local-backend-user.md](./local-backend-user.md) |
| local-backend | Work with the local stack’s backend. | [local-backend.md](./local-backend.md) |
| local-db-connect | Open an interactive psql shell against the local development stack’s Postgres database. | [local-db-connect.md](./local-db-connect.md) |
| local-db-dump | Run pg_dump against the local development stack’s Postgres database. | [local-db-dump.md](./local-db-dump.md) |
| local-db-inspect | Run one read-only Postgres diagnostic against the local development stack and render its rows. | [local-db-inspect.md](./local-db-inspect.md) |
| local-db-lint | Type-check the local development stack’s Postgres schema. | [local-db-lint.md](./local-db-lint.md) |
| local-db-query | Run a SQL statement against the local development stack’s Postgres database and render the result set. | [local-db-query.md](./local-db-query.md) |
| local-db-report | Run every read-only Postgres diagnostic against the local development stack and write one \<name>.csv per diagnostic into `--output-dir` (default: current directory). | [local-db-report.md](./local-db-report.md) |
| local-db-token | Print the connection string for the local development stack’s Postgres database so you can connect with your own psql or GUI client. | [local-db-token.md](./local-db-token.md) |
| local-db | Connect to and inspect the local development stack’s Postgres database. | [local-db.md](./local-db.md) |
| local-destroy | Stop the local development stack and permanently delete ALL local data: the local backend container and its data volume (the database), the Mailpit mail-catcher container with every email it caught, the network the two containers share, and any configuration-check container and network an interrupted `aws amplifygen3 local run` left behind. | [local-destroy.md](./local-destroy.md) |
| local-gen-types | Emit the TypeScript "Database" type for the backend client SDK by introspecting the local development stack’s Postgres schema. | [local-gen-types.md](./local-gen-types.md) |
| local-init | Initialize a new Amplify app in the current directory: write an amplify.jsonc configuration file and, when the backend is active (fullstack), scaffold the local backend (migrations/ and .secrets/ directories, an amplify.local.json app file, and a gitignored local database password). | [local-init.md](./local-init.md) |
| local-logs | Tail the local backend container’s logs via "docker logs". | [local-logs.md](./local-logs.md) |
| local-migration-apply | Apply pending SQL migrations from the migrations/ directory to the local development stack started by `aws amplifygen3 local run`. | [local-migration-apply.md](./local-migration-apply.md) |
| local-migration-create | Scaffold a timestamped SQL migration file under migrations/. | [local-migration-create.md](./local-migration-create.md) |
| local-migration-list | Show applied vs. pending migrations for the local development stack: compares the `migrations/*.sql` files against the migrations the running local stack has applied (via its /mgmt/migrations endpoint). | [local-migration-list.md](./local-migration-list.md) |
| local-migration | Author, apply, and inspect SQL migrations for the local development stack. | [local-migration.md](./local-migration.md) |
| local-reset | Drop ALL local data and replay the migrations from scratch against the local development stack: drops every object in the public schema and clears migration tracking, then replays every `migrations/*.sql`. | [local-reset.md](./local-reset.md) |
| local-run | Start your app locally. | [local-run.md](./local-run.md) |
| local-status | Show the current local app state: the local backend’s name (the app’s name and a hash of this checkout’s path), the local container status, the recorded endpoint, database URL and local console URL, and a per-subsystem health report (gateway, db, auth) when the container is running, plus whether the Mailpit mail catcher that captures local auth email is running: its web UI URL when it is, and when it is not, the backend.auth settings that sign-up or sign-in needs it for. | [local-status.md](./local-status.md) |
| local-stop | Stop the local development stack and the frontend dev server that `aws amplifygen3 local run` started, with everything the dev server spawned. | [local-stop.md](./local-stop.md) |
| local | Run and manage an Amplify app on a local development stack – a single all-in-one Docker container (gateway, Postgres, auth) plus a Mailpit mail-catcher, requiring no cloud endpoint. | [local.md](./local.md) |
| logs-config-edit | Change the log sampling settings of an environment: the percentage of requests recorded in access logs and firewall (AWS WAF) logs, set separately for CloudWatch Logs and Amazon S3, and which requests the firewall logs record. | [logs-config-edit.md](./logs-config-edit.md) |
| logs-config-get | Show the log sampling settings of an environment. | [logs-config-get.md](./logs-config-get.md) |
| logs-config | See or change how much of an environment’s traffic is logged. | [logs-config.md](./logs-config.md) |
| logs-edit | Change the log sampling settings of an environment: the percentage of requests recorded in access logs and firewall (AWS WAF) logs, set separately for CloudWatch Logs and Amazon S3, and which requests the firewall logs record. | [logs-edit.md](./logs-edit.md) |
| logs-get | Print the logs of an environment, or the deployment log of one deployment. | [logs-get.md](./logs-get.md) |
| logs | Read the logs of an Amplify app: runtime, access, firewall, and deployment logs. | [logs.md](./logs.md) |
| migration-list | Show applied vs. pending migrations for the backend of a cloud environment: compares the `migrations/*.sql` files against the migrations the environment’s deployments report applied (the newest deployment with a completed migration run). | [migration-list.md](./migration-list.md) |
| migration | Inspect a cloud environment’s backend migrations. | [migration.md](./migration.md) |
| network-connect | Attach a network connector to an app environment, so the app can reach private resources in the connector’s VPC. | [network-connect.md](./network-connect.md) |
| network-create | Create a network connector for one of your VPCs. | [network-create.md](./network-create.md) |
| network-delete | Delete a network connector, after asking for confirmation. | [network-delete.md](./network-delete.md) |
| network-disconnect | Detach the network connector from an app environment, so the app goes back to sending traffic over the public internet. | [network-disconnect.md](./network-disconnect.md) |
| network-edit | Change the subnets, security groups or operator role of a network connector. | [network-edit.md](./network-edit.md) |
| network-get | Show one network connector: its name, status (with the reason, when there is one), subnets, security groups, and operator role, followed by the environments it is attached to. | [network-get.md](./network-get.md) |
| network-list | List the network connectors in your AWS account and Region, with each connector’s name and status. | [network-list.md](./network-list.md) |
| network | Manage network connectors. | [network.md](./network.md) |
| rollback | Switch an environment back to its previous successful deployment. | [rollback.md](./rollback.md) |
| telemetry-disable | Turn off collection of anonymous usage data for `aws amplifygen3` commands. | [telemetry-disable.md](./telemetry-disable.md) |
| telemetry-enable | Turn on collection of anonymous usage data for `aws amplifygen3` commands. | [telemetry-enable.md](./telemetry-enable.md) |
| telemetry | `aws amplifygen3` commands collect anonymous usage data (command name, duration, exit status, Amplify API operations called, CLI and Python versions, OS platform, AWS region, and the location in the CLI’s code (module, function, line) where an error occurred) to help improve the product. | [telemetry.md](./telemetry.md) |
| templates-scaffold | Write the built-in auth email for each flow to email-templates/\<flow>.html in the current directory: the English email the service sends when the app has no template for that flow (the one-time-code email in one wording for every purpose), so you edit the email your users get today. | [templates-scaffold.md](./templates-scaffold.md) |
| templates-validate | Validate every email-templates/\<flow>.html and email-templates/\<flow>.\<locale>.html in the current directory against its flow’s variable allowlist: each template must reference the flow’s required variables (for example {{resetUrl}}) and no unknown {{placeholder}}, in the body or the {{!subject: …}} line. | [templates-validate.md](./templates-validate.md) |
| templates | Scaffold and validate the HTML templates that override the built-in auth emails, one file per flow at email-templates/\<flow>.html. | [templates.md](./templates.md) |
| var-download | Save the variables of an environment to a local dotenv file, replacing the file if it already exists. | [var-download.md](./var-download.md) |
| var-get | Show the value of one environment variable. | [var-get.md](./var-get.md) |
| var-list | List the environment variables of an environment, sorted by name. | [var-list.md](./var-list.md) |
| var-set | Set one environment variable, replacing it if it already exists. | [var-set.md](./var-set.md) |
| var-unset | Remove one environment variable from one or more environments. | [var-unset.md](./var-unset.md) |
| var-upload | Upload the variables in a local dotenv file to an environment. | [var-upload.md](./var-upload.md) |
| var | Manage the environment variables of an Amplify app environment, including secrets. | [var.md](./var.md) |
