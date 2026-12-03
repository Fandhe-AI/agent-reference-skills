---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-api.html
---

# Switch to an IAM role (AWS API) (part 6 of 6)

## Signature / Usage

### Python

**SDK for Python (Boto3)**  
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/iam#code-examples). 
Create an IAM user and a role that grants permission to list Amazon S3 buckets. The user has rights only to assume the role. After assuming the role, use temporary credentials to list buckets for the account.  

Adapted (not in the official docs): the policy for `s3:ListAllMyBuckets` uses `"Resource": "*"` instead of `"arn:aws:s3:::*"`, because this account-level action does not support resource-level permissions. `setup` also records each resource in the `created` dict as it is created, and `usage_demo` tears down whatever was created even when `setup` fails part-way.

```python
import json
import sys
import time
from uuid import uuid4

import boto3
from botocore.exceptions import ClientError

def progress_bar(seconds):
    """Shows a simple progress bar in the command window."""
    for _ in range(seconds):
        time.sleep(1)
        print(".", end="")
        sys.stdout.flush()
    print()

def setup(iam_resource, created):
    """
    Creates a new user with no permissions.
    Creates an access key pair for the user.
    Creates a role with a policy that lets the user assume the role.
    Creates a policy that allows listing Amazon S3 buckets.
    Attaches the policy to the role.
    Creates an inline policy for the user that lets the user assume the role.

    :param iam_resource: A Boto3 AWS Identity and Access Management (IAM) resource
                         that has permissions to create users, roles, and policies
                         in the account.
    :param created: A dict that setup fills in (keys user, user_key, role, policy) as
                    each resource is created, so the caller can clean up after a failure.
    :return: The newly created user, user key, and role.
    """
    try:
        user = iam_resource.create_user(UserName=f"demo-user-{uuid4()}")
        created["user"] = user
        print(f"Created user {user.name}.")
    except ClientError as error:
        print(
            f"Couldn't create a user for the demo. Here's why: "
            f"{error.response['Error']['Message']}"
        )
        raise

    try:
        user_key = user.create_access_key_pair()
        created["user_key"] = user_key
        print(f"Created access key pair for user.")
    except ClientError as error:
        print(
            f"Couldn't create access keys for user {user.name}. Here's why: "
            f"{error.response['Error']['Message']}"
        )
        raise

    print(f"Wait for user to be ready.", end="")
    progress_bar(10)

    try:
        role = iam_resource.create_role(
            RoleName=f"demo-role-{uuid4()}",
            AssumeRolePolicyDocument=json.dumps(
                {
                    "Version":"2012-10-17",
                    "Statement": [
                        {
                            "Effect": "Allow",
                            "Principal": {"AWS": user.arn},
                            "Action": "sts:AssumeRole",
                        }
                    ],
                }
            ),
        )
        created["role"] = role
        print(f"Created role {role.name}.")
    except ClientError as error:
        print(
            f"Couldn't create a role for the demo. Here's why: "
            f"{error.response['Error']['Message']}"
        )
        raise

    try:
        policy = iam_resource.create_policy(
            PolicyName=f"demo-policy-{uuid4()}",
            PolicyDocument=json.dumps(
                {
                    "Version":"2012-10-17",
                    "Statement": [
                        {
                            "Effect": "Allow",
                            "Action": "s3:ListAllMyBuckets",
                            "Resource": "*",
                        }
                    ],
                }
            ),
        )
        created["policy"] = policy
        role.attach_policy(PolicyArn=policy.arn)
        print(f"Created policy {policy.policy_name} and attached it to the role.")
    except ClientError as error:
        print(
            f"Couldn't create a policy and attach it to role {role.name}. Here's why: "
            f"{error.response['Error']['Message']}"
        )
        raise

    try:
        user.create_policy(
            PolicyName=f"demo-user-policy-{uuid4()}",
            PolicyDocument=json.dumps(
                {
                    "Version":"2012-10-17",
                    "Statement": [
                        {
                            "Effect": "Allow",
                            "Action": "sts:AssumeRole",
                            "Resource": role.arn,
                        }
                    ],
                }
            ),
        )
        print(
            f"Created an inline policy for {user.name} that lets the user assume "
            f"the role."
        )
    except ClientError as error:
        print(
            f"Couldn't create an inline policy for user {user.name}. Here's why: "
            f"{error.response['Error']['Message']}"
        )
        raise

    print("Give AWS time to propagate these new resources and connections.", end="")
    progress_bar(10)

    return user, user_key, role

def show_access_denied_without_role(user_key):
    """
    Shows that listing buckets without first assuming the role is not allowed.

    :param user_key: The key of the user created during setup. This user does not
                     have permission to list buckets in the account.
    """
    print(f"Try to list buckets without first assuming the role.")
    s3_denied_resource = boto3.resource(
        "s3", aws_access_key_id=user_key.id, aws_secret_access_key=user_key.secret
    )
    try:
        for bucket in s3_denied_resource.buckets.all():
            print(bucket.name)
        raise RuntimeError("Expected to get AccessDenied error when listing buckets!")
    except ClientError as error:
        if error.response["Error"]["Code"] == "AccessDenied":
            print("Attempt to list buckets with no permissions: AccessDenied.")
        else:
            raise

def list_buckets_from_assumed_role(user_key, assume_role_arn, session_name):
    """
    Assumes a role that grants permission to list the Amazon S3 buckets in the account.
    Uses the temporary credentials from the role to list the buckets that are owned
    by the assumed role's account.

    :param user_key: The access key of a user that has permission to assume the role.
    :param assume_role_arn: The Amazon Resource Name (ARN) of the role that
                            grants access to list the other account's buckets.
    :param session_name: The name of the STS session.
    """
    sts_client = boto3.client(
        "sts", aws_access_key_id=user_key.id, aws_secret_access_key=user_key.secret
    )
    try:
        response = sts_client.assume_role(
            RoleArn=assume_role_arn, RoleSessionName=session_name
        )
        temp_credentials = response["Credentials"]
        print(f"Assumed role {assume_role_arn} and got temporary credentials.")
    except ClientError as error:
        print(
            f"Couldn't assume role {assume_role_arn}. Here's why: "
            f"{error.response['Error']['Message']}"
        )
        raise

    # Create an S3 resource that can access the account with the temporary credentials.
    s3_resource = boto3.resource(
        "s3",
        aws_access_key_id=temp_credentials["AccessKeyId"],
        aws_secret_access_key=temp_credentials["SecretAccessKey"],
        aws_session_token=temp_credentials["SessionToken"],
    )
    print(f"Listing buckets for the assumed role's account:")
    try:
        for bucket in s3_resource.buckets.all():
            print(bucket.name)
    except ClientError as error:
        print(
            f"Couldn't list buckets for the account. Here's why: "
            f"{error.response['Error']['Message']}"
        )
        raise

def teardown(user, role, policy=None, user_key=None):
    """
    Removes all resources created during setup.

    :param user: The demo user, or None if it was not created.
    :param role: The demo role, or None if it was not created.
    :param policy: The demo policy, or None if it was not created.
    :param user_key: The demo user's key pair recorded at creation, or None. It is
                     deleted directly so it is removed even if listing keys fails.
    """
    errors = []

    def attempt(description, step):
        # Each deletion is attempted independently; errors are reported at the end.
        try:
            step()
            print(description)
        except ClientError as error:
            errors.append(f"{description} failed: {error.response['Error']['Message']}")

    if role is not None:
        try:
            attached_policies = list(role.attached_policies.all())
        except ClientError as error:
            attached_policies = []
            errors.append(f"Listing attached policies failed: {error.response['Error']['Message']}")
        for attached in attached_policies:
            attempt(
                f"Detached {attached.policy_name}.",
                lambda attached=attached: role.detach_policy(PolicyArn=attached.arn),
            )
        attempt(f"Deleted {role.name}.", role.delete)
    if policy is not None:
        policy_name = policy.policy_name
        attempt(f"Deleted {policy_name}.", policy.delete)

    if user is not None:
        try:
            user_policies = list(user.policies.all())
        except ClientError as error:
            user_policies = []
            errors.append(f"Listing user policies failed: {error.response['Error']['Message']}")
        try:
            access_keys = list(user.access_keys.all())
        except ClientError as error:
            access_keys = []
            errors.append(f"Listing user access keys failed: {error.response['Error']['Message']}")
        for user_pol in user_policies:
            attempt("Deleted inline user policy.", user_pol.delete)
        listed_ids = {key.id for key in access_keys}
        for key in access_keys:
            attempt("Deleted user's access key.", key.delete)
        if user_key is not None and user_key.id not in listed_ids:
            attempt(
                "Deleted user's recorded access key.",
                lambda: user.AccessKey(user_key.id).delete(),
            )
        attempt(f"Deleted {user.name}.", user.delete)

    if errors:
        print("Some clean-up steps failed:")
        for message in errors:
            print(f"  {message}")

def usage_demo():
    """Drives the demonstration."""
    print("-" * 88)
    print(f"Welcome to the IAM create user and assume role demo.")
    print("-" * 88)
    iam_resource = boto3.resource("iam")
    created = {}
    try:
        user, user_key, role = setup(iam_resource, created)
        print(f"Created {user.name} and {role.name}.")
        show_access_denied_without_role(user_key)
        list_buckets_from_assumed_role(user_key, role.arn, "AssumeRoleDemoSession")
    except Exception:
        print("Something went wrong!")
    finally:
        if created:
            teardown(
                created.get("user"),
                created.get("role"),
                created.get("policy"),
                created.get("user_key"),
            )
        print("Thanks for watching!")

if __name__ == "__main__":
    usage_demo()
```
- For API details, see the following topics in *AWS SDK for Python (Boto3) API Reference*.
  - [AttachRolePolicy](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/AttachRolePolicy)
  - [CreateAccessKey](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/CreateAccessKey)
  - [CreatePolicy](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/CreatePolicy)
  - [CreateRole](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/CreateRole)
  - [CreateUser](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/CreateUser)
  - [DeleteAccessKey](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/DeleteAccessKey)
  - [DeletePolicy](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/DeletePolicy)
  - [DeleteRole](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/DeleteRole)
  - [DeleteUser](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/DeleteUser)
  - [DeleteUserPolicy](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/DeleteUserPolicy)
  - [DetachRolePolicy](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/DetachRolePolicy)
  - [PutUserPolicy](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/PutUserPolicy)

### Rust

**SDK for Rust**  
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/rustv1/examples/iam#code-examples). 

Adapted (not in the official docs): the policy for `s3:ListAllMyBuckets` uses `"Resource": "*"` instead of `"arn:aws:s3:::*"`, because this account-level action does not support resource-level permissions. Each resource is also recorded in `Created` as soon as it is created, and `clean_up` runs after `run_iam_operations` whether or not it failed, so a mid-run failure does not leave an access key, role, policy or user behind (the `panic!()` and the `unwrap()` chain on the assumed role were replaced by early returns for the same reason).

```rust
use aws_config::meta::region::RegionProviderChain;
use aws_sdk_iam::types::{AccessKey, Policy, Role, User};
use aws_sdk_iam::Error as iamError;
use aws_sdk_iam::{config::Credentials as iamCredentials, config::Region, Client as iamClient};
use aws_sdk_s3::Client as s3Client;
use aws_sdk_sts::Client as stsClient;
use tokio::time::{sleep, Duration};
use uuid::Uuid;

// Resources created by this run, recorded as they are created so that
// clean_up can remove them even when a later step fails.
#[derive(Default)]
struct Created {
    user: Option<User>,
    key: Option<AccessKey>,
    role: Option<Role>,
    policy: Option<Policy>,
    policy_attached: bool,
    inline_policy_name: Option<String>,
}

#[tokio::main]
async fn main() -> Result<(), iamError> {
    let (client, uuid, list_all_buckets_policy_document, inline_policy_document) =
        initialize_variables().await;

    let mut created = Created::default();
    if let Err(e) = run_iam_operations(
        &client,
        uuid,
        list_all_buckets_policy_document,
        inline_policy_document,
        &mut created,
    )
    .await
    {
        println!("{:?}", e);
    };

    if let Err(e) = clean_up(&client, created).await {
        println!("{:?}", e);
    }

    Ok(())
}

async fn initialize_variables() -> (iamClient, String, String, String) {
    let region_provider = RegionProviderChain::first_try(Region::new("us-west-2"));

    let shared_config = aws_config::from_env().region(region_provider).load().await;
    let client = iamClient::new(&shared_config);
    let uuid = Uuid::new_v4().to_string();

    let list_all_buckets_policy_document = "{
                \"Version\": \"2012-10-17\",
                \"Statement\": [{
                    \"Effect\": \"Allow\",
                    \"Action\": \"s3:ListAllMyBuckets\",
                    \"Resource\": \"*\"}]
    }"
    .to_string();
    let inline_policy_document = "{
                \"Version\": \"2012-10-17\",
                \"Statement\": [{
                    \"Effect\": \"Allow\",
                    \"Action\": \"sts:AssumeRole\",
                    \"Resource\": \"{}\"}]
    }"
    .to_string();

    (
        client,
        uuid,
        list_all_buckets_policy_document,
        inline_policy_document,
    )
}

async fn run_iam_operations(
    client: &iamClient,
    uuid: String,
    list_all_buckets_policy_document: String,
    inline_policy_document: String,
    created: &mut Created,
) -> Result<(), iamError> {
    created.user =
        Some(iam_service::create_user(client, &format!("{}{}", "iam_demo_user_", uuid)).await?);
    let user = created.user.as_ref().unwrap();
    println!("Created the user with the name: {}", user.user_name());
    created.key = Some(iam_service::create_access_key(client, user.user_name()).await?);
    let key = created.key.as_ref().unwrap();

    let assume_role_policy_document = "{
        \"Version\": \"2012-10-17\",
                \"Statement\": [{
                    \"Effect\": \"Allow\",
                    \"Principal\": {\"AWS\": \"{}\"},
                    \"Action\": \"sts:AssumeRole\"
                }]
            }"
    .to_string()
    .replace("{}", user.arn());

    created.role = Some(
        iam_service::create_role(
            client,
            &format!("{}{}", "iam_demo_role_", uuid),
            &assume_role_policy_document,
        )
        .await?,
    );
    let assume_role_role = created.role.as_ref().unwrap();
    println!("Created the role with the ARN: {}", assume_role_role.arn());

    created.policy = Some(
        iam_service::create_policy(
            client,
            &format!("{}{}", "iam_demo_policy_", uuid),
            &list_all_buckets_policy_document,
        )
        .await?,
    );
    let list_all_buckets_policy = created.policy.as_ref().unwrap();
    println!(
        "Created policy: {}",
        list_all_buckets_policy.policy_name.as_ref().unwrap()
    );

    let attach_role_policy_result =
        iam_service::attach_role_policy(client, assume_role_role, list_all_buckets_policy)
            .await?;
    created.policy_attached = true;
    println!(
        "Attached the policy to the role: {:?}",
        attach_role_policy_result
    );

    let inline_policy_name = format!("{}{}", "iam_demo_inline_policy_", uuid);
    let inline_policy_document = inline_policy_document.replace("{}", assume_role_role.arn());
    iam_service::create_user_policy(client, user, &inline_policy_name, &inline_policy_document)
        .await?;
    created.inline_policy_name = Some(inline_policy_name.clone());
    println!("Created inline policy.");

    //First, fail to list the buckets with the user.
    let creds = iamCredentials::from_keys(key.access_key_id(), key.secret_access_key(), None);
    let fail_config = aws_config::from_env()
        .credentials_provider(creds.clone())
        .load()
        .await;
    println!("Fail config: {:?}", fail_config);
    let fail_client: s3Client = s3Client::new(&fail_config);
    match fail_client.list_buckets().send().await {
        Ok(e) => {
            println!("This should not run. {:?}", e);
        }
        Err(e) => {
            println!("Successfully failed with error: {:?}", e)
        }
    }

    let sts_config = aws_config::from_env()
        .credentials_provider(creds.clone())
        .load()
        .await;
    let sts_client: stsClient = stsClient::new(&sts_config);
    sleep(Duration::from_secs(10)).await;
    let assumed_role = sts_client
        .assume_role()
        .role_arn(assume_role_role.arn())
        .role_session_name(format!("iam_demo_assumerole_session_{uuid}"))
        .send()
        .await;
    println!("Assumed role: {:?}", assumed_role);
    sleep(Duration::from_secs(10)).await;

    let assumed_credentials = match assumed_role
        .as_ref()
        .ok()
        .and_then(|r| r.credentials.as_ref())
    {
        Some(c) => iamCredentials::from_keys(
            c.access_key_id(),
            c.secret_access_key(),
            Some(c.session_token.clone()),
        ),
        // Return so that clean_up still runs.
        None => return Ok(()),
    };

    let succeed_config = aws_config::from_env()
        .credentials_provider(assumed_credentials)
        .load()
        .await;
    println!("succeed config: {:?}", succeed_config);
    let succeed_client: s3Client = s3Client::new(&succeed_config);
    sleep(Duration::from_secs(10)).await;
    match succeed_client.list_buckets().send().await {
        Ok(_) => {
            println!("This should now run successfully.")
        }
        Err(e) => {
            println!("This should not run. {:?}", e);
            // Return instead of panicking so that clean_up still runs.
            return Ok(());
        }
    }

    Ok(())
}

async fn clean_up(client: &iamClient, created: Created) -> Result<(), iamError> {
    // Each deletion is attempted independently; the last error is returned at the end.
    let mut last_error: Option<iamError> = None;

    if let (Some(role), Some(policy), true) = (&created.role, &created.policy, created.policy_attached) {
        if let Err(e) = iam_service::detach_role_policy(
            client,
            role.role_name(),
            policy.arn().unwrap_or_default(),
        )
        .await
        {
            println!("{:?}", e);
            last_error = Some(e);
        }
    }
    if let Some(policy) = created.policy {
        if let Err(e) = iam_service::delete_policy(client, policy).await {
            println!("{:?}", e);
            last_error = Some(e);
        }
    }
    if let Some(role) = &created.role {
        match iam_service::delete_role(client, role).await {
            Ok(_) => println!("Deleted role {}", role.role_name()),
            Err(e) => {
                println!("{:?}", e);
                last_error = Some(e);
            }
        }
    }
    if let (Some(user), Some(key)) = (&created.user, &created.key) {
        match iam_service::delete_access_key(client, user, key).await {
            Ok(_) => println!("Deleted key for {}", key.user_name()),
            Err(e) => {
                println!("{:?}", e);
                last_error = Some(e);
            }
        }
    }
    if let (Some(user), Some(name)) = (&created.user, &created.inline_policy_name) {
        match iam_service::delete_user_policy(client, user, name).await {
            Ok(_) => println!("Deleted inline user policy: {}", name),
            Err(e) => {
                println!("{:?}", e);
                last_error = Some(e);
            }
        }
    }
    if let Some(user) = &created.user {
        match iam_service::delete_user(client, user).await {
            Ok(_) => println!("Deleted user {}", user.user_name()),
            Err(e) => {
                println!("{:?}", e);
                last_error = Some(e);
            }
        }
    }

    match last_error {
        Some(e) => Err(e),
        None => Ok(()),
    }
}
```
- For API details, see the following topics in *AWS SDK for Rust API reference*.
  - [AttachRolePolicy](https://docs.rs/aws-sdk-iam/latest/aws_sdk_iam/client/struct.Client.html#method.attach_role_policy)
  - [CreateAccessKey](https://docs.rs/aws-sdk-iam/latest/aws_sdk_iam/client/struct.Client.html#method.create_access_key)
  - [CreatePolicy](https://docs.rs/aws-sdk-iam/latest/aws_sdk_iam/client/struct.Client.html#method.create_policy)
  - [CreateRole](https://docs.rs/aws-sdk-iam/latest/aws_sdk_iam/client/struct.Client.html#method.create_role)
  - [CreateUser](https://docs.rs/aws-sdk-iam/latest/aws_sdk_iam/client/struct.Client.html#method.create_user)
  - [DeleteAccessKey](https://docs.rs/aws-sdk-iam/latest/aws_sdk_iam/client/struct.Client.html#method.delete_access_key)
  - [DeletePolicy](https://docs.rs/aws-sdk-iam/latest/aws_sdk_iam/client/struct.Client.html#method.delete_policy)
  - [DeleteRole](https://docs.rs/aws-sdk-iam/latest/aws_sdk_iam/client/struct.Client.html#method.delete_role)
  - [DeleteUser](https://docs.rs/aws-sdk-iam/latest/aws_sdk_iam/client/struct.Client.html#method.delete_user)
  - [DeleteUserPolicy](https://docs.rs/aws-sdk-iam/latest/aws_sdk_iam/client/struct.Client.html#method.delete_user_policy)
  - [DetachRolePolicy](https://docs.rs/aws-sdk-iam/latest/aws_sdk_iam/client/struct.Client.html#method.detach_role_policy)
  - [PutUserPolicy](https://docs.rs/aws-sdk-iam/latest/aws_sdk_iam/client/struct.Client.html#method.put_user_policy)

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-api.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-api.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Dropped languages: .NET, C++, Go, Java, Kotlin, PHP, Ruby (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Parts 3 and 4 of this page (source lines 1964-3278: the C++ and Go tabs) are not written: every line in them is out of the language scope (decision 2026-12-02).
- Caution: the scenario creates an IAM user, an access key, a role and policies, uses the access key to call AWS, and then deletes them. Run it only in a disposable test account, and see the Warning in part 1 about not using IAM users for authentication.
- Adapted from the official docs: the example policies for `s3:ListAllMyBuckets` (Python `PolicyDocument`, Rust `list_all_buckets_policy_document`) use `"Resource": "*"` instead of `"arn:aws:s3:::*"`, because this account-level action does not support resource-level permissions and the original ARN would not grant it; the policy is still broad, so narrow it before using it outside a test account.
- Adapted from the official docs: Python (`setup` / `teardown` / `usage_demo`) and Rust (`Created` / `clean_up`) now track the access key, role, policy and user from the moment each is created and remove them after a failure as well as after success; in the source, cleanup ran only when `setup` succeeded (Python) or at the end of the success path (Rust).
- Adapted from the official docs: Python `teardown` and Rust `clean_up` attempt each deletion independently and report failures at the end, so one failed deletion does not skip the access key or user deletion; the Rust `inline_policy_name` is recorded only after `create_user_policy` succeeds.
- Caution: the Rust scenario prints the SDK configuration and the `AssumeRole` response with `{:?}` (`Fail config`, `Assumed role`, `succeed config`). Review that output before sharing logs, because the scenario handles access keys and temporary credentials; the source does not state what those debug outputs contain.
- The source page also has a Ruby tab at this position; it is not reproduced.

## Related

- [identities](./README.md)
- [Switch to an IAM role (AWS API) (part 1 of 6)](./id-roles-use-switch-role-api-1.md)
- [Switch to an IAM role (AWS API) (part 2 of 6)](./id-roles-use-switch-role-api-2.md)
- [Switch to an IAM role (AWS API) (part 5 of 6)](./id-roles-use-switch-role-api-5.md)
- [Switch to an IAM role (AWS CLI)](./id-roles-use-switch-role-cli.md)
- [Switch from a user to an IAM role (console)](./id-roles-use-switch-role-console.md)
