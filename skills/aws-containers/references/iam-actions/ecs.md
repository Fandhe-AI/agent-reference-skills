---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs.html
---

# Amazon Elastic Container Service IAM actions, resources and condition keys (`ecs`)

## Signature / Usage

Use `ecs:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ecs` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition_examples-single-valued-context-keys.html (lines 79-107 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition_examples-single-valued-context-keys.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the IAM User Guide):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "ecs:RunTask",
        "ecs:StartTask"
      ],
      "Resource": [
        "*"
      ],
      "Condition": {
        "StringEquals": {
          "aws:RequestTag/environment": [
            "production",
            "prod-backup"
          ]
        },
        "ArnEquals": {
          "ecs:cluster": [
            "arn:aws:ecs:us-east-1:111122223333:cluster/default1",
            "arn:aws:ecs:us-east-1:111122223333:cluster/default2"
          ]
        }
      }
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ecs:AssociateGatewayWithCluster` | Grants permission to associate an Amazon ECS gateway with a cluster | Write | gateway\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster` |
| `ecs:ContinueServiceDeployment` | Grants permission to continue a paused service deployment | Write | service\*, service-deployment\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}`, `ecs:service` |
| `ecs:CreateCapacityProvider` | Grants permission to create a new capacity provider. Capacity providers are associated with an Amazon ECS cluster and are used in capacity provider strategies to facilitate cluster auto scaling | Write | capacity-provider\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecs:instance-metadata-tags-propagation`, `ecs:propagate-tags`, `ecs:ResourceTag/${TagKey}` |
| `ecs:CreateCluster` | Grants permission to create a new Amazon ECS cluster | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecs:capacity-provider`, `ecs:fargate-ephemeral-storage-kms-key`, `ecs:ResourceTag/${TagKey}` |
| `ecs:CreateDaemon` | Grants permission to create a new daemon in a specified cluster | Write | daemon\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecs:capacity-provider`, `ecs:cluster`, `ecs:daemon-task-definition`, `ecs:enable-ecs-managed-tags`, `ecs:enable-execute-command`, `ecs:propagate-tags`, `ecs:task-cpu`, `ecs:task-memory` |
| `ecs:CreateExpressGatewayService` | Grants permission to create a new Amazon ECS Express Gateway service with cluster and task definition | Write | service\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecs:cluster`, `ecs:enable-ecs-managed-tags`, `ecs:propagate-tags`, `ecs:ResourceTag/${TagKey}`, `ecs:subnet`, `ecs:task-cpu`, `ecs:task-definition`, `ecs:task-memory` |
| `ecs:CreateGateway` | Grants permission to create an Amazon ECS gateway | Write | gateway\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecs:enable-ecs-managed-tags`, `ecs:propagate-tags` |
| `ecs:CreateService` | Grants permission to run and maintain a desired number of tasks from a specified task definition via service creation | Write | service\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecs:auto-assign-public-ip`, `ecs:capacity-provider`, `ecs:cluster`, `ecs:enable-ebs-volumes`, `ecs:enable-ecs-managed-tags`, `ecs:enable-execute-command`, `ecs:enable-service-connect`, `ecs:enable-vpc-lattice`, `ecs:namespace`, `ecs:propagate-tags`, `ecs:ResourceTag/${TagKey}`, `ecs:subnet`, `ecs:task-cpu`, `ecs:task-definition`, `ecs:task-memory` |
| `ecs:CreateTaskSet` | Grants permission to create a new Amazon ECS task set | Write | task-set\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecs:capacity-provider`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}`, `ecs:service`, `ecs:task-definition` |
| `ecs:DeleteAccountSetting` | Grants permission to modify the ARN and resource ID format of a resource for a specified IAM user, IAM role, or the root user for an account. You can specify whether the new ARN and resource ID format are disabled for new resources that are created | Write | not listed | `ecs:account-setting` |
| `ecs:DeleteAttributes` | Grants permission to delete one or more custom attributes from an Amazon ECS resource | Write | container-instance\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:DeleteCapacityProvider` | Grants permission to delete the specified capacity provider | Write | capacity-provider\* | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `ecs:DeleteCluster` | Grants permission to delete the specified cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `ecs:DeleteDaemon` | Grants permission to delete a specified daemon within a cluster | Write | daemon\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster` |
| `ecs:DeleteDaemonTaskDefinition` | Grants permission to delete the specified daemon task definition | Write | daemon-task-definition\* | `aws:ResourceTag/${TagKey}` |
| `ecs:DeleteExpressGatewayService` | Grants permission to delete a specified Express Gateway service | Write | service\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:DeleteGateway` | Grants permission to delete an Amazon ECS gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `ecs:DeleteService` | Grants permission to delete a specified service within a cluster | Write | service\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:DeleteTaskDefinitions` | Grants permission to delete the specified task definitions by family and revision | Write | task-definition\* | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `ecs:DeleteTaskSet` | Grants permission to delete the specified task set | Write | task-set\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}`, `ecs:service` |
| `ecs:DeregisterContainerInstance` | Grants permission to deregister an Amazon ECS container instance from the specified cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `ecs:DeregisterTaskDefinition` | Grants permission to deregister the specified task definition by family and revision | Write | not listed | not listed |
| `ecs:DescribeCapacityProviders` | Grants permission to describe one or more Amazon ECS capacity providers | Read | capacity-provider\* | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `ecs:DescribeClusters` | Grants permission to describes one or more of your clusters | Read | cluster\* | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `ecs:DescribeContainerInstances` | Grants permission to describes Amazon ECS container instances | Read | container-instance\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:DescribeDaemon` | Grants permission to describe the specified daemon running in your cluster | Read | daemon\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster` |
| `ecs:DescribeDaemonDeployments` | Grants permission to describe one or more of your daemon deployments | Read | daemon\*, daemon-deployment\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:daemon` |
| `ecs:DescribeDaemonRevisions` | Grants permission to describe one or more of your daemon revisions | Read | daemon\*, daemon-revision\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:daemon` |
| `ecs:DescribeDaemonTaskDefinition` | Grants permission to describe a daemon task definition | Read | daemon-task-definition\* | `aws:ResourceTag/${TagKey}` |
| `ecs:DescribeExpressGatewayService` | Grants permission to describe the specified Express Gateway service | Read | service\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:DescribeGateway` | Grants permission to describe an Amazon ECS gateway | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `ecs:DescribeGatewayResources` | Grants permission to describe the resources associated with an Amazon ECS gateway | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `ecs:DescribeGatewayRoute` | Grants permission to describe a route for an Amazon ECS gateway | Read | gateway\*, gateway-route\* | `aws:ResourceTag/${TagKey}`, `ecs:gateway` |
| `ecs:DescribeServiceDeployments` | Grants permission to describe one or more of your service deployments | Read | service\*, service-deployment\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}`, `ecs:service` |
| `ecs:DescribeServiceRevisions` | Grants permission to describe one or more of your service revisions | Read | service\*, service-revision\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}`, `ecs:service` |
| `ecs:DescribeServices` | Grants permission to describe the specified services running in your cluster | Read | service\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:DescribeTaskDefinition` | Grants permission to describe a task definition. You can specify a family and revision to find information about a specific task definition, or you can simply specify the family to find the latest ACTIVE revision in that family | Read | not listed | not listed |
| `ecs:DescribeTaskSets` | Grants permission to describe Amazon ECS task sets | Read | task-set\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}`, `ecs:service` |
| `ecs:DescribeTasks` | Grants permission to describe a specified task or tasks | Read | task\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:DisassociateGatewayFromCluster` | Grants permission to disassociate an Amazon ECS gateway from a cluster | Write | gateway\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster` |
| `ecs:DiscoverPollEndpoint` | Grants permission to get an endpoint for the Amazon ECS agent to poll for updates | Write | not listed | not listed |
| `ecs:ExecuteCommand` | Grants permission to run a command remotely on an Amazon ECS container | Write | cluster\*, task\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:container-name`, `ecs:ResourceTag/${TagKey}`, `ecs:task` |
| `ecs:GetTaskProtection` | Grants permission to retrieve the protection status of tasks in an Amazon ECS service | Read | task\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:ListAccountSettings` | Grants permission to list the account settings for an Amazon ECS resource for a specified principal | Read | not listed | not listed |
| `ecs:ListAttributes` | Grants permission to lists the attributes for Amazon ECS resources within a specified target type and cluster | List | cluster\* | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `ecs:ListClusters` | Grants permission to get a list of existing clusters | List | not listed | not listed |
| `ecs:ListContainerInstances` | Grants permission to get a list of container instances in a specified cluster | List | cluster\* | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `ecs:ListDaemonDeployments` | Grants permission to get a list of daemon deployments for a specified daemon | List | daemon\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster` |
| `ecs:ListDaemonTaskDefinitions` | Grants permission to get a list of daemon task definitions that are registered to your account | List | not listed | not listed |
| `ecs:ListDaemons` | Grants permission to get a list of daemons that are running in a specified cluster | List | not listed | `ecs:cluster` |
| `ecs:ListGatewayClusterAssociations` | Grants permission to list the cluster associations for Amazon ECS gateways | List | cluster, gateway\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}`, `ecs:gateway` |
| `ecs:ListGatewayRoutes` | Grants permission to list the routes for an Amazon ECS gateway | List | cluster, gateway, gateway-route, service | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}`, `ecs:gateway`, `ecs:service` |
| `ecs:ListGateways` | Grants permission to list Amazon ECS gateways | List | gateway\* | `aws:ResourceTag/${TagKey}`, `ecs:gateway` |
| `ecs:ListServiceDeployments` | Grants permission to get a list of service deployments for a specified service | List | service\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:ListServices` | Grants permission to get a list of services that are running in a specified cluster | List | not listed | `ecs:cluster` |
| `ecs:ListServicesByNamespace` | Grants permission to get a list of services that are running in a specified AWS Cloud Map Namespace | List | not listed | `ecs:namespace` |
| `ecs:ListTagsForResource` | Grants permission to get a list of tags for the specified resource | Read | capacity-provider, cluster, container-instance, service, task, task-definition, task-set | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `ecs:ListTaskDefinitionFamilies` | Grants permission to get a list of task definition families that are registered to your account (which may include task definition families that no longer have any ACTIVE task definitions) | List | not listed | not listed |
| `ecs:ListTaskDefinitions` | Grants permission to get a list of task definitions that are registered to your account | List | not listed | not listed |
| `ecs:ListTasks` | Grants permission to get a list of tasks for a specified cluster | List | container-instance\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:PutAccountSetting` | Grants permission to modify the ARN and resource ID format of a resource for a specified IAM user, IAM role, or the root user for an account. You can specify whether the new ARN and resource ID format are enabled for new resources that are created. Enabling this setting is required to use new Amazon ECS features such as resource tagging | Write | not listed | `ecs:account-setting` |
| `ecs:PutAccountSettingDefault` | Grants permission to modify the ARN and resource ID format of a resource type for all IAM users on an account for which no individual account setting has been set. Enabling this setting is required to use new Amazon ECS features such as resource tagging | Write | not listed | `ecs:account-setting` |
| `ecs:PutAttributes` | Grants permission to create or update an attribute on an Amazon ECS resource | Write | container-instance\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:PutClusterCapacityProviders` | Grants permission to modify the available capacity providers and the default capacity provider strategy for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `ecs:capacity-provider`, `ecs:ResourceTag/${TagKey}` |
| `ecs:RegisterContainerInstance` | Grants permission to register an EC2 instance into the specified cluster | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecs:ResourceTag/${TagKey}` |
| `ecs:RegisterDaemonTaskDefinition` | Grants permission to register a new daemon task definition from the supplied family and containerDefinitions | Write | daemon-task-definition\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecs:privileged`, `ecs:task-cpu`, `ecs:task-memory` |
| `ecs:RegisterTaskDefinition` | Grants permission to register a new task definition from the supplied family and containerDefinitions | Write | task-definition\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecs:compute-compatibility`, `ecs:privileged`, `ecs:ResourceTag/${TagKey}`, `ecs:task-cpu`, `ecs:task-memory` |
| `ecs:RunTask` | Grants permission to start a task using random placement and the default Amazon ECS scheduler | Write | task-definition\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecs:capacity-provider`, `ecs:cluster`, `ecs:enable-ebs-volumes`, `ecs:enable-execute-command`, `ecs:ResourceTag/${TagKey}`, `ecs:task-cpu`, `ecs:task-memory` |
| `ecs:StartTask` | Grants permission to start a new task from the specified task definition on the specified container instance or instances | Write | task-definition\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecs:cluster`, `ecs:container-instances`, `ecs:enable-ebs-volumes`, `ecs:enable-execute-command`, `ecs:ResourceTag/${TagKey}`, `ecs:task-cpu`, `ecs:task-memory` |
| `ecs:StopServiceDeployment` | Grants permission to stop an ongoing service deployment | Write | service\*, service-deployment\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}`, `ecs:service` |
| `ecs:StopTask` | Grants permission to stop a running task | Write | task\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:SubmitAttachmentStateChanges` | Grants permission to send an acknowledgement that attachments changed states | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `ecs:SubmitContainerStateChange` | Grants permission to send an acknowledgement that a container changed states | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `ecs:SubmitTaskStateChange` | Grants permission to send an acknowledgement that a task changed states | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `ecs:TagResource` | Grants permission to tag the specified resource | Tagging, Write | capacity-provider, cluster, container-instance, daemon, daemon-task-definition, gateway, service, task, task-definition, task-set | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecs:CreateAction`, `ecs:ResourceTag/${TagKey}`, `ecs:cluster` |
| `ecs:UntagResource` | Grants permission to untag the specified resource | Tagging, Write | capacity-provider, cluster, container-instance, daemon, daemon-task-definition, gateway, service, task, task-definition, task-set | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecs:ResourceTag/${TagKey}`, `ecs:cluster` |
| `ecs:UpdateCapacityProvider` | Grants permission to update the specified capacity provider | Write | capacity-provider\* | `aws:ResourceTag/${TagKey}`, `ecs:instance-metadata-tags-propagation`, `ecs:propagate-tags`, `ecs:ResourceTag/${TagKey}` |
| `ecs:UpdateCluster` | Grants permission to modify the configuration or settings to use for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `ecs:fargate-ephemeral-storage-kms-key`, `ecs:ResourceTag/${TagKey}` |
| `ecs:UpdateClusterSettings` | Grants permission to modify the settings to use for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `ecs:UpdateContainerAgent` | Grants permission to update the Amazon ECS container agent on a specified container instance | Write | container-instance\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:UpdateContainerInstancesState` | Grants permission to the user to modify the status of an Amazon ECS container instance | Write | container-instance\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:UpdateDaemon` | Grants permission to modify the parameters of a daemon | Write | daemon\* | `aws:ResourceTag/${TagKey}`, `ecs:capacity-provider`, `ecs:cluster`, `ecs:daemon-task-definition`, `ecs:enable-ecs-managed-tags`, `ecs:enable-execute-command`, `ecs:propagate-tags`, `ecs:task-cpu`, `ecs:task-memory` |
| `ecs:UpdateExpressGatewayService` | Grants permission to modify the parameters of an Express Gateway service | Write | service\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:enable-ecs-managed-tags`, `ecs:propagate-tags`, `ecs:ResourceTag/${TagKey}`, `ecs:subnet`, `ecs:task-cpu`, `ecs:task-definition`, `ecs:task-memory` |
| `ecs:UpdateGateway` | Grants permission to modify the parameters of an Amazon ECS gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}`, `ecs:enable-ecs-managed-tags`, `ecs:propagate-tags` |
| `ecs:UpdateService` | Grants permission to modify the parameters of a service | Write | service\* | `aws:ResourceTag/${TagKey}`, `ecs:auto-assign-public-ip`, `ecs:capacity-provider`, `ecs:cluster`, `ecs:enable-ebs-volumes`, `ecs:enable-ecs-managed-tags`, `ecs:enable-execute-command`, `ecs:enable-service-connect`, `ecs:enable-vpc-lattice`, `ecs:namespace`, `ecs:propagate-tags`, `ecs:ResourceTag/${TagKey}`, `ecs:subnet`, `ecs:task-cpu`, `ecs:task-definition`, `ecs:task-memory` |
| `ecs:UpdateServicePrimaryTaskSet` | Grants permission to modify the primary task set used in a service | Write | service\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:UpdateTaskProtection` | Grants permission to modify the protection status of a task | Write | task\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:UpdateTaskSet` | Grants permission to update the specified task set | Write | task-set\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}`, `ecs:service` |
| `ecs:AllowVendedLogDeliveryForResource` | Grants permission to allow vended log delivery for a specified resource | Permissions management, Write | cluster | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `ecs:Poll` | Grants permission to an agent to connect with the Amazon ECS service to report status and get commands | Write | container-instance\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |
| `ecs:PutSystemLogEvents` | Grants permission to collect system logs from the container instances | Write | cluster\*, container-instance\* | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}`, `ecs:capacity-provider`, `ecs:cluster` |
| `ecs:StartTelemetrySession` | Grants permission to start a telemetry session | Write | container-instance\* | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `capacity-provider` | `arn:${Partition}:ecs:${Region}:${Account}:capacity-provider/${CapacityProviderName}` | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `cluster` | `arn:${Partition}:ecs:${Region}:${Account}:cluster/${ClusterName}` | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `container-instance` | `arn:${Partition}:ecs:${Region}:${Account}:container-instance/${ClusterName}/${ContainerInstanceId}` | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `daemon` | `arn:${Partition}:ecs:${Region}:${Account}:daemon/${ClusterName}/${DaemonName}` | `aws:ResourceTag/${TagKey}`, `ecs:cluster` |
| `daemon-deployment` | `arn:${Partition}:ecs:${Region}:${Account}:daemon-deployment/${ClusterName}/${DaemonName}/${DaemonDeploymentId}` | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:daemon` |
| `daemon-revision` | `arn:${Partition}:ecs:${Region}:${Account}:daemon-revision/${ClusterName}/${DaemonName}/${DaemonRevisionId}` | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:daemon` |
| `daemon-task-definition` | `arn:${Partition}:ecs:${Region}:${Account}:daemon-task-definition/${DaemonTaskDefinitionFamilyName}:${DaemonTaskDefinitionRevisionNumber}` | `aws:ResourceTag/${TagKey}` |
| `gateway` | `arn:${Partition}:ecs:${Region}:${Account}:gateway/${GatewayName}/${GatewayId}` | `aws:ResourceTag/${TagKey}` |
| `gateway-route` | `arn:${Partition}:ecs:${Region}:${Account}:gateway-route/${GatewayName}/${GatewayId}/${RouteId}` | `aws:ResourceTag/${TagKey}`, `ecs:gateway` |
| `service` | `arn:${Partition}:ecs:${Region}:${Account}:service/${ClusterName}/${ServiceName}` | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `service-deployment` | `arn:${Partition}:ecs:${Region}:${Account}:service-deployment/${ClusterName}/${ServiceName}/${ServiceDeploymentId}` | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:service` |
| `service-revision` | `arn:${Partition}:ecs:${Region}:${Account}:service-revision/${ClusterName}/${ServiceName}/${ServiceRevisionId}` | `aws:ResourceTag/${TagKey}`, `ecs:cluster`, `ecs:service` |
| `task` | `arn:${Partition}:ecs:${Region}:${Account}:task/${ClusterName}/${TaskId}` | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `task-definition` | `arn:${Partition}:ecs:${Region}:${Account}:task-definition/${TaskDefinitionFamilyName}:${TaskDefinitionRevisionNumber}` | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |
| `task-set` | `arn:${Partition}:ecs:${Region}:${Account}:task-set/${ClusterName}/${ServiceName}/${TaskSetId}` | `aws:ResourceTag/${TagKey}`, `ecs:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `ecs:CreateAction` | Filters access by the name of a resource-creating API action | String |
| `ecs:ResourceTag/${TagKey}` | Filters access by the tag key-value pairs attached to the resource | String |
| `ecs:account-setting` | Filters access by the Amazon ECS account setting name | String |
| `ecs:auto-assign-public-ip` | Filters access by the public IP assignment configuration of your Amazon ECS task or Amazon ECS service that uses awsvpc network mode | Bool |
| `ecs:capacity-provider` | Filters access by the ARN of an Amazon ECS capacity provider | ArrayOfARN |
| `ecs:cluster` | Filters access by the ARN of an Amazon ECS cluster | ARN |
| `ecs:compute-compatibility` | Filters access by the required compatibilities field provided in the request | ArrayOfString |
| `ecs:container-instances` | Filters access by the ARN of an Amazon ECS container instance | ARN |
| `ecs:container-name` | Filters access by the name of an Amazon ECS container which is defined in the ECS task definition | String |
| `ecs:daemon` | Filters access by the ARN of an Amazon ECS daemon | ARN |
| `ecs:daemon-task-definition` | Filters access by the ARN of an Amazon ECS daemon task definition | ARN |
| `ecs:enable-ebs-volumes` | Filters access by the Amazon ECS managed Amazon EBS volume capability of your ECS task or service | String |
| `ecs:enable-ecs-managed-tags` | Filters access by the enableECSManagedTags configuration of your Amazon ECS task or Amazon ECS service | Bool |
| `ecs:enable-execute-command` | Filters access by the execute-command capability of your Amazon ECS task or Amazon ECS service | String |
| `ecs:enable-service-connect` | Filters access by the enable field value in the Service Connect configuration | String |
| `ecs:enable-vpc-lattice` | Filters access by the VPC lattice capability of your Amazon ECS service | String |
| `ecs:fargate-ephemeral-storage-kms-key` | Filters access by the AWS KMS key id provided in the request | String |
| `ecs:gateway` | Filters access by the ARN of an Amazon ECS gateway | ARN |
| `ecs:instance-metadata-tags-propagation` | Filters access by the instance metadata tags propagation setting of your Amazon ECS capacity provider | Bool |
| `ecs:namespace` | Filters access by the ARN of AWS Cloud Map namespace which is defined in the Service Connect Configuration | ARN |
| `ecs:privileged` | Filters access by the privileged field provided in the request | String |
| `ecs:propagate-tags` | Filters access by the tag propagation configuration of your Amazon ECS task or Amazon ECS service | String |
| `ecs:service` | Filters access by the ARN of an Amazon ECS service | ARN |
| `ecs:subnet` | Filters access by the subnet configuration of your Amazon ECS task or Amazon ECS service that uses awsvpc network mode | ArrayOfString |
| `ecs:task` | Filters access by the ARN of an Amazon ECS task | ARN |
| `ecs:task-cpu` | Filters access by the task cpu, as an integer with 1024 = 1 vCPU, provided in the request | Numeric |
| `ecs:task-definition` | Filters access by the ARN of an Amazon ECS task definition | ARN |
| `ecs:task-memory` | Filters access by the task memory, as an integer representing MiB, provided in the request | Numeric |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateGatewayWithCluster` | not listed | `ecs:AssociateGatewayWithCluster` |
| `ContinueServiceDeployment` | not listed | `ecs:ContinueServiceDeployment` |
| `CreateCapacityProvider` | not listed | `ecs:CreateCapacityProvider`, `ecs:PutClusterCapacityProviders`, `ecs:TagResource`, `iam:PassRole` |
| `CreateCluster` | not listed | `ecs:CreateCluster`, `ecs:TagResource` |
| `CreateDaemon` | not listed | `ecs:CreateDaemon`, `ecs:TagResource`, `iam:PassRole` |
| `CreateExpressGatewayService` | not listed | `ecs:AssociateGatewayWithCluster`, `ecs:CreateCluster`, `ecs:CreateExpressGatewayService`, `ecs:CreateGateway`, `ecs:RegisterTaskDefinition`, `ecs:TagResource`, `iam:PassRole` |
| `CreateGateway` | not listed | `ecs:CreateGateway`, `ecs:TagResource`, `iam:PassRole` |
| `CreateService` | not listed | `ecs:CreateService`, `ecs:TagResource`, `iam:PassRole` |
| `CreateTaskSet` | not listed | `ecs:CreateTaskSet`, `ecs:TagResource`, `iam:PassRole` |
| `DeleteAccountSetting` | not listed | `ecs:DeleteAccountSetting` |
| `DeleteAttributes` | not listed | `ecs:DeleteAttributes` |
| `DeleteCapacityProvider` | not listed | `ecs:DeleteCapacityProvider`, `ecs:PutClusterCapacityProviders` |
| `DeleteCluster` | not listed | `ecs:DeleteCluster` |
| `DeleteDaemon` | not listed | `ecs:DeleteDaemon` |
| `DeleteDaemonTaskDefinition` | not listed | `ecs:DeleteDaemonTaskDefinition` |
| `DeleteExpressGatewayService` | not listed | `ecs:DeleteExpressGatewayService` |
| `DeleteGateway` | not listed | `ecs:DeleteGateway` |
| `DeleteService` | not listed | `ecs:DeleteService` |
| `DeleteTaskDefinitions` | not listed | `ecs:DeleteTaskDefinitions` |
| `DeleteTaskSet` | not listed | `ecs:DeleteTaskSet` |
| `DeregisterContainerInstance` | not listed | `ecs:DeregisterContainerInstance` |
| `DeregisterTaskDefinition` | not listed | `ecs:DeregisterTaskDefinition` |
| `DescribeCapacityProviders` | not listed | `ecs:DescribeCapacityProviders` |
| `DescribeClusters` | not listed | `ecs:DescribeClusters` |
| `DescribeContainerInstances` | not listed | `ecs:DescribeContainerInstances` |
| `DescribeDaemon` | not listed | `ecs:DescribeDaemon` |
| `DescribeDaemonDeployments` | not listed | `ecs:DescribeDaemonDeployments` |
| `DescribeDaemonRevisions` | not listed | `ecs:DescribeDaemonRevisions` |
| `DescribeDaemonTaskDefinition` | not listed | `ecs:DescribeDaemonTaskDefinition` |
| `DescribeExpressGatewayService` | not listed | `ecs:DescribeExpressGatewayService` |
| `DescribeGateway` | not listed | `ecs:DescribeGateway` |
| `DescribeGatewayResources` | not listed | `ecs:DescribeGatewayResources` |
| `DescribeGatewayRoute` | not listed | `ecs:DescribeGatewayRoute` |
| `DescribeServiceDeployments` | not listed | `ecs:DescribeServiceDeployments` |
| `DescribeServiceRevisions` | not listed | `ecs:DescribeServiceRevisions` |
| `DescribeServices` | not listed | `ecs:DescribeServices` |
| `DescribeTaskDefinition` | not listed | `ecs:DescribeTaskDefinition` |
| `DescribeTaskSets` | not listed | `ecs:DescribeTaskSets` |
| `DescribeTasks` | not listed | `ecs:DescribeTasks` |
| `DisassociateGatewayFromCluster` | not listed | `ecs:DisassociateGatewayFromCluster` |
| `DiscoverPollEndpoint` | not listed | `ecs:DiscoverPollEndpoint` |
| `ExecuteCommand` | not listed | `ecs:ExecuteCommand` |
| `GetTaskProtection` | not listed | `ecs:GetTaskProtection` |
| `ListAccountSettings` | not listed | `ecs:ListAccountSettings` |
| `ListAttributes` | not listed | `ecs:ListAttributes` |
| `ListClusters` | not listed | `ecs:ListClusters` |
| `ListContainerInstances` | not listed | `ecs:ListContainerInstances` |
| `ListDaemonDeployments` | not listed | `ecs:ListDaemonDeployments` |
| `ListDaemonTaskDefinitions` | not listed | `ecs:ListDaemonTaskDefinitions` |
| `ListDaemons` | not listed | `ecs:ListDaemons` |
| `ListGatewayClusterAssociations` | not listed | `ecs:ListGatewayClusterAssociations` |
| `ListGatewayRoutes` | not listed | `ecs:ListGatewayRoutes` |
| `ListGateways` | not listed | `ecs:ListGateways` |
| `ListServiceDeployments` | not listed | `ecs:ListServiceDeployments` |
| `ListServices` | not listed | `ecs:ListServices` |
| `ListServicesByNamespace` | not listed | `ecs:ListServicesByNamespace` |
| `ListTagsForResource` | not listed | `ecs:ListTagsForResource` |
| `ListTaskDefinitionFamilies` | not listed | `ecs:ListTaskDefinitionFamilies` |
| `ListTaskDefinitions` | not listed | `ecs:ListTaskDefinitions` |
| `ListTasks` | not listed | `ecs:ListTasks` |
| `PutAccountSetting` | not listed | `ecs:PutAccountSetting` |
| `PutAccountSettingDefault` | not listed | `ecs:PutAccountSettingDefault` |
| `PutAttributes` | not listed | `ecs:PutAttributes` |
| `PutClusterCapacityProviders` | not listed | `ecs:PutClusterCapacityProviders` |
| `RegisterContainerInstance` | not listed | `ecs:RegisterContainerInstance`, `ecs:TagResource` |
| `RegisterDaemonTaskDefinition` | not listed | `ecs:RegisterDaemonTaskDefinition`, `ecs:TagResource`, `iam:PassRole` |
| `RegisterTaskDefinition` | not listed | `ecs:RegisterTaskDefinition`, `ecs:TagResource`, `iam:PassRole` |
| `RunTask` | not listed | `ecs:RunTask`, `ecs:TagResource`, `iam:PassRole` |
| `StartTask` | not listed | `ecs:StartTask`, `ecs:TagResource`, `iam:PassRole` |
| `StopServiceDeployment` | not listed | `ecs:StopServiceDeployment` |
| `StopTask` | not listed | `ecs:StopTask` |
| `SubmitAttachmentStateChanges` | not listed | `ecs:SubmitAttachmentStateChanges` |
| `SubmitContainerStateChange` | not listed | `ecs:SubmitContainerStateChange` |
| `SubmitTaskStateChange` | not listed | `ecs:SubmitTaskStateChange` |
| `TagResource` | not listed | `ecs:TagResource` |
| `UntagResource` | not listed | `ecs:UntagResource` |
| `UpdateCapacityProvider` | not listed | `ecs:PutClusterCapacityProviders`, `ecs:UpdateCapacityProvider`, `iam:PassRole` |
| `UpdateCluster` | not listed | `ecs:UpdateCluster` |
| `UpdateClusterSettings` | not listed | `ecs:UpdateClusterSettings` |
| `UpdateContainerAgent` | not listed | `ecs:UpdateContainerAgent` |
| `UpdateContainerInstancesState` | not listed | `ecs:UpdateContainerInstancesState` |
| `UpdateDaemon` | not listed | `ecs:UpdateDaemon`, `iam:PassRole` |
| `UpdateExpressGatewayService` | not listed | `ecs:AssociateGatewayWithCluster`, `ecs:CreateGateway`, `ecs:RegisterTaskDefinition`, `ecs:UpdateExpressGatewayService`, `iam:PassRole` |
| `UpdateGateway` | not listed | `ecs:UpdateGateway`, `iam:PassRole` |
| `UpdateService` | not listed | `ecs:UpdateService`, `iam:PassRole` |
| `UpdateServicePrimaryTaskSet` | not listed | `ecs:UpdateServicePrimaryTaskSet` |
| `UpdateTaskProtection` | not listed | `ecs:UpdateTaskProtection` |
| `UpdateTaskSet` | not listed | `ecs:UpdateTaskSet` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition_examples-single-valued-context-keys.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition_examples-single-valued-context-keys.md). The policy example in Signature / Usage is copied from this page of the IAM User Guide with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 79-107 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
