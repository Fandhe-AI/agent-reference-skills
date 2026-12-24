---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-trusted-identity-propagation-sagemaker-studio.html
---

# Setting up trusted identity propagation with SageMaker Studio (legacy experience)

## Signature / Usage

The following procedure walks you through setting up SageMaker Studio for trusted identity propagation and user background sessions.

### Prerequisites

Before you can get started with this tutorial, you'll need to complete the following tasks:

1. [Enable IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.html). An organization instance is required. For more information, see [Prerequisites and considerations](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overall-prerequisites.html).

1. [Provision the users and groups from your source of identities into IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html).

1. [Confirm that user background sessions are enabled](https://docs.aws.amazon.com/singlesignon/latest/userguide/user-background-sessions.html) in the IAM Identity Center console. For new IAM Identity Center instances, user background sessions are turned on by default and the session duration is set to 7 days. For other instances, turn on user background sessions. You can change this duration.

To set up trusted identity propagation from SageMaker Studio, the SageMaker Studio administrator must perform the following steps.

### Step 1: Enable trusted identity propagation in a new or existing SageMaker Studio domain

SageMaker Studio uses domains to organize user profiles, applications, and their associated resources. To enable trusted identity propagation, you must create a SageMaker Studio domain or modify an existing domain as described in the following procedure.

1. Open the SageMaker AI console, navigate to **Domains**, and do either of the following.
   - **Create a new SageMaker Studio domain by using [Setup for organizations](https://docs.aws.amazon.com/sagemaker/latest/dg/onboard-custom.html#onboard-custom-instructions).**

     Choose **Set up for organizations**, and then do the following:
     - Choose **AWS Identity Center** as the authentication method.
     - Select the **Enable trusted identity propagation for all users on this domain** check box.
   - **Modify an existing SageMaker Studio domain.**
     - Select an existing domain that uses IAM Identity Center for authentication.
> [!IMPORTANT]
> Trusted identity propagation is only supported in SageMaker Studio domains that use IAM Identity Center for authentication. If the domain uses IAM for authentication, you can't change the authentication method, and therefore you can't enable trusted identity propagation.
     - [Edit domain settings](https://docs.aws.amazon.com/sagemaker/latest/dg/domain-edit). Edit the **Authentication and permissions** settings to enable trusted identity propagation.

1. Proceed to [Step 2: Configure the default domain execution role](https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-trusted-identity-propagation-sagemaker-studio.html#setting-up-trusted-identity-propagation-sagemaker-studio-domain-execution-role). This role is required for users of a SageMaker Studio domain to access other AWS services such as Amazon S3.

### Step 2: Configure the default domain execution role and role trust policy

A *domain execution role* is an [IAM role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles) that a SageMaker Studio domain assumes on behalf of all users in the domain. The permissions that you assign to this role determine what actions SageMaker Studio can perform.

1. To create or select a domain execution role, do either of the following:
   - **Create or select a role by using [Setup for organizations](https://docs.aws.amazon.com/sagemaker/latest/dg/onboard-custom.html#onboard-custom-instructions).**
     - Open the SageMaker AI console and follow the console guidance in **Step 2: Configure roles and ML activities** to create a new domain execution role or select an existing role.
     - Complete the rest of the setup steps to create your SageMaker Studio domain.
   - **Create an execution role manually.**
     - Open the IAM console and [create the execution role yourself](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles.html#sagemaker-roles-create-execution-role).

1. [Update the trust policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_update-role-trust-policy.html) that is attached to the domain execution role so that it includes the following two actions: [`sts:AssumeRole`](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) and [`sts:SetContext`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html). For information about how to find the execution role for your SageMaker Studio domain, see [Get domain execution role](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles.html#sagemaker-roles-get-execution-role-domain).

   A *trust policy* specifies the identity that can assume a role. This policy is required to allow the SageMaker Studio service to assume the domain execution role. Add these two actions so that they appear as follows in your policy.

   ```json
   {

       "Version": "2012-10-17",


       "Statement": [
           {
               "Effect": "Allow",
               "Principal": {
                   "Service": [
                       "sagemaker.amazonaws.com"
                   ]
               },
               "Action": [
                   "sts:AssumeRole",
                   "sts:SetContext"
               ]
           }
       ]
   }
   ```

### Step 3: Verify required Amazon S3 Access Grant permissions for the domain execution role

To use Amazon S3 Access Grants, you must have a permissions policy attached (either as an inline policy or a customer managed policy) to your SageMaker Studio domain execution role that contains the following permissions.

```json
{

    "Version": "2012-10-17",

    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:GetDataAccess",
                "s3:GetAccessGrantsInstanceForPrefix"
                ],
            "Resource": "arn:aws:s3:us-east-2:111122223333:access-grants/default"
        }
    ]
}
```

If you don't have a policy that contains these permissions, follow the instructions in [Adding and removing IAM identity permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-attach-detach.html) in the *AWS Identity and Access Management User Guide*.

### Step 4: Assign groups and users to the domain

Assign groups and users to the SageMaker Studio domain by following the steps in [Add groups and users](https://docs.aws.amazon.com/sagemaker/latest/dg/domain-groups-add.html).

### Step 5: Set up Amazon S3 Access Grants

To set up Amazon S3 Access Grants, follow the steps in [Configuring Amazon S3 Access Grants for trusted identity propagation through IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-tutorial-s3.html#tip-tutorial-s3-configure). Use the step-by-step instructions to complete the following tasks:

1. Create an Amazon S3 Access Grants instance.

1. Register a location in that instance.

1. Create grants to allow specific IAM Identity Center users or groups to access designated Amazon S3 locations or subsets (for example, specific prefixes) within those locations.

### Step 6: Submit a SageMaker training job and view user background session details

In SageMaker Studio, launch a new Jupyter notebook and submit a training job. While the job is running, complete the following steps to view the session information and to verify that the user background session context is active.

1. Open the IAM Identity Center console.

1. Choose **Users**.

1. On the **Users** page, choose the username of the user whose sessions you want to manage. This takes you to a page with the user's information.

1. On the user's page, choose the **Active sessions** tab. The number in parentheses next to **Active sessions** indicates the number of active sessions for this user.

1. To search for sessions by the Amazon Resource Name (ARN) of the job that is using the session, in the **Session type** list, choose **User background sessions**, and then enter the job ARN in the search box.

Following is an example of how a training job that is using a user background session appears in the A**ctive sessions** tab for a user.

### Step 7: View the CloudTrail logs to verify trusted identity propagation in CloudTrail

When trusted identity propagation is enabled, actions appear in CloudTrail event logs under the `onBehalfOf` element. The `userId` reflects the ID of the IAM Identity Center user who initiated the training job. The following CloudTrail event captures the process of trusted identity propagation.

```json
                            "userIdentity": {
    "type": "AssumedRole",
    "principalId": "AROA123456789EXAMPLE:SageMaker",
    "arn": "arn:aws:sts::111122223333:assumed-role/SageMaker-ExecutionRole-20250728T125817/SageMaker",
    "accountId": "111122223333",
    "accessKeyId": "ASIAIOSFODNN7EXAMPLE",
    "sessionContext": {
        "sessionIssuer": {
            "type": "Role",
            "principalId": "AROA123456789EXAMPLE",
            "arn": "arn:aws:iam::111122223333:role/service-role/SageMaker-ExecutionRole-20250728T125817",
            "accountId": "111122223333",
            "userName": "SageMaker-ExecutionRole-20250728T125817"
        },
        "attributes": {
            "creationDate": "2025-07-29T17:17:10Z",
            "mfaAuthenticated": "false"
        }
    },
    "onBehalfOf": {
        "userId": "2801d3e0-f0e1-707f-54e8-f558b19f0a10",
        "identityStoreArn": "arn:aws:identitystore::777788889999:identitystore/d-1234567890"
    }
},
```

### Runtime considerations

If an administrator sets **MaxRuntimeInSeconds** for long-running training or processing jobs that is lower than the user background session duration, SageMaker Studio runs the job for the minimum of either **MaxRuntimeInSeconds** or the user background session duration.

For more information about **MaxRuntimeInSeconds**, see the guidance for the `CreateTrainingJob` [StoppingCondition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingJob.html#sagemaker-CreateTrainingJob-request-StoppingCondition) parameter in the *Amazon SageMaker API Reference*.

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-trusted-identity-propagation-sagemaker-studio.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-trusted-identity-propagation-sagemaker-studio.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Adapted (not in the official docs): the source says "MaxRuntimeInSeconds **"; the space before the closing emphasis marker is removed to satisfy markdownlint MD037.
- Omitted: the images (screenshots and diagrams) of the source page; sentences that point to an image (for example "the following diagram" or "the following image") refer to a figure that is not reproduced here.

## Related

- [identity-center-application-access](./README.md)
- [Setting up trusted identity propagation with Amazon EMR Studio (legacy experience)](./setting-up-tip-emr.md)
- [Setting up Amazon S3 Access Grants with IAM Identity Center](./tip-tutorial-s3.md)
- [Legacy experience of trusted identity propagation](./tip-legacy-experience.md)
