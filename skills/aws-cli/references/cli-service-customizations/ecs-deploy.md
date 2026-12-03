---
source: https://docs.aws.amazon.com/cli/latest/reference/ecs/deploy.html
---

# deploy

## Signature / Usage

### Description

Deploys a new task definition to the specified ECS service. Only services that use CodeDeploy for deployments are supported. This command will register a new task definition, update the CodeDeploy appspec with the new task definition revision, create a CodeDeploy deployment, and wait for the deployment to successfully complete. This command will exit with a return code of 255 if the deployment does not succeed within 30 minutes by default or up to 10 minutes more than your deployment group’s configured wait time (max of 6 hours).

### Synopsis

```
  deploy
--service <value>
--task-definition <value>
--codedeploy-appspec <value>
[--cluster <value>]
[--codedeploy-application <value>]
[--codedeploy-deployment-group <value>]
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

`--service` (string) [required]
The short name or full Amazon Resource Name (ARN) of the service to update

`--task-definition` (string) [required]
The file path where your task definition file is located. The format of the file must be the same as the JSON output of:

```bash
aws ecs register-task-definition --generate-cli-skeleton
```

`--codedeploy-appspec` (string) [required]
The file path where your AWS CodeDeploy appspec file is located. The appspec file may be in JSON or YAML format. The `TaskDefinition` property will be updated within the appspec with the newly registered task definition ARN, overwriting any placeholder values in the file.

`--cluster` (string)
The short name or full Amazon Resource Name (ARN) of the cluster that your service is running within. If you do not specify a cluster, the “default” cluster is assumed.

`--codedeploy-application` (string)
The name of the AWS CodeDeploy application to use for the deployment. The specified application must use the ‘ECS’ compute platform. If you do not specify an application, the application name `AppECS-[CLUSTER_NAME]-[SERVICE_NAME]` is assumed.

`--codedeploy-deployment-group` (string)
The name of the AWS CodeDeploy deployment group to use for the deployment. The specified deployment group must be associated with the specified ECS service and cluster. If you do not specify a deployment group, the deployment group name `DgpECS-[CLUSTER_NAME]-[SERVICE_NAME]` is assumed.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/deploy.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecs/deploy.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-service-customizations](./README.md)
- [ecs-monitor-express-gateway-service](./ecs-monitor-express-gateway-service.md)
