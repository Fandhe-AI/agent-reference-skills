---
source: https://docs.aws.amazon.com/cli/latest/reference/lambda-web/deploy.html
---

# deploy

## Signature / Usage

### Description

Deploys a local HTTP server to an AWS Lambda Web Function. The command creates a Web Function or deploys a new revision to an existing Web Function, applies the requested endpoint configuration, and returns the endpoint URL.

The `deploy` command coordinates API operations for common create and update workflows. For configuration that is not available through `deploy`, such as weighted revision routing or connecting a Web Function to a VPC, use the `aws lambda-web` commands for specific API operations.

### Synopsis

```
  deploy
--name <value>
[--code <value>]
[--hello-world]
[--create]
[--runtime <value>]
[--entry-point <value>]
[--execution-role-arn <value>]
[--bucket-name <value>]
[--env <value>]
[--unset-env <value>]
[--timeout-seconds <value>]
[--max-concurrency-per-environment <value>]
[--kms-key-arn <value>]
[--application-log-level <value>]
[--system-log-level <value>]
[--revision-description <value>]
[--include-hidden-files]
[--force-include <value>]
[--no-wait]
[--activation-timeout <value>]
[--progress-frequency <value>]
[--endpoint-name <value>]
[--endpoint-type <value>]
[--auth-type <value>]
[--auto-deployment-mode <value>]
[--regions <value>]
[--tags <value>]
[--max-environments <value>]
[--rate-limit <value>]
[--description <value>]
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

### Options

`--name` (string) [required]
Name of the Web Function. The name must be between 2 and 64 characters long. It can contain letters, numbers, hyphens (-), and underscores (_). It cannot start or end with a hyphen or underscore.

`--code` (string)
Path to the directory that contains the Web Function source code. This option is required when you create a Web Function unless you use `--hello-world`. When you create a Web Function and omit `--runtime`, the command detects a Node.js or Python project from files such as `package.json` or `requirements.txt`. For an existing Web Function, omit this option to update configuration and reuse the deployed code. With `--hello-world`, the default is `./<name>`.

`--hello-world` (boolean)
Create and deploy a minimal starter application. By default, the starter is a TypeScript HTTP server on `nodejs24.x` that listens on port `3000`. With `--runtime python`, the starter is a Python WSGI application on `python3.15`. Set `LOCAL_PORT` to use a different port for local development. Only `--name` is required.

`--create` (boolean)
Confirm creation of a Web Function or endpoint without a prompt. If you omit this option in an interactive terminal, the command prompts for confirmation. In a non-interactive environment, you must specify this option when creation is required.

`--runtime` (string)
Runtime for the Web Function. Specify a runtime identifier, such as `nodejs24.x` or `python3.15`, or specify `node` or `python` to use the latest version of that runtime. When you create a Web Function and omit this option, the command detects a Python project from its files and otherwise uses `nodejs24.x`. When you update a Web Function, the command reuses its current runtime.

`--entry-point` (string)
Entry point of the application, relative to `--code`. For a Node.js runtime, specify the path to the entry file, which must start the HTTP server. If you omit this option, the command checks the `main` and `exports` fields in `package.json`, then checks common files such as `index.js` and `server.js`. If the entry file is not `index.js`, the command adds an `index.js` wrapper that imports it. To have the runtime load a file directly, set `AWS_LAMBDA_NODEJS_ENTRYPOINT` with `--env` instead. For a Python runtime, specify the application object as `module:object`, as you would for uvicorn or gunicorn (for example, `app.main:app`), optionally prefixed with `asgi:` or `wsgi:`, or specify the path to a `.py` file. If you omit this option, the command checks common modules such as `main.py` and `app.py` and Django projects. The default is `main:app`. For another entry point, the command sets `AWS_LAMBDA_PYTHON_ENTRYPOINT` on the revision. Do not use `--entry-point` together with `AWS_LAMBDA_NODEJS_ENTRYPOINT` or `AWS_LAMBDA_PYTHON_ENTRYPOINT`.

`--execution-role-arn` (string)
Amazon Resource Name (ARN) of an AWS Identity and Access Management (AWS IAM) execution role. When you create a Web Function and omit this option, the command creates a role named `awscli-lambdaweb-<name>` that can write logs only to the Web Function’s own log groups. When you update a Web Function and omit this option, the command reuses its current role.

`--bucket-name` (string)
Name of an existing Amazon Simple Storage Service (Amazon S3) bucket for the deployment package. If you omit this option, the command uses a managed bucket named `awscli-lambdaweb-<account-id>-<region>-an`.

`--env` (string)
Environment variable in `KEY=VALUE` format. To specify multiple variables, repeat this option for each variable. For example, `--env KEY1=VALUE1 --env KEY2=VALUE2`. For an existing Web Function, the command adds or replaces the specified keys and preserves other variables. To remove a variable, use `--unset-env`. To select the entry point that the runtime loads, set `AWS_LAMBDA_NODEJS_ENTRYPOINT` (Node.js) or `AWS_LAMBDA_PYTHON_ENTRYPOINT` (Python) with this option. Do not use these variables with `--entry-point`.

`--unset-env` (string)
Name of an environment variable to remove from an existing Web Function. You can specify this option multiple times. The command applies this option after `--env`, so removal takes precedence when you specify the same key with both options. This option has no effect when you create a Web Function.

`--timeout-seconds` (integer)
Maximum amount of time, in seconds, that the Web Function can run. When you update a Web Function and omit this option, the command reuses its current timeout.

`--max-concurrency-per-environment` (integer)
Maximum number of concurrent requests that each execution environment can process. When you update a Web Function and omit this option, the command reuses its current value.

`--kms-key-arn` (string)
ARN of the AWS Key Management Service (AWS KMS) key that encrypts the Web Function revision’s code and environment variables. This key doesn’t encrypt the deployment package in Amazon S3. When you update a Web Function and omit this option, the command reuses its current AWS KMS key.

`--application-log-level` (string)
Minimum log level for application logs. When you update a Web Function and omit this option, the command reuses its current application log level.

> Possible values:

> - `TRACE`
> - `DEBUG`
> - `INFO`
> - `WARN`
> - `ERROR`
> - `FATAL`

`--system-log-level` (string)
Minimum log level for system logs. When you update a Web Function and omit this option, the command reuses its current system log level.

> Possible values:

> - `DEBUG`
> - `INFO`
> - `WARN`

`--revision-description` (string)
Description for the revision.

`--include-hidden-files` (boolean)
Include hidden files and directories in the deployment package. The command includes these build and runtime paths even when you omit this option: `.next/`, `.nuxt/`, `.svelte-kit/`, `.output/`, `.prisma/`, `.yarn/`, `.pnp.cjs`, `.pnp.data.json`, `.pnp.loader.mjs`, `.pnp.js`. The command still excludes entries that match these patterns: `.git/`, `.svn/`, `.hg/`, `__pycache__/`, `node_modules/.cache/`, `.aws-sam/`, `.terraform/`, `.aws/`, `.ssh/`, `.DS_Store`, `*.pyc`, `*.pem`, `*.key`, `id_rsa*`, `.env`, `.env.*`, `.npmrc`, `.netrc`. You can use `--force-include` to include an exact file, but it does not override directory exclusions.

`--force-include` (string)
Path to a regular file, relative to `--code`, to include when the command would otherwise exclude it. To include multiple files, repeat this option. To include a file from a hidden directory, also use `--include-hidden-files`. This option cannot include symlinks or files inside an excluded directory. Verify that each file does not contain credentials or other secrets. Use AWS Secrets Manager for runtime secrets.

`--no-wait` (boolean)
Return without waiting for endpoint activation. When you create a Web Function, the initial endpoint is included in the request. When you update a Web Function and request an endpoint change, the command waits for the revision to become `Active`, submits the endpoint change, and then returns.

`--activation-timeout` (integer)
Maximum time, in seconds, to wait for activation. Default: 600.

`--progress-frequency` (integer)
Interval, in seconds, between progress messages while the command waits for activation. Default: 5.

`--endpoint-name` (string)
Name of the endpoint to deploy. When you create a Web Function, the default is `dev`. For an existing Web Function, the command updates the named endpoint or creates it after confirmation.

`--endpoint-type` (string)
Type of endpoint to create. When you create an endpoint and omit this option, the command uses `HomeRegion`. After you create an endpoint, you cannot change its type. You can create another endpoint with a different type.

> Possible values:

> - `HomeRegion`
> - `MultiRegion`
> - `PerRegion`

`--auth-type` (string)
Authorization type for the endpoint. When you create an endpoint and omit this option, the command uses `ApplicationManaged`. When you update an endpoint and omit this option, the command preserves its current authorization type.

> Possible values:

> - `ApplicationManaged`
> - `IamAuth`

`--auto-deployment-mode` (string)
Automatic deployment mode for the endpoint. The default for a `HomeRegion` endpoint is `LatestRevision`. `MultiRegion` and `PerRegion` endpoints use `Disabled`. `LatestRevision` serves the newest revision. `Disabled` serves the configured revision weights. For an existing endpoint, omit this option to preserve its current mode.

> Possible values:

> - `LatestRevision`
> - `Disabled`

`--regions` (string)
Comma-separated list of AWS Region codes for a `MultiRegion` or `PerRegion` endpoint. For example, `--endpoint-type MultiRegion --regions us-east-1,us-west-2`. Include at least one AWS Region other than the home Region. For a `HomeRegion` endpoint, omit this option or specify only the home Region. The `--region` option or your AWS CLI configuration determines the home Region where the CLI sends the deploy request. You cannot change the AWS Regions after the endpoint is created.

`--tags` (string)
Tag in `KEY=VALUE` format to apply to the Web Function. To specify multiple tags, repeat this option for each tag. For example, `--tags KEY1=VALUE1 --tags KEY2=VALUE2`. When you update a Web Function, the command adds or replaces the specified tags and preserves tags with other keys. To remove tags, use `aws lambda-web untag-resource` with the Web Function ARN and `--tag-keys`.

`--max-environments` (integer)
Maximum number of concurrent execution environments for the endpoint. When you update an existing endpoint, omit this option to preserve its current value.

`--rate-limit` (integer)
Maximum number of requests per second for the endpoint. The supported values and effective limit can vary by AWS account or AWS Region. When you update an existing endpoint, omit this option to preserve its current value.

`--description` (string)
Description for the endpoint. For an existing endpoint, the command updates the description when this value differs from the current description.

### Examples

**Example 1: To create and deploy a starter application**

The following `deploy` example creates a TypeScript starter in `./my-app`
and deploys it. The command creates or reuses an Amazon Simple Storage Service
(Amazon S3) deployment bucket and an AWS Identity and Access Management (IAM)
execution role. It then creates the Web Function and endpoint. The target path
can be new or can identify an existing empty directory.

```bash
aws lambda-web deploy \
    --name my-app \
    --hello-world
```

Output:

```
https://a1b2c3d4e5.x9y.lambda-web.us-west-2.on.aws
Console: https://us-west-2.console.aws.amazon.com/lambda/home#/web-functions/my-app
```

For more information, see [Creating a Lambda Web Function](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-create.html) in the *AWS Lambda Developer Guide*.

**Example 2: To create a Web Function from existing source code**

The following `deploy` example creates a Web Function from an existing HTTP
server. The `--create` option skips the confirmation prompt. If you omit
`--bucket-name` or `--execution-role-arn`, the command creates or reuses
the deployment bucket and execution role as needed.

```bash
aws lambda-web deploy \
    --name my-app \
    --code ./app \
    --create
```

Output:

```
https://a1b2c3d4e5.x9y.lambda-web.us-west-2.on.aws
Console: https://us-west-2.console.aws.amazon.com/lambda/home#/web-functions/my-app
```

For more information, see [Creating a Lambda Web Function](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-create.html) in the *AWS Lambda Developer Guide*.

**Example 3: To deploy new source code**

The following `deploy` example deploys a revision to an existing Web
Function and updates its endpoint.

```bash
aws lambda-web deploy \
    --name my-app \
    --code ./app
```

Output:

```
https://a1b2c3d4e5.x9y.lambda-web.us-west-2.on.aws
Console: https://us-west-2.console.aws.amazon.com/lambda/home#/web-functions/my-app
```

For more information, see [Deploying Web Functions](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-deploying.html) in the *AWS Lambda Developer Guide*.

**Example 4: To deploy source code with environment variables**

The following `deploy` example deploys new source code and adds or replaces
two application environment variables.

```bash
aws lambda-web deploy \
    --name my-app \
    --code ./app \
    --env APP_ENV=staging \
    --env FEATURE_FLAG=on
```

Output:

```
https://a1b2c3d4e5.x9y.lambda-web.us-west-2.on.aws
Console: https://us-west-2.console.aws.amazon.com/lambda/home#/web-functions/my-app
```

For more information, see [Environment variables](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-revisions-env-vars.html) in the *AWS Lambda Developer Guide*.

**Example 5: To update configuration without uploading source code**

The following `deploy` example updates an environment variable and the
request timeout. Because the command omits `--code`, it reuses the deployed
source code.

```bash
aws lambda-web deploy \
    --name my-app \
    --env APP_ENV=production \
    --timeout-seconds 60
```

Output:

```
https://a1b2c3d4e5.x9y.lambda-web.us-west-2.on.aws
Console: https://us-west-2.console.aws.amazon.com/lambda/home#/web-functions/my-app
```

For more information, see [Configuring Lambda Web Functions](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-configuration.html) in the *AWS Lambda Developer Guide*.

**Example 6: To create another endpoint**

The following `deploy` example creates a `staging` endpoint for an
existing Web Function and reuses its deployed source code. The `--create`
option skips the confirmation prompt.

```bash
aws lambda-web deploy \
    --name my-app \
    --endpoint-name staging \
    --create
```

Output:

```
https://f6g7h8i9j0.x9y.lambda-web.us-west-2.on.aws
Console: https://us-west-2.console.aws.amazon.com/lambda/home#/web-functions/my-app
```

For more information, see [Lambda Web Function endpoints](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-endpoints.html) in the *AWS Lambda Developer Guide*.

**Example 7: To create a MultiRegion endpoint**

The following `deploy` example creates a `MultiRegion` endpoint in two AWS
Regions for an existing Web Function and reuses its deployed source code. The
`--create` option skips the confirmation prompt.

```bash
aws lambda-web deploy \
    --name my-app \
    --endpoint-name global \
    --endpoint-type MultiRegion \
    --regions us-east-1,us-west-2 \
    --create
```

Output:

```
https://k1l2m3n4o5.lambda-web.global.on.aws
Console: https://us-west-2.console.aws.amazon.com/lambda/home#/web-functions/my-app
```

For more information, see [Multi-Region deployment](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-endpoint-replication.html) in the *AWS Lambda Developer Guide*.

**Example 8: To deploy a built entry file with its dependencies**

The following `deploy` example packages the project root and uses
`dist/index.js` as the entry file. Using `--code .` instead of
`--code ./dist` includes dependencies such as `node_modules` that are
outside the output directory. The command does not bundle the application.

If you omit `--entry-point`, the command checks the `main` and `exports`
fields in `package.json`, then checks common entry files.

```bash
aws lambda-web deploy \
    --name my-app \
    --code . \
    --entry-point dist/index.js
```

Output:

```
https://a1b2c3d4e5.x9y.lambda-web.us-west-2.on.aws
Console: https://us-west-2.console.aws.amazon.com/lambda/home#/web-functions/my-app
```

For more information, see [Web Function deployment package](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-configuration-deployment-package.html) in the *AWS Lambda Developer Guide*.

**Example 9: To select the entry file with an environment variable**

The following `deploy` example sets `AWS_LAMBDA_NODEJS_ENTRYPOINT` so that
the runtime loads `src/server.mjs` directly. Do not use
`AWS_LAMBDA_NODEJS_ENTRYPOINT` and `--entry-point` together.

```bash
aws lambda-web deploy \
    --name my-app \
    --code ./app \
    --env AWS_LAMBDA_NODEJS_ENTRYPOINT=src/server.mjs
```

Output:

```
https://a1b2c3d4e5.x9y.lambda-web.us-west-2.on.aws
Console: https://us-west-2.console.aws.amazon.com/lambda/home#/web-functions/my-app
```

For more information, see [Environment variables](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-revisions-env-vars.html) in the *AWS Lambda Developer Guide*.

**Example 10: To create and deploy a Python starter application**

The following `deploy` example creates a Python starter in `./my-api` and
deploys it with the `python3.15` runtime. The starter exposes a WSGI
application object named `app` in `main.py`. Lambda imports `main:app`
and serves it, so there is no server to configure.

```bash
aws lambda-web deploy \
    --name my-api \
    --hello-world \
    --runtime python
```

Output:

```
https://a1b2c3d4e5.x9y.lambda-web.us-west-2.on.aws
Console: https://us-west-2.console.aws.amazon.com/lambda/home#/web-functions/my-api
```

For more information, see [Creating a Lambda Web Function](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-create.html) in the *AWS Lambda Developer Guide*.

**Example 11: To deploy a Python application with its dependencies**

The following `deploy` example deploys a FastAPI application. Web Functions
run on `arm64`, and `deploy` does not install dependencies, so install
them into the project directory for that platform first. Use `uv` or
`pip`. When you create a Web Function and omit `--runtime`, the command
detects a Python project from files such as `requirements.txt` or
`main.py`.

```
uv pip install -r requirements.txt --target . \
    --python-platform aarch64-manylinux_2_34 --python-version 3.15
aws lambda-web deploy \
    --name my-api \
    --code . \
    --runtime python \
    --create
```

Output:

```
https://a1b2c3d4e5.x9y.lambda-web.us-west-2.on.aws
Console: https://us-west-2.console.aws.amazon.com/lambda/home#/web-functions/my-api
```

For more information, see [Web Function deployment package](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-configuration-deployment-package.html) in the *AWS Lambda Developer Guide*.

**Example 12: To deploy a Python application with a different entry point**

The following `deploy` example deploys a Django project whose application
object is `application` in `mysite/asgi.py`. Specify the entry point as
`module:object`, as you would for uvicorn or gunicorn. The command sets
`AWS_LAMBDA_PYTHON_ENTRYPOINT` on the revision. To require a specific
interface, set `--env AWS_LAMBDA_PYTHON_ENTRYPOINT=wsgi:mysite.wsgi:application`
instead of `--entry-point`. Add the endpoint domain to `ALLOWED_HOSTS` in
the Django settings, and to `CSRF_TRUSTED_ORIGINS` if forms post to the
application. Otherwise, Django returns HTTP 400 responses.

```bash
aws lambda-web deploy \
    --name my-site \
    --code . \
    --entry-point mysite.asgi:application
```

Output:

```
https://a1b2c3d4e5.x9y.lambda-web.us-west-2.on.aws
Console: https://us-west-2.console.aws.amazon.com/lambda/home#/web-functions/my-site
```

For more information, see [Environment variables](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-revisions-env-vars.html) in the *AWS Lambda Developer Guide*.

These examples use `us-west-2` as the AWS Region for deployment. The command
selects the AWS Region from `--region`, the `AWS_DEFAULT_REGION` environment
variable, or your AWS CLI configuration. You can use a different AWS Region.
Endpoint and console URLs reflect the AWS Region used for the deployment. A
`MultiRegion` endpoint uses the global endpoint domain. The endpoint
identifiers are fictitious and do not identify live resources.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda-web/deploy.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda-web/deploy.md; AWS CLI v2 command reference; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- The source states that when `--auth-type` is omitted on creation the command uses `ApplicationManaged`; on update the current authorization type is preserved. Check the endpoint's authorization before deploying.
- Lambda and Lambda Web API operations are covered by `aws-lambda`; this is unrelated to `cloudflare-workers`, `vercel` and `gcp-run`.

## Related

- [cli-service-customizations](./README.md)
- [lambda-wizard-new-function](./lambda-wizard-new-function.md)
