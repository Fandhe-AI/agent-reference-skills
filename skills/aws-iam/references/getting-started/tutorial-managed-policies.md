---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_managed-policies.html
---

# IAM tutorial: Create and attach your first customer managed policy

## Signature / Usage

In this tutorial, you use the AWS Management Console to create a [customer managed policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#customer-managed-policies) and then attach that policy to an IAM user in your AWS account. The policy you create grants an IAM test user read-only permissions to IAM data in the AWS Management Console. Signing in is authentication and requires a console password (login profile) for the user; the policy only authorizes what the user can do after signing in.

This workflow has three basic steps:

**[Step 1: Create the policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_managed-policies.html#step1-create-policy)**  
By default, IAM users do not have permissions to do anything. They cannot manage the data within the console unless you allow it. In this step, you create a customer managed policy that allows any attached user to read IAM data (authorization). Console sign-in itself (authentication) needs a password set for the user separately.

**[Step 2: Attach the policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_managed-policies.html#step2-attach-policy)**  
When you attach a policy to a user, the user inherits all of the access permissions that are associated with that policy. In this step, you attach the new policy to a test user.

**[Step 3: Test user access](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_managed-policies.html#step3-test-access)**  
Once the policy is attached, you can sign in as the user (using the console password) and test the policy. 

### Prerequisites

To perform the steps in this tutorial, you need to already have the following:
- An AWS account that you can sign in to as an IAM user with administrative permissions.
- A test IAM user that has no permissions assigned or group memberships as follows, and that already has a console password set (a login profile) so that you can sign in as that user in Step 3:

<table>
<thead>
  <tr><th>User name</th><th>Group </th><th>Permissions</th></tr>
</thead>
<tbody>
  <tr><td>PolicyUser</td><td>&lt;none&gt;</td><td>&lt;none&gt;</td></tr>
</tbody>
</table>

### Step 1: Create the policy

In this step, you create a customer managed policy that grants any attached user read-only access to IAM data in the AWS Management Console (authorization; the user still needs a console password to sign in).

**To create the policy for your test user**

1. Sign in to the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/) with your user that has administrator permissions.

1. In the navigation pane, choose **Policies**. 

1. In the content pane, choose **Create policy**. 

1. Choose the **JSON** option and copy the text from the following JSON policy document. Paste this text into the **JSON** text box. 

*JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [ {
           "Effect": "Allow",
           "Action": [
               "iam:GenerateCredentialReport",
               "iam:Get*",
               "iam:List*"
           ],
           "Resource": "*"
       } ]
   }
   ```

1. Resolve any security warnings, errors, or general warnings generated during [policy validation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-validator.html), and then choose **Next**. 

   > [!NOTE]
   > You can switch between the **Visual** and **JSON** editor options anytime. However, if you make changes or choose **Review policy** in the **Visual** editor tab, IAM might restructure your policy to optimize it for the visual editor. For more information, see [Policy restructuring](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_policies.html#troubleshoot_viseditor-restructure).

1. On the **Review and create** page, type **UsersReadOnlyAccessToIAMConsole** for the policy name. Review the permissions granted by your policy, and then choose **Create policy** to save your work.

   The new policy appears in the list of managed policies and is ready to attach.

### Step 2: Attach the policy

Next you attach the policy you just created to your test IAM user. 

**To attach the policy to your test user**

1. In the IAM console, in the navigation pane, choose **Policies**.

1. At the top of the policy list, in the search box, start typing **UsersReadOnlyAccessToIAMConsole** until you can see your policy. Then choose the radio button next to **UsersReadOnlyAccessToIAMConsole** in the list. 

1. Choose the **Actions** button, and then choose **Attach**. 

1. In IAM entities   choose the option to filter for **Users**. 

1. In the search box, start typing **PolicyUser** until that user is visible on the list. Then check the box next to that user in the list.

1. Choose **Attach policy**. 

You have attached the policy to your IAM test user, which means that user is now authorized for read-only access to IAM data in the console. 

### Step 3: Test user access

For this tutorial, we recommend that you test access by signing in as the test user so you can see what your users might experience. 

**To test access by signing in with your test user**

1. Sign in to the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/) with your `PolicyUser` test user.

1. Browse through the pages of the console and try to create a new user or group. Notice that `PolicyUser` can display data but cannot create or modify existing IAM data.

### Summary

You've now successfully completed all of the steps necessary to create and attach a customer managed policy. As a result, you are able to sign in to the IAM console with your test account to see what the experience is like for your users.

## Notes

- Corrected from the official docs: the source says the policy lets the user sign in to the console. The policy is authorization only; console sign-in (authentication) requires a login profile (password) for `PolicyUser`, which this page adds to the prerequisites.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_managed-policies.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_managed-policies.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the example policy uses `"Resource": "*"` with `iam:Get*` and `iam:List*`; it grants read-only access to IAM and is intended for a test user in this tutorial.

## Related

- [getting-started](./README.md)
- [IAM tutorial: Delegate access across AWS accounts using IAM roles](./tutorial-cross-account-with-roles.md)
- [IAM tutorial: Define permissions to access AWS resources based on tags](./tutorial-attribute-based-access-control.md)
