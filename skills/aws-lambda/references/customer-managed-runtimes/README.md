# customer-managed-runtimes

| Name | Description | Path |
| --- | --- | --- |
| Customer-managed runtimes | A customer-managed runtime is a Lambda runtime that you create and manage as a standalone resource. | [runtimes-customer-managed.md](./runtimes-customer-managed.md) |
| Building runtime images | Each version of a customer-managed runtime references a container image in Amazon Elastic Container Registry (Amazon ECR) to define the runtime file system contents. | [cmr-building-images.md](./cmr-building-images.md) |
| Building a runtime image from a Lambda base image | Learn how to build a customer-managed runtime image by adding your own libraries, extensions, and certificates to a Lambda base image. | [cmr-base-images.md](./cmr-base-images.md) |
| Building runtime images from scratch | Learn how to build a customer-managed runtime image from an OS-only base image by adding a language runtime, a Lambda runtime interface client, and a bootstrap. | [cmr-images-from-scratch.md](./cmr-images-from-scratch.md) |
| Supporting a new programming language for AWS Lambda Event Functions | You can support any programming language in Lambda by implementing a runtime interface client (RIC) and an associated bootstrap script for that language. | [runtimes-custom.md](./runtimes-custom.md) |
| Using the Lambda runtime API | Learn how to use the Lambda runtime API when you build your own runtime, as a customer-managed runtime or with bring your own language (BYOL). | [runtimes-api.md](./runtimes-api.md) |
| Tutorial: Creating a Bash runtime | Write a minimal runtime interface client in Bash, build the client into a runtime image, create a customer-managed runtime, and invoke a function that uses the runtime. | [runtimes-walkthrough.md](./runtimes-walkthrough.md) |
| Creating a runtime | As a runtime publisher, you start by creating a runtime. | [cmr-create.md](./cmr-create.md) |
| Runtime versions | Learn how runtime versions of a customer-managed runtime work, and how to publish a new runtime version from a container image in Amazon ECR. | [cmr-versions.md](./cmr-versions.md) |
| Runtime aliases | Learn how runtime aliases work for customer-managed runtimes, how alias updates reach functions, and how to create, update, roll back, and view runtime aliases. | [cmr-aliases.md](./cmr-aliases.md) |
| Using a customer-managed runtime | Learn how to configure a Lambda Event Function to use a customer-managed runtime. | [cmr-using.md](./cmr-using.md) |
| Deploying runtime updates | Learn how to safely deploy updates to a customer-managed runtime, monitor function health during a rollout, and roll back a runtime update. | [cmr-deploy-updates.md](./cmr-deploy-updates.md) |
| Monitoring customer-managed runtimes | Learn how to use runtime metrics in Amazon CloudWatch to monitor the health, rollout progress, and usage of your customer-managed runtimes, runtime versions, and runtime aliases, and how to review AWS CloudTrail events for runtime API calls. | [cmr-monitoring.md](./cmr-monitoring.md) |
| Sharing and controlling access to customer-managed runtimes | Learn how to share a customer-managed runtime with other AWS accounts, organizations, or the public, and how to revoke access. | [cmr-permissions.md](./cmr-permissions.md) |
| Deploying runtimes in multiple Regions | Learn how to deploy a Lambda customer-managed runtime to multiple AWS Regions, copy runtime images with Amazon ECR replication, and roll out updates one Region at a time. | [cmr-multi-region.md](./cmr-multi-region.md) |
| Runtime lifecycle | Learn how to set the release state and deprecation dates of a customer-managed runtime or runtime alias, how Lambda enforces block dates, and how to plan a deprecation. | [cmr-lifecycle.md](./cmr-lifecycle.md) |
| Deleting and restoring runtimes | Learn how to delete customer-managed runtimes, runtime versions, and runtime aliases, how Lambda schedules them for deletion after a waiting period of 7–30 days, and how to restore them. | [cmr-delete.md](./cmr-delete.md) |
| Tutorial: Creating and using a customer-managed runtime | Use the AWS CLI to build a runtime image, create a customer-managed runtime with a version and an alias, use the runtime in a function, and roll out a runtime update. | [cmr-tutorial.md](./cmr-tutorial.md) |
