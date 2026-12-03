---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-api.html
---

# Switch to an IAM role (AWS API) (part 5 of 6)

## Signature / Usage

### JavaScript

**SDK for JavaScript (v3)**  
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javascriptv3/example_code/iam#code-examples). 
Create an IAM user and a role that grants permission to list Amazon S3 buckets. The user has rights only to assume the role. After assuming the role, use temporary credentials to list buckets for the account.  

Adapted (not in the official docs): `createUser` returns the recreated user and stops when an existing user is not recreated (so the clean-up never deletes a user this run did not create); `main` tracks the resources it creates and removes them in a `finally` block (each deletion attempted independently, failures reported at the end) so a mid-run failure does not leave an access key, role or policy behind.

```javascript
import {
  CreateUserCommand,
  GetUserCommand,
  CreateAccessKeyCommand,
  CreatePolicyCommand,
  CreateRoleCommand,
  AttachRolePolicyCommand,
  DeleteAccessKeyCommand,
  DeleteUserCommand,
  DeleteRoleCommand,
  DeletePolicyCommand,
  DetachRolePolicyCommand,
  IAMClient,
} from "@aws-sdk/client-iam";
import { ListBucketsCommand, S3Client } from "@aws-sdk/client-s3";
import { AssumeRoleCommand, STSClient } from "@aws-sdk/client-sts";
import { retry } from "@aws-doc-sdk-examples/lib/utils/util-timers.js";
import { ScenarioInput } from "@aws-doc-sdk-examples/lib/scenario/index.js";

// Set the parameters.
const iamClient = new IAMClient({});
const userName = "iam_basic_test_username";
const policyName = "iam_basic_test_policy";
const roleName = "iam_basic_test_role";

/**
 * Create a new IAM user. If the user already exists, give
 * the option to delete and re-create it.
 * @param {string} name
 */
export const createUser = async (name, confirmAll = false) => {
  try {
    const { User } = await iamClient.send(
      new GetUserCommand({ UserName: name }),
    );
    const input = new ScenarioInput(
      "deleteUser",
      "Do you want to delete and remake this user?",
      { type: "confirm" },
    );
    const deleteUser = await input.handle({}, { confirmAll });
    // If the user exists, and you want to delete it, delete the user
    // and then create it again.
    if (deleteUser) {
      await iamClient.send(new DeleteUserCommand({ UserName: User.UserName }));
      const { User: recreatedUser } = await iamClient.send(
        new CreateUserCommand({ UserName: name }),
      );
      return recreatedUser;
    }
    // Do not continue with an existing user: the clean-up below would delete it.
    throw new Error(
      `${name} already exists and was not recreated. Stopping so it is not modified or deleted.`,
    );
  } catch (caught) {
    // If there is no user by that name, create one.
    if (caught instanceof Error && caught.name === "NoSuchEntityException") {
      const { User } = await iamClient.send(
        new CreateUserCommand({ UserName: name }),
      );
      return User;
    }
    throw caught;
  }
};

export const main = async (confirmAll = false) => {
  // Create a user. The user has no permissions by default.
  const User = await createUser(userName, confirmAll);
  // Track resources created in this run so they are cleaned up even on failure.
  let accessKeyId;
  let role;
  let policy;
  let rolePolicyAttached = false;

  try {
    if (!User) {
      throw new Error("User not created");
    }

    // Create an access key. This key is used to authenticate the new user to
    // Amazon Simple Storage Service (Amazon S3) and AWS Security Token Service (AWS STS).
    // It's not best practice to use access keys. For more information, see https://aws.amazon.com/iam/resources/best-practices/.
    const createAccessKeyResponse = await iamClient.send(
      new CreateAccessKeyCommand({ UserName: userName }),
    );

    if (
      !createAccessKeyResponse.AccessKey?.AccessKeyId ||
      !createAccessKeyResponse.AccessKey?.SecretAccessKey
    ) {
      throw new Error("Access key not created");
    }

    const {
      AccessKey: { AccessKeyId, SecretAccessKey },
    } = createAccessKeyResponse;
    accessKeyId = AccessKeyId;

    let s3Client = new S3Client({
      credentials: {
        accessKeyId: AccessKeyId,
        secretAccessKey: SecretAccessKey,
      },
    });

    // Retry the list buckets operation until it succeeds. InvalidAccessKeyId is
    // thrown while the user and access keys are still stabilizing.
    await retry({ intervalInMs: 1000, maxRetries: 300 }, async () => {
      try {
        return await listBuckets(s3Client);
      } catch (err) {
        if (err instanceof Error && err.name === "InvalidAccessKeyId") {
          throw err;
        }
      }
    });

    // Retry the create role operation until it succeeds. A MalformedPolicyDocument error
    // is thrown while the user and access keys are still stabilizing.
    const { Role } = await retry(
      {
        intervalInMs: 2000,
        maxRetries: 60,
      },
      () =>
        iamClient.send(
          new CreateRoleCommand({
            AssumeRolePolicyDocument: JSON.stringify({
              Version: "2012-10-17",
              Statement: [
                {
                  Effect: "Allow",
                  Principal: {
                    // Allow the previously created user to assume this role.
                    AWS: User.Arn,
                  },
                  Action: "sts:AssumeRole",
                },
              ],
            }),
            RoleName: roleName,
          }),
        ),
    );

    role = Role;

    if (!Role) {
      throw new Error("Role not created");
    }

    // Create a policy that allows the user to list S3 buckets.
    const { Policy: listBucketPolicy } = await iamClient.send(
      new CreatePolicyCommand({
        PolicyDocument: JSON.stringify({
          Version: "2012-10-17",
          Statement: [
            {
              Effect: "Allow",
              Action: ["s3:ListAllMyBuckets"],
              Resource: "*",
            },
          ],
        }),
        PolicyName: policyName,
      }),
    );

    policy = listBucketPolicy;

    if (!listBucketPolicy) {
      throw new Error("Policy not created");
    }

    // Attach the policy granting the 's3:ListAllMyBuckets' action to the role.
    await iamClient.send(
      new AttachRolePolicyCommand({
        PolicyArn: listBucketPolicy.Arn,
        RoleName: Role.RoleName,
      }),
    );
    rolePolicyAttached = true;

    // Assume the role.
    const stsClient = new STSClient({
      credentials: {
        accessKeyId: AccessKeyId,
        secretAccessKey: SecretAccessKey,
      },
    });

    // Retry the assume role operation until it succeeds.
    const { Credentials } = await retry(
      { intervalInMs: 2000, maxRetries: 60 },
      () =>
        stsClient.send(
          new AssumeRoleCommand({
            RoleArn: Role.Arn,
            RoleSessionName: `iamBasicScenarioSession-${Math.floor(
              Math.random() * 1000000,
            )}`,
            DurationSeconds: 900,
          }),
        ),
    );

    if (!Credentials?.AccessKeyId || !Credentials?.SecretAccessKey) {
      throw new Error("Credentials not created");
    }

    s3Client = new S3Client({
      credentials: {
        accessKeyId: Credentials.AccessKeyId,
        secretAccessKey: Credentials.SecretAccessKey,
        sessionToken: Credentials.SessionToken,
      },
    });

    // List the S3 buckets again.
    // Retry the list buckets operation until it succeeds. AccessDenied might
    // be thrown while the role policy is still stabilizing.
    await retry({ intervalInMs: 2000, maxRetries: 120 }, () =>
      listBuckets(s3Client),
    );
  } finally {
    // Clean up only what this run created, even if a step above failed.
    // Each deletion is attempted independently; errors are reported at the end.
    const cleanupErrors = [];
    const attempt = async (step) => {
      try {
        await step();
      } catch (err) {
        cleanupErrors.push(err);
      }
    };

    if (rolePolicyAttached) {
      await attempt(() =>
        iamClient.send(
          new DetachRolePolicyCommand({
            PolicyArn: policy.Arn,
            RoleName: role.RoleName,
          }),
        ),
      );
    }

    if (policy?.Arn) {
      await attempt(() =>
        iamClient.send(new DeletePolicyCommand({ PolicyArn: policy.Arn })),
      );
    }

    if (role?.RoleName) {
      await attempt(() =>
        iamClient.send(new DeleteRoleCommand({ RoleName: role.RoleName })),
      );
    }

    if (accessKeyId) {
      await attempt(() =>
        iamClient.send(
          new DeleteAccessKeyCommand({
            UserName: userName,
            AccessKeyId: accessKeyId,
          }),
        ),
      );
    }

    await attempt(() =>
      iamClient.send(new DeleteUserCommand({ UserName: userName })),
    );

    if (cleanupErrors.length > 0) {
      console.error("Some clean-up steps failed:", cleanupErrors);
    }
  }
};

/**
 *
 * @param {S3Client} s3Client
 */
const listBuckets = async (s3Client) => {
  const { Buckets } = await s3Client.send(new ListBucketsCommand({}));

  if (!Buckets) {
    throw new Error("Buckets not listed");
  }

  console.log(Buckets.map((bucket) => bucket.Name).join("\n"));
};
```
- For API details, see the following topics in *AWS SDK for JavaScript API Reference*.
  - [AttachRolePolicy](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/iam/command/AttachRolePolicyCommand)
  - [CreateAccessKey](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/iam/command/CreateAccessKeyCommand)
  - [CreatePolicy](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/iam/command/CreatePolicyCommand)
  - [CreateRole](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/iam/command/CreateRoleCommand)
  - [CreateUser](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/iam/command/CreateUserCommand)
  - [DeleteAccessKey](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/iam/command/DeleteAccessKeyCommand)
  - [DeletePolicy](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/iam/command/DeletePolicyCommand)
  - [DeleteRole](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/iam/command/DeleteRoleCommand)
  - [DeleteUser](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/iam/command/DeleteUserCommand)
  - [DeleteUserPolicy](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/iam/command/DeleteUserPolicyCommand)
  - [DetachRolePolicy](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/iam/command/DetachRolePolicyCommand)
  - [PutUserPolicy](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/iam/command/PutUserPolicyCommand)

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-api.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-api.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Dropped languages: .NET, C++, Go, Java, Kotlin, PHP, Ruby (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Parts 3 and 4 of this page (source lines 1964-3278: the C++ and Go tabs) are not written: every line in them is out of the language scope (decision 2026-12-02).
- Caution: the scenario creates an IAM user, an access key, a role and policies, uses the access key to call AWS, and then deletes them. Run it only in a disposable test account, and see the Warning in part 1 about not using IAM users for authentication.
- Caution: in the JavaScript scenario, `createUser` looks up the fixed user name `iam_basic_test_username`; if that user already exists it asks whether to delete and remake it, and when `confirmAll` is true it runs `DeleteUserCommand` on the existing user without asking (declining stops the scenario). Do not run it in an account where a user with that name matters.
- Adapted from the official docs: the JavaScript scenario stops when an existing user is not recreated, returns the recreated user, and removes the resources it created in a `finally` block (the source cleaned up only on the success path and would delete a pre-existing user).
- The JavaScript example imports helpers from `@aws-doc-sdk-examples/lib`, which belongs to the AWS Code Examples Repository linked at the top of the example.
- The source page also has Java, Kotlin and PHP tabs at this position; they are not reproduced.

## Related

- [identities](./README.md)
- [Switch to an IAM role (AWS API) (part 1 of 6)](./id-roles-use-switch-role-api-1.md)
- [Switch to an IAM role (AWS API) (part 2 of 6)](./id-roles-use-switch-role-api-2.md)
- [Switch to an IAM role (AWS API) (part 6 of 6)](./id-roles-use-switch-role-api-6.md)
- [Switch to an IAM role (AWS CLI)](./id-roles-use-switch-role-cli.md)
- [Switch from a user to an IAM role (console)](./id-roles-use-switch-role-console.md)
