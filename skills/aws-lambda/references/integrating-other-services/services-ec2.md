---
source: https://docs.aws.amazon.com/lambda/latest/dg/services-ec2.html
---

# Process Amazon EC2 lifecycle events with a Lambda Event Function

## Signature / Usage

You can use AWS Lambda to process lifecycle events from Amazon Elastic Compute Cloud and manage Amazon EC2 resources. Amazon EC2 sends events to [Amazon EventBridge (CloudWatch Events)](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html) for [lifecycle events](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-lifecycle.html) such as when an instance changes state, when an Amazon Elastic Block Store volume snapshot completes, or when a Spot Instance is scheduled to be terminated. You configure EventBridge (CloudWatch Events) to forward those events to a Lambda Event Function for processing.

EventBridge (CloudWatch Events) invokes your Lambda Event Function asynchronously with the event document from Amazon EC2.

**Example instance lifecycle event**

```json
{
    "version": "0",
    "id": "b6ba298a-7732-2226-xmpl-976312c1a050",
    "detail-type": "EC2 Instance State-change Notification",
    "source": "aws.ec2",
    "account": "111122223333",
    "time": "2019-10-02T17:59:30Z",
    "region": "us-east-1",
    "resources": [
        "arn:aws:ec2:us-east-1:111122223333:instance/i-0c314xmplcd5b8173"
    ],
    "detail": {
        "instance-id": "i-0c314xmplcd5b8173",
        "state": "running"
    }
}
```

For details on configuring events, see [Invoke a Lambda Event Function on a schedule](https://docs.aws.amazon.com/lambda/latest/dg/with-eventbridge-scheduler.html). For an example function that processes Amazon EBS snapshot notifications, see [EventBridge Scheduler for Amazon EBS](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-cloud-watch-events.html).

You can also use the AWS SDK to manage instances and other resources with the Amazon EC2 API.

### Granting permissions to EventBridge (CloudWatch Events)

To process lifecycle events from Amazon EC2, EventBridge (CloudWatch Events) needs permission to invoke your function. This permission comes from the function's [resource-based policy](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html). If you use the EventBridge (CloudWatch Events) console to configure an event trigger, the console updates the resource-based policy on your behalf. Otherwise, add a statement like the following:

**Example resource-based policy statement for Amazon EC2 lifecycle notifications**

Adapted (not in the official docs): the 11-digit account ID `12456789012` is written as the 12-digit `123456789012`.

```
{
  "Sid": "ec2-events",
  "Effect": "Allow",
  "Principal": {
    "Service": "events.amazonaws.com"
  },
  "Action": "lambda:InvokeFunction",
  "Resource": "arn:aws:lambda:us-east-1:123456789012:function:my-function",
  "Condition": {
    "ArnLike": {
      "AWS:SourceArn": "arn:aws:events:us-east-1:123456789012:rule/*"
    }
  }
}
```

To add a statement, use the `add-permission` AWS CLI command.

Adapted (not in the official docs): the 11-digit account ID `12456789012` is written as the 12-digit `123456789012`.

```
aws lambda add-permission --action lambda:InvokeFunction --statement-id ec2-events \
--principal events.amazonaws.com --function-name {{my-function}} --source-arn 'arn:aws:events:us-east-1:{{123456789012}}:rule/*'
```

If your function uses the AWS SDK to manage Amazon EC2 resources, add Amazon EC2 permissions to the function's [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html).

### Using Lambda with Kubernetes

You can deploy and manage Lambda Event Functions with the Kubernetes API using [AWS Controllers for Kubernetes (ACK)](https://aws-controllers-k8s.github.io/community/docs/community/overview/) or [Crossplane](https://docs.crossplane.io/latest/packages/providers/).

#### AWS Controllers for Kubernetes (ACK)

You can use ACK to deploy and manage AWS resources from the Kubernetes API. Through ACK, AWS provides open-source custom controllers for AWS services such as Lambda, Amazon Elastic Container Registry (Amazon ECR), Amazon Simple Storage Service (Amazon S3), and Amazon SageMaker AI. Each supported AWS service has its own custom controller. In your Kubernetes cluster, install a controller for each AWS service that you want to use. Then, create a [Custom Resource Definition (CRD)](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/) to define the AWS resources.

We recommend that you use [Helm 3.8 or later](https://helm.sh/docs/intro/install/) to install ACK controllers. Every ACK controller comes with its own Helm chart, which installs the controller, CRDs, and Kubernetes RBAC rules. For more information, see [Install an ACK Controller](https://aws-controllers-k8s.github.io/community/docs/user-docs/install/) in the ACK documentation.

After you create the ACK custom resource, you can use it like any other built-in Kubernetes object. For example, you can deploy and manage Lambda Event Functions with your preferred Kubernetes toolchains, including [kubectl](https://kubernetes.io/docs/reference/kubectl/).

Here are some example use cases for provisioning Lambda Event Functions through ACK:
- Your organization uses [role-based access control (RBAC)](https://kubernetes.io/docs/reference/access-authn-authz/rbac/) and [IAM roles for service accounts](https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.html) to create permissions boundaries. With ACK, you can reuse this security model for Lambda without having to create new users and policies.
- Your organization has a DevOps process to deploy resources into an Amazon Elastic Kubernetes Service (Amazon EKS) cluster using Kubernetes manifests. With ACK, you can use a manifest to provision Lambda Event Functions without creating separate infrastructure as code templates.

For more information about using ACK, see the [Lambda tutorial in the ACK documentation](https://aws-controllers-k8s.github.io/community/docs/tutorials/lambda-oci-example/).

#### Crossplane

[Crossplane](https://docs.crossplane.io/latest/packages/providers/) is an open-source Cloud Native Computing Foundation (CNCF) project that uses Kubernetes to manage cloud infrastructure resources. With Crossplane, developers can request infrastructure without needing to understand its complexities. Platform teams retain control over how the infrastructure is provisioned and managed.

Using Crossplane, you can deploy and manage Lambda Event Functions with your preferred Kubernetes toolchains such as [kubectl](https://kubernetes.io/docs/reference/kubectl/), and any CI/CD pipeline that can deploy manifests to Kubernetes. Here are some example use cases for provisioning Lambda Event Functions through Crossplane:
- Your organization wants to enforce compliance by ensuring that Lambda Event Functions have the correct [tags](https://docs.aws.amazon.com/lambda/latest/dg/configuration-tags.html). Platform teams can use [Crossplane Compositions](https://docs.crossplane.io/latest/get-started/get-started-with-composition/) to define this policy through API abstractions. Developers can then use these abstractions to deploy Lambda Event Functions with tags.
- Your project uses GitOps with Kubernetes. In this model, Kubernetes continuously reconciles the git repository (desired state) with the resources running inside the cluster (current state). If there are differences, the GitOps process automatically makes changes to the cluster. You can use GitOps with Kubernetes for deploying and managing Lambda Event Functions through Crossplane, using familiar Kubernetes tools and concepts such as [CRDs](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/) and [Controllers](https://kubernetes.io/docs/concepts/architecture/controller/).

To learn more about using Crossplane with Lambda, see the following:
- [AWS Blueprints for Crossplane](https://github.com/awslabs/crossplane-on-eks/blob/main/examples/upbound-aws-provider/README.md#deploy-the-examples): This repository includes examples of how to use Crossplane to deploy AWS resources, including Lambda Event Functions.
> [!NOTE]
> AWS Blueprints for Crossplane are under active development and should not be used in production.

- [Deploying Lambda with Amazon EKS and Crossplane](https://www.youtube.com/watch?v=m-9KLq29K4k): This video demonstrates an advanced example of deploying an AWS serverless architecture with Crossplane, exploring the design from both the developer and platform perspectives.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/services-ec2.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/services-ec2.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/with-kubernetes.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/with-kubernetes.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Using Lambda with Kubernetes" (decision 2026-12-02).
- Merge rationale: `with-kubernetes` has no code and no related code in this skill; it is merged here because the source of `lambda-services` names Kubernetes next to Amazon EC2 as a non-event-driven way to use Lambda.
- Adapted from the official docs: the policy statement and `add-permission` examples use the account ID `12456789012`, which has 11 digits; an AWS account ID has 12 digits (the `SourceAccount` parameter in the AWS Lambda AddPermission API reference, https://docs.aws.amazon.com/lambda/latest/api/API_AddPermission.html, retrieved 2026-12-06, has the pattern `\d{12}`), so the examples use `123456789012`.

## Related

- [integrating-other-services](./README.md)
- [with-eventbridge-scheduler](./with-eventbridge-scheduler.md)
- [lambda-services](./lambda-services.md)
