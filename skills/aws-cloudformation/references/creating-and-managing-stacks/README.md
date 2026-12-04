# creating-and-managing-stacks

| Name | Description | Path |
| --- | --- | --- |
| Agent setup guide | Configure AI coding agents with the CloudFormation skill and the AWS IaC MCP Server to build and manage infrastructure as code on AWS. | [agent-setup-guide.md](./agent-setup-guide.md) |
| Create a stack from the CloudFormation console | Learn how to create a stack using a wizard-driven interface from the CloudFormation console. | [cfn-console-create-stack.md](./cfn-console-create-stack.md) |
| View stack information from the CloudFormation console | Learn how to view information about your stack from the CloudFormation console. | [cfn-console-view-stack-data-resources.md](./cfn-console-view-stack-data-resources.md) |
| Update your stack template | Learn how to update the CloudFormation template for your stack. | [using-cfn-updating-stacks-get-template.md](./using-cfn-updating-stacks-get-template.md) |
| Understand update behaviors of stack resources | Update an existing CloudFormation stack by submitting a template or input parameters that specify updates to the resources in the stack. | [using-cfn-updating-stacks-update-behaviors.md](./using-cfn-updating-stacks-update-behaviors.md) |
| Update CloudFormation stacks using change sets |  | [using-cfn-updating-stacks-changesets.md](./using-cfn-updating-stacks-changesets.md) |
| Create a change set for a CloudFormation stack | Learn how to create a change set for a running CloudFormation stack. | [using-cfn-updating-stacks-changesets-create.md](./using-cfn-updating-stacks-changesets-create.md) |
| View a change set for a CloudFormation stack | Learn how to view a change set for a CloudFormation stack. | [using-cfn-updating-stacks-changesets-view.md](./using-cfn-updating-stacks-changesets-view.md) |
| Using drift-aware change sets | Use drift-aware change sets to preview and manage the impact of CloudFormation deployments on drifted resources in a safe and predictable manner. | [drift-aware-change-sets.md](./drift-aware-change-sets.md) |
| Execute a change set for a CloudFormation stack | Learn how to execute a change set for a CloudFormation stack. | [using-cfn-updating-stacks-changesets-execute.md](./using-cfn-updating-stacks-changesets-execute.md) |
| Delete a change set for a CloudFormation stack | Learn how to delete a change set for a CloudFormation stack. | [using-cfn-updating-stacks-changesets-delete.md](./using-cfn-updating-stacks-changesets-delete.md) |
| Example change sets for CloudFormation stacks | Discover example change sets for common CloudFormation stack changes. | [using-cfn-updating-stacks-changesets-samples.md](./using-cfn-updating-stacks-changesets-samples.md) |
| Change sets for nested stacks | Learn how to use change sets for nested stacks to execute changes to applications modeled with nested stacks. | [change-sets-for-nested-stacks.md](./change-sets-for-nested-stacks.md) |
| Validate stack deployments | Learn how you can identify and resolve potential deployment issues before executing your CloudFormation change sets, with pre-deployment validation. | [validate-stack-deployments.md](./validate-stack-deployments.md) |
| Update stacks directly | Update a CloudFormation stack directly by submitting a template or input parameters that specify updates to the stack's resources. | [using-cfn-updating-stacks-direct.md](./using-cfn-updating-stacks-direct.md) |
| Cancel a stack update | Cancel an CloudFormation stack update that is in progress to rollback any changes. | [using-cfn-stack-update-cancel.md](./using-cfn-stack-update-cancel.md) |
| Delete a stack from the CloudFormation console |  | [cfn-console-delete-stack.md](./cfn-console-delete-stack.md) |
| View CloudFormation stack events | Learn how to monitor when resources are being created, updated, or deleted, and whether the stack deployment is proceeding as expected. | [view-stack-events.md](./view-stack-events.md) |
| View stack events by operation | Learn how to view stack events grouped by operation to better understand the sequence and scope of changes made to your stack. | [view-stack-events-by-operation.md](./view-stack-events-by-operation.md) |
| View a timeline of a CloudFormation stack deployment | Describes the stack deployment timeline graph, which gives a detailed graphical view into the stack deployment process. | [stack-deployment-timeline-graph.md](./stack-deployment-timeline-graph.md) |
| Understand CloudFormation stack creation events | CloudFormation stacks have multiple events that can be used to coordinate resource provisioning. | [stack-resource-configuration-complete.md](./stack-resource-configuration-complete.md) |
| Monitor the progress of a stack update | Monitor the progress of an CloudFormation stack update by viewing its events. | [using-cfn-updating-stacks-monitor-stack.md](./using-cfn-updating-stacks-monitor-stack.md) |
| Continue rolling back an update | For a stack in the UPDATE_ROLLBACK_FAILED state, fix the error that caused the failure and continue rolling back the update to return the stack to a working state (UPDATE_ROLLBACK_COMPLETE). | [using-cfn-updating-stacks-continueupdaterollback.md](./using-cfn-updating-stacks-continueupdaterollback.md) |
| Determine the cause of a stack failure | Learn how to determine the event that's likely the root cause for a stack failure. | [determine-root-cause-for-stack-failures.md](./determine-root-cause-for-stack-failures.md) |
| Choose how to handle failures when provisioning resources | Discover how to resume provisioning from failure points without rolling back successful resources during iterative application development. | [stack-failure-options.md](./stack-failure-options.md) |
