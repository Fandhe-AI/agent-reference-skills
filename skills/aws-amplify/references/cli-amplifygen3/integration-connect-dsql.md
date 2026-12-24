---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/connect/dsql.html
---

# dsql

## Signature / Usage

### Description

Register an existing Aurora DSQL cluster as an integration and connect it to an app environment. Identify the cluster with `--arn`; it must be in this account. Your app gets PGHOST, PGUSER, PGDATABASE, PGPORT, PGSSLMODE, DSQL_REGION, and DSQL_ADMIN_USER, and its IAM role is allowed to connect to the cluster.

By default the app connects as the ‘admin’ role. To connect as another Postgres role, pass `--database-user`. The role must already exist on the cluster, and you must map it to each connected environment’s IAM role yourself, for example AWS IAM GRANT app_reader TO ‘ROLE_ARN’. Find ROLE_ARN in the EnvironmentRoleArn field of `aws amplifygen3 env get -e ENV --output json`.

### Synopsis

```
  dsql
--name <value>
[--env <value>]
[--app <value>]
[--config <value>]
[--arn <value>]
[--prefix <value>]
[--tags <value>]
[--database-user <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Examples

**Example 1: To connect an Aurora DSQL cluster to an environment**

The following `integration connect dsql` example registers an existing Aurora
DSQL cluster and connects it to an app environment. The cluster must be in this
account.

Your app gets `PGHOST`, `PGUSER`, `PGDATABASE`, `PGPORT`,
`PGSSLMODE`, `DSQL_REGION`, and `DSQL_ADMIN_USER`, and its IAM role is
allowed to connect to the cluster. The variable names are the ones the standard
Postgres client libraries read, so most drivers connect with no extra
configuration.

```bash
aws amplifygen3 integration connect dsql \
    --name app-db \
    --arn arn:aws:dsql:us-west-2:123456789012:cluster/abc123 \
    --app my-app \
    --env preview
```

Output:

```
Created DSQL integration 'app-db'
Connected to preview
```

**Example 2: To connect as a specific Postgres role**

The following `integration connect dsql` example connects as a role other
than the default `admin` role.

```bash
aws amplifygen3 integration connect dsql \
    --name app-db \
    --arn arn:aws:dsql:us-west-2:123456789012:cluster/abc123 \
    --app my-app \
    --env preview \
    --database-user app_reader
```

Output:

```
Created DSQL integration 'app-db'
Connected to preview
```

Register a cluster with the default ‘admin’ role:

```
$ aws amplifygen3 integ connect dsql --name orders-db \
    --arn arn:aws:dsql:us-east-1:123456789012:cluster/abcdefghij0123456789klmnop
```

Connect as a specific Postgres role. The role must already exist and be granted to the environment’s IAM role:

```
$ aws amplifygen3 integ connect dsql --name orders-db \
    --arn arn:aws:dsql:us-east-1:123456789012:cluster/abcdefghij0123456789klmnop \
    --database-user app_reader
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--name` | string, required | — | Name of the integration. Shorthand: -n. |
| `--env` | string | — | Environment to connect the integration to. Repeat the flag for several environments, for example -e preview -e production. Defaults to preview. Shorthand: -e. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |
| `--arn` | string | — | ARN of an existing Aurora DSQL cluster in this account, for example arn:aws:dsql:us-east-1:123456789012:cluster/abcdefghij0123456789klmnop. The cluster must be ACTIVE or IDLE. Required. |
| `--prefix` | string | — | Prefix added to the name of every environment variable the integration passes to your app, so KEY is deployed as PREFIX_KEY. Start with an uppercase letter, then use uppercase letters, digits, and underscores. Two integrations connected to the same environment cannot pass a variable with the same name, so give one of them a prefix. |
| `--tags` | map | — | Tags to add to the integration, for example `--tags team=web,stage=qa`. You can give up to 50 tags. A key is 1 to 128 characters and a value is 0 to 256, using letters (a-z, A-Z), digits, spaces, and \_ . : / = + - @. A key cannot start with aws:. The resource itself is not tagged. Tags cannot be changed after the integration is created.<br>key -> (string)<br>value -> (string)<br>Shorthand Syntax:<br>`KeyName1=string,KeyName2=string`<br>JSON Syntax:<br>`{"string": "string" ...}` |
| `--database-user` | string | — | Postgres role your app connects to the database as. Defaults to ‘admin’. Any other role must already exist and be granted to each environment’s IAM role (see the description). Cannot be changed after the integration is created. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/connect/dsql.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/connect/dsql.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- The source page has 2 `Examples` sections; they are merged under one heading in source order.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [integration-connect-bedrock](./integration-connect-bedrock.md)
- [integration-connect-custom](./integration-connect-custom.md)
- [integration-connect-s3](./integration-connect-s3.md)
