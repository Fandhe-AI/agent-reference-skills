---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Cognito.Credentials.html
---

# Configuring AWS credentials using Amazon Cognito for DynamoDB

## Signature / Usage

The recommended way to obtain AWS credentials for your web and mobile applications is to use Amazon Cognito. Amazon Cognito helps you avoid hardcoding your AWS credentials on your files. It uses AWS Identity and Access Management (IAM) roles to generate temporary credentials for your application's authenticated and unauthenticated users.

For example, to configure your JavaScript files to use an Amazon Cognito unauthenticated role to access the Amazon DynamoDB web service, do the following.

**To configure credentials to integrate with Amazon Cognito**

1. Create an Amazon Cognito identity pool that allows unauthenticated identities.

   ```
   aws cognito-identity create-identity-pool \
       --identity-pool-name DynamoPool \
       --allow-unauthenticated-identities \
       --output json
   {
       "IdentityPoolId": "us-west-2:12345678-1ab2-123a-1234-a12345ab12",
       "AllowUnauthenticatedIdentities": true,
       "IdentityPoolName": "DynamoPool"
   }
   ```

1. Copy the following policy into a file named `myCognitoPolicy.json`. Replace the identity pool ID ({{us-west-2:12345678-1ab2-123a-1234-a12345ab12}}) with your own `IdentityPoolId` obtained in the previous step.

   *JSON*

   ```json
   {
     "Version":"2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Principal": {
           "Federated": "cognito-identity.amazonaws.com"
         },
         "Action": "sts:AssumeRoleWithWebIdentity",
         "Condition": {
           "StringEquals": {
             "cognito-identity.amazonaws.com:aud": "us-west-2:12345678-1ab2-123a-1234-a12345ab12"
           },
           "ForAnyValue:StringLike": {
             "cognito-identity.amazonaws.com:amr": "unauthenticated"
           }
         }
       }
     ]
   }
   ```

1. Create an IAM role that assumes the previous policy. In this way, Amazon Cognito becomes a trusted entity that can assume the `Cognito_DynamoPoolUnauth` role.

   ```
   aws iam create-role --role-name Cognito_DynamoPoolUnauth \
   --assume-role-policy-document file://PathToFile/myCognitoPolicy.json --output json
   ```

1. Obtain and copy the IAM role Amazon Resource Name (ARN).

   ```
   aws iam get-role --role-name Cognito_DynamoPoolUnauth --output json 
   ```

1. Add the `Cognito_DynamoPoolUnauth` role to the `DynamoPool` identity pool. The format to specify is `KeyName=string`, where `KeyName` is `unauthenticated` and the string is the role ARN obtained in the previous step.

   ```
   aws cognito-identity set-identity-pool-roles \
   --identity-pool-id "us-west-2:12345678-1ab2-123a-1234-a12345ab12" \
   --roles unauthenticated=arn:aws:iam::123456789012:role/Cognito_DynamoPoolUnauth --output json
   ```

1. Specify the Amazon Cognito credentials in your files. Modify the `IdentityPoolId` and `RoleArn` accordingly.

   ```
   AWS.config.credentials = new AWS.CognitoIdentityCredentials({
   IdentityPoolId: "us-west-2:12345678-1ab2-123a-1234-a12345ab12",
   RoleArn: "arn:aws:iam::123456789012:role/Cognito_DynamoPoolUnauth"
   });
   ```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Cognito.Credentials.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Cognito.Credentials.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The `{{...}}` value in step 2 is a placeholder of the source page and is kept as written; replace it with your own identity pool ID. The account ID `123456789012` and the identity pool ID are the page's own example values.
- Omitted: the source's step "Grant the `Cognito_DynamoPoolUnauth` role read-only access to DynamoDB by attaching a managed policy (`AmazonDynamoDBReadOnlyAccess`). ...", with its `aws iam attach-role-policy` command and its note on fine-grained access, because https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonDynamoDBReadOnlyAccess.html (policy version v15, retrieved 2026-12-09) allows `dynamodb:GetItem`, `dynamodb:Query` and `dynamodb:Scan` on `"Resource" : "*"`, which gives unauthenticated users read access to every table, while the step itself says "follow the principle of least privilege and grant only the permissions the role actually needs". The closing sentence "You can now run your JavaScript programs against the DynamoDB web service using Amazon Cognito credentials. ..." is omitted with it, because without that step the role has no DynamoDB permissions.
- The JavaScript snippet uses `AWS.config.credentials` and `AWS.CognitoIdentityCredentials`, the global-configuration style of the page. For the current AWS SDK for JavaScript, see the `aws-sdk-js` skill.
- Distance line: IAM roles, trust policies and managed policies in general are covered by the `aws-iam` skill.

## Related

- [using-dynamodb-with-other-aws-services](./README.md)
- [specifying-conditions](../security/specifying-conditions.md)
