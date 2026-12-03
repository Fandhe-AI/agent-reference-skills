# cli-service-customizations

| Name | Description | Path |
| --- | --- | --- |
| agent-registry install-skill | Downloads a skill from a registry, verifies it against the SHA-256 digest published on the record, and extracts it into the skills folder of every detected AI coding agent, the agent named by `--agent`, or `--target-directory`. | [agent-registry-install-skill.md](./agent-registry-install-skill.md) |
| agent-registry list-skills | Lists the skills a registry offers: the name, record id, description and version of each of its `SKILL` records, read with `ListDiscoverableRegistryRecords`, and in `installedFor` the AI coding agents it is installed for. | [agent-registry-list-skills.md](./agent-registry-list-skills.md) |
| agent-registry sign-out | Signs out of registries that use a custom JWT authorizer. | [agent-registry-sign-out.md](./agent-registry-sign-out.md) |
| agent-registry uninstall-skill | Uninstalls a skill installed with `install-skill` from the skills folder of every detected AI coding agent, the agent named by `--agent`, or `--target-directory`. | [agent-registry-uninstall-skill.md](./agent-registry-uninstall-skill.md) |
| cloudformation deploy | Deploys the specified AWS CloudFormation template by creating and then executing a change set. | [cloudformation-deploy.md](./cloudformation-deploy.md) |
| cloudformation package | Packages the local artifacts (local paths) that your AWS CloudFormation template references. | [cloudformation-package.md](./cloudformation-package.md) |
| cloudfront sign | Sign a given url. | [cloudfront-sign.md](./cloudfront-sign.md) |
| cloudfront sign-cookies | Generate CloudFront signed cookies for a given resource. | [cloudfront-sign-cookies.md](./cloudfront-sign-cookies.md) |
| cloudtrail validate-logs | Validates CloudTrail logs for a given period of time. | [cloudtrail-validate-logs.md](./cloudtrail-validate-logs.md) |
| cloudtrail verify-query-results | Validates CloudTrail Lake query’s export files. | [cloudtrail-verify-query-results.md](./cloudtrail-verify-query-results.md) |
| codeartifact login | Sets up the idiomatic tool for your package format to use your CodeArtifact repository. | [codeartifact-login.md](./codeartifact-login.md) |
| codecommit credential-helper | Provides a SigV4 compatible user name and password for git smart HTTP. These commands are consumed by git and should not be used directly. | [codecommit-credential-helper.md](./codecommit-credential-helper.md) |
| codecommit credential-helper get | Gets a username SigV4 credential pair based on protocol, host and path provided from standard in. | [codecommit-credential-helper-get.md](./codecommit-credential-helper-get.md) |
| configservice get-status | Reports the status of all of configuration recorders and delivery channels. | [configservice-get-status.md](./configservice-get-status.md) |
| configservice subscribe | Subscribes user to AWS Config by creating an AWS Config delivery channel and configuration recorder to track AWS resource configurations. | [configservice-subscribe.md](./configservice-subscribe.md) |
| datapipeline list-runs | Lists the times the specified pipeline has run. | [datapipeline-list-runs.md](./datapipeline-list-runs.md) |
| deploy deregister | Removes any tags from the on-premises instance; deregisters the on-premises instance from AWS CodeDeploy; and, unless requested otherwise, deletes the IAM user for the on-premises instance. | [deploy-deregister.md](./deploy-deregister.md) |
| deploy install | Configures and installs the AWS CodeDeploy Agent on the on-premises instance. | [deploy-install.md](./deploy-install.md) |
| deploy push | Bundles and uploads to Amazon Simple Storage Service (Amazon S3) an application revision, which is a zip archive file that contains deployable content and an accompanying Application Specification file (AppSpec file). | [deploy-push.md](./deploy-push.md) |
| deploy register | Creates an IAM user for the on-premises instance, if not provided, and saves the user’s credentials to an on-premises instance configuration file; registers the on-premises instance with AWS CodeDeploy; and optionally adds tags to the on-premises instance. | [deploy-register.md](./deploy-register.md) |
| deploy uninstall | Uninstalls the AWS CodeDeploy Agent from the on-premises instance. | [deploy-uninstall.md](./deploy-uninstall.md) |
| dlm create-default-role | Creates the default IAM role which will be used by Lifecycle service. | [dlm-create-default-role.md](./dlm-create-default-role.md) |
| dsql generate-db-connect-admin-auth-token | Generates an Admin authorization token used to connect to a DSQL database with IAM credentials. | [dsql-generate-db-connect-admin-auth-token.md](./dsql-generate-db-connect-admin-auth-token.md) |
| dsql generate-db-connect-auth-token | Generates an authorization token used to connect to a DSQL database with IAM credentials. | [dsql-generate-db-connect-auth-token.md](./dsql-generate-db-connect-auth-token.md) |
| dynamodb wizard | Interactive command for creating and configuring AWS resources. | [dynamodb-wizard.md](./dynamodb-wizard.md) |
| dynamodb wizard new-table | Wizard that creates a new Amazon DynamoDB table. | [dynamodb-wizard-new-table.md](./dynamodb-wizard-new-table.md) |
| ec2-instance-connect open-tunnel | Opens a websocket tunnel to the specified EC2 Instance or IP address. | [ec2-instance-connect-open-tunnel.md](./ec2-instance-connect-open-tunnel.md) |
| ec2-instance-connect ssh | Connect to your EC2 instance using your OpenSSH client. | [ec2-instance-connect-ssh.md](./ec2-instance-connect-ssh.md) |
| ecr-public get-login-password | Gets a password for logging in to an Amazon ECR public registry, for use with `docker login --password-stdin`. | [ecr-public-get-login-password.md](./ecr-public-get-login-password.md) |
| ecr get-login-password | Gets a password for logging in to an Amazon ECR registry, for use with `docker login --password-stdin`. | [ecr-get-login-password.md](./ecr-get-login-password.md) |
| ecs deploy | Deploys a new task definition to the specified ECS service. | [ecs-deploy.md](./ecs-deploy.md) |
| ecs monitor-express-gateway-service | Monitors the progress of resource creation for an ECS Express Gateway Service. | [ecs-monitor-express-gateway-service.md](./ecs-monitor-express-gateway-service.md) |
| eks get-token | Get a token for authentication with an Amazon EKS cluster. | [eks-get-token.md](./eks-get-token.md) |
| eks update-kubeconfig | Configures kubectl so that you can connect to an Amazon EKS cluster. | [eks-update-kubeconfig.md](./eks-update-kubeconfig.md) |
| emr-containers create-role-associations | Creates role associations of given IAM role with EMR service accounts such that it can be used with Amazon EMR on EKS with the given namespace from the given EKS cluster. | [emr-containers-create-role-associations.md](./emr-containers-create-role-associations.md) |
| emr-containers delete-role-associations | Deletes role associations of given IAM role with EMR service accounts such that it will be removed from Amazon EMR on EKS with the given namespace from the given EKS cluster. | [emr-containers-delete-role-associations.md](./emr-containers-delete-role-associations.md) |
| emr-containers update-role-trust-policy | Updates the trust policy of given IAM role such that it can be used with Amazon EMR on EKS with the given namespace from the given EKS cluster. | [emr-containers-update-role-trust-policy.md](./emr-containers-update-role-trust-policy.md) |
| emr add-steps | Add a list of steps to a cluster. | [emr-add-steps.md](./emr-add-steps.md) |
| emr create-cluster (part 1 of 3) | Creates an Amazon EMR cluster with the specified configurations. | [emr-create-cluster-part-1.md](./emr-create-cluster-part-1.md) |
| emr create-cluster (part 2 of 3) | Creates an Amazon EMR cluster with the specified configurations. | [emr-create-cluster-part-2.md](./emr-create-cluster-part-2.md) |
| emr create-cluster (part 3 of 3) | Creates an Amazon EMR cluster with the specified configurations. | [emr-create-cluster-part-3.md](./emr-create-cluster-part-3.md) |
| emr create-default-roles | Creates the default IAM role EMR_EC2_DefaultRole and EMR_DefaultRole which can be used when creating the cluster using the create-cluster command. | [emr-create-default-roles.md](./emr-create-default-roles.md) |
| emr create-hbase-backup | Creates a HBase backup in S3. | [emr-create-hbase-backup.md](./emr-create-hbase-backup.md) |
| emr disable-hbase-backups | Add a step to disable automated HBase backups. | [emr-disable-hbase-backups.md](./emr-disable-hbase-backups.md) |
| emr get | Get file from master node. | [emr-get.md](./emr-get.md) |
| emr install-applications | Installs applications on a running cluster. | [emr-install-applications.md](./emr-install-applications.md) |
| emr modify-cluster-attributes | Modifies the cluster attributes ‘visible-to-all-users’,  ‘termination-protected’ and ‘unhealthy-node-replacement’. | [emr-modify-cluster-attributes.md](./emr-modify-cluster-attributes.md) |
| emr put | Put file onto the master node. | [emr-put.md](./emr-put.md) |
| emr restore-from-hbase-backup | Restores HBase from S3. | [emr-restore-from-hbase-backup.md](./emr-restore-from-hbase-backup.md) |
| emr schedule-hbase-backup | Adds a step to schedule automated HBase backup. | [emr-schedule-hbase-backup.md](./emr-schedule-hbase-backup.md) |
| emr socks | Create a socks tunnel on port 8157 from your machine to the master. | [emr-socks.md](./emr-socks.md) |
| emr ssh | SSH into master node of the cluster. | [emr-ssh.md](./emr-ssh.md) |
| emr terminate-clusters | Shuts down one or more clusters, each specified by cluster ID. | [emr-terminate-clusters.md](./emr-terminate-clusters.md) |
| events wizard | Interactive command for creating and configuring AWS resources. | [events-wizard.md](./events-wizard.md) |
| events wizard new-rule | This wizard will create a new EventBridge rule with target | [events-wizard-new-rule.md](./events-wizard-new-rule.md) |
| iam wizard | Interactive command for creating and configuring AWS resources. | [iam-wizard.md](./iam-wizard.md) |
| iam wizard new-role | This wizard will create a new IAM role for you | [iam-wizard-new-role.md](./iam-wizard-new-role.md) |
| lambda-web deploy | Deploys a local HTTP server to an AWS Lambda Web Function. | [lambda-web-deploy.md](./lambda-web-deploy.md) |
| lambda wizard | Interactive command for creating and configuring AWS resources. | [lambda-wizard.md](./lambda-wizard.md) |
| lambda wizard new-function | This wizard will create a new AWS Lambda function for you | [lambda-wizard-new-function.md](./lambda-wizard-new-function.md) |
| lightsail push-container-image | Push container image for use in a service deployment. | [lightsail-push-container-image.md](./lightsail-push-container-image.md) |
| logs tail | Tails the logs for a CloudWatch Logs group. | [logs-tail.md](./logs-tail.md) |
| rds add-option-to-option-group | Modifies an existing option group. | [rds-add-option-to-option-group.md](./rds-add-option-to-option-group.md) |
| rds generate-db-auth-token | Generates an auth token used to connect to a db with IAM credentials. | [rds-generate-db-auth-token.md](./rds-generate-db-auth-token.md) |
| rds remove-option-from-option-group | Modifies an existing option group. | [rds-remove-option-from-option-group.md](./rds-remove-option-from-option-group.md) |
| servicecatalog generate | Generate a Service Catalog product or provisioning artifact using a CloudFormation template specified as a local file path | [servicecatalog-generate.md](./servicecatalog-generate.md) |
| servicecatalog generate product | Create a new product using a CloudFormation template specified as a local file path | [servicecatalog-generate-product.md](./servicecatalog-generate-product.md) |
| servicecatalog generate provisioning-artifact | Create a new provisioning artifact for the specified product using a CloudFormation template specified as a local file path | [servicecatalog-generate-provisioning-artifact.md](./servicecatalog-generate-provisioning-artifact.md) |
| signin create-oauth2-token-with-token-exchange | Exchanges a supported token for an OAuth 2.0 access token scoped to a resource, which you can use to access AWS services from applications. | [signin-create-oauth2-token-with-token-exchange.md](./signin-create-oauth2-token-with-token-exchange.md) |
| sso login | Retrieves and caches an AWS IAM Identity Center access token to exchange for AWS credentials. | [sso-login.md](./sso-login.md) |
