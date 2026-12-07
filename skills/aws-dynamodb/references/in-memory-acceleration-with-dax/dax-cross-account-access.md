---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cross-account-access.html
---

# Accessing DAX across AWS accounts

## Signature / Usage

Imagine that you have a DynamoDB Accelerator (DAX) cluster running in one AWS account (account A), and the DAX cluster needs to be accessible from an Amazon Elastic Compute Cloud (Amazon EC2) instance in another AWS account (account B). In this tutorial, you accomplish this by launching an EC2 instance in account B with an IAM role from account B. You then use temporary security credentials from the EC2 instance to assume an IAM role from account A. Finally, you use the temporary security credentials from assuming the IAM role in account A to make application calls over an Amazon VPC peering connection to the DAX cluster in account A. In order to perform these tasks you will need administrative access in both AWS accounts.

> [!IMPORTANT]
> It is not possible to have a DAX cluster access a DynamoDB table from a different account.

### Set up IAM

1. Create a text file named `AssumeDaxRoleTrust.json` with the following content, which allows Amazon EC2 to work on your behalf.

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Principal": {
                   "Service": "ec2.amazonaws.com"
               },
               "Action": "sts:AssumeRole"
           }
       ]
   }
   ```

1. In account B, create a role that Amazon EC2 can use when launching instances.

   ```
   aws iam create-role \
       --role-name AssumeDaxRole \
       --assume-role-policy-document file://AssumeDaxRoleTrust.json
   ```

1. Create a text file named `AssumeDaxRolePolicy.json` with the following content, which allows code running on the EC2 instance in account B to assume an IAM role in account A. Replace {{accountA}} with the actual ID of account A.

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": "sts:AssumeRole",
               "Resource": "arn:aws:iam::{{111122223333}}:role/DaxCrossAccountRole"
           }
       ]
   }
   ```

1. Add that policy to the role you just created.

   ```
   aws iam put-role-policy \
       --role-name AssumeDaxRole \
       --policy-name AssumeDaxRolePolicy \
       --policy-document file://AssumeDaxRolePolicy.json
   ```

1. Create an instance profile to allow instances to use the role.

   ```
   aws iam create-instance-profile \
       --instance-profile-name AssumeDaxInstanceProfile
   ```

1. Associate the role with the instance profile.

   ```
   aws iam add-role-to-instance-profile \
       --instance-profile-name AssumeDaxInstanceProfile \
       --role-name AssumeDaxRole
   ```

1. Create a text file named `DaxCrossAccountRoleTrust.json` with the following content, which allows account B to assume an account A role. Replace {{accountB}} with the actual ID of account B.

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Principal": {
                   "AWS": "arn:aws:iam::{{111122223333}}:role/AssumeDaxRole"
               },
               "Action": "sts:AssumeRole"
           }
       ]
   }
   ```

1. In account A, create the role that account B can assume.

   ```
   aws iam create-role \
       --role-name DaxCrossAccountRole \
       --assume-role-policy-document file://DaxCrossAccountRoleTrust.json
   ```

1. Create a text file named `DaxCrossAccountPolicy.json` that allows access to the DAX cluster. Replace {{dax-cluster-arn}} with the correct Amazon Resource Name (ARN) of your DAX cluster.

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": [
                   "dax:GetItem",
                   "dax:BatchGetItem",
                   "dax:Query",
                   "dax:Scan",
                   "dax:PutItem",
                   "dax:UpdateItem",
                   "dax:DeleteItem",
                   "dax:BatchWriteItem",
                   "dax:ConditionCheckItem"
               ],
               "Resource": "arn:aws:dax:{{us-east-1}}:{{111122223333}}:cache/{{dax-cluster-name}}"
           }
       ]
   }
   ```

1. In account A, add the policy to the role.

   ```
   aws iam put-role-policy \
       --role-name DaxCrossAccountRole \
       --policy-name DaxCrossAccountPolicy \
       --policy-document file://DaxCrossAccountPolicy.json
   ```

### Set up a VPC

1. Find the subnet group of account A's DAX cluster. Replace {{cluster-name}} with the name of the DAX cluster that account B must access.

   Adapted (not in the official docs): `--cluster-names` is the real option name and the missing `\` before `--query` is added.

   ```
   aws dax describe-clusters \
       --cluster-names {{cluster-name}} \
       --query 'Clusters[0].SubnetGroup'
   ```

1. Using that {{subnet-group}}, find the cluster's VPC.

   ```
   aws dax describe-subnet-groups \
       --subnet-group-name {{subnet-group}} \
       --query 'SubnetGroups[0].VpcId'
   ```

1. Using that {{vpc-id}}, find the VPC's CIDR.

   Adapted (not in the official docs): `--vpc` is changed to `--vpc-ids`.

   ```
   aws ec2 describe-vpcs \
       --vpc-ids {{vpc-id}} \
       --query 'Vpcs[0].CidrBlock'
   ```

1. From account B, create a VPC using a different, non-overlapping CIDR than the one found in the previous step. Then, create at least one subnet. You can use either the [VPC creation wizard](https://docs.aws.amazon.com/vpc/latest/userguide/getting-started-ipv4.html#getting-started-create-vpc) in the AWS Management Console or the [AWS CLI](https://docs.aws.amazon.com/cli/latest/reference/ec2/create-vpc.html).

1. From account B, request a peering connection to the account A VPC as described in [Creating and accepting a VPC peering connection](https://docs.aws.amazon.com/vpc/latest/peering/create-vpc-peering-connection.html). From account A, accept the connection.

1. From account B, find the new VPC's routing table. Replace {{vpc-id}} with the ID of the VPC you created in account B.

   ```
   aws ec2 describe-route-tables \
       --filters 'Name=vpc-id,Values={{vpc-id}}' \
       --query 'RouteTables[0].RouteTableId'
   ```

1. Add a route to send traffic destined for account A's CIDR to the VPC peering connection. Remember to replace each {{user input placeholder}} with the correct values for your accounts.

   Adapted (not in the official docs): `--destination-cidr` is changed to `--destination-cidr-block` (also in the account A step below).

   ```
   aws ec2 create-route \
       --route-table-id {{accountB-route-table-id}} \
       --destination-cidr-block {{accountA-vpc-cidr}} \
       --vpc-peering-connection-id {{peering-connection-id}}
   ```

1. From account A, find the DAX cluster's route table using the {{vpc-id}} you found previously.

   Adapted (not in the official docs): the space after `Name=vpc-id,` is removed.

   ```
   aws ec2 describe-route-tables \
       --filters 'Name=vpc-id,Values={{accountA-vpc-id}}' \
       --query 'RouteTables[0].RouteTableId'
   ```

1. From account A, add a route to send traffic destined for account B's CIDR to the VPC peering connection. Replace each {{user input placeholder}} with the correct values for your accounts.

   Adapted (not in the official docs): `--destination-cidr` is changed to `--destination-cidr-block`.

   ```
   aws ec2 create-route \
       --route-table-id {{accountA-route-table-id}} \
       --destination-cidr-block {{accountB-vpc-cidr}} \
       --vpc-peering-connection-id {{peering-connection-id}}
   ```

1. From account B, launch an EC2 instance in the VPC that you created earlier. Give it the `AssumeDaxInstanceProfile`. You can use either the [launch wizard](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/launching-instance.html) in the AWS Management Console or the [AWS CLI](https://docs.aws.amazon.com/cli/latest/reference/ec2/run-instances.html). Take note of the instance's security group.

1. From account A, find the security group used by the DAX cluster. Remember to replace {{cluster-name}} with the name of your DAX cluster.

   Adapted (not in the official docs): `--cluster-name` is changed to `--cluster-names`.

   ```
   aws dax describe-clusters \
       --cluster-names {{cluster-name}} \
       --query 'Clusters[0].SecurityGroups[0].SecurityGroupIdentifier'
   ```

1. Update the DAX cluster's security group to allow inbound traffic from the security group of the EC2 instance you created in account B. Remember to replace the {{user input placeholders}} with the correct values for your accounts.

   Adapted (not in the official docs): the example uses the default unencrypted DAX port 8111; for a cluster with encryption in transit use port 9111.

   ```
   aws ec2 authorize-security-group-ingress \
       --group-id {{accountA-security-group-id}} \
       --protocol tcp \
       --port 8111 \
       --source-group {{accountB-security-group-id}} \
       --group-owner {{accountB-id}}
   ```

At this point, an application on account B's EC2 instance is able to use the instance profile to assume the `arn:aws:iam::{{accountA-id}}:role/DaxCrossAccountRole` role and use the DAX cluster.

### Modify the DAX client to allow cross-account access

> [!NOTE]
> AWS Security Token Service (AWS STS) credentials are temporary credentials. Some clients handle refreshing automatically, while others require additional logic to refresh the credentials. We recommend that you follow the guidance of the appropriate documentation.

*Python*

This section helps you modify your existing DAX client code to allow cross-account DAX access. If you don't have DAX client code already, you can find working code examples in the [Python and DAX](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.html) tutorial.

1. Import `boto3`.

   ```python
   import boto3
   ```

1. Get temporary credentials from `sts` and create an `AmazonDaxClient` object. Remember to replace each {{user input placeholder}} with the correct values for your accounts.

   Adapted (not in the official docs): credentials are read from `stsresponse`, and `session` and the `amazondax` import are defined.

   ```python
   import amazondax
   session = boto3.session.Session()
   sts = boto3.client('sts')
   stsresponse = sts.assume_role(RoleArn='arn:aws:iam::{{accountA}}:role/{{RoleName}}',RoleSessionName='tryDax')
   credentials = stsresponse['Credentials']

   dax = amazondax.AmazonDaxClient(session, region_name={{region}}, endpoints=[{{dax_endpoint}}], aws_access_key_id=credentials['AccessKeyId'], aws_secret_access_key=credentials['SecretAccessKey'], aws_session_token=credentials['SessionToken'])
   client = dax
   ```

*Node.js*

This section helps you modify your existing DAX client code to allow cross-account DAX access. If you don't have DAX client code already, you can find working code examples in the [Node.js and DAX](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.html) tutorial. Remember to replace each {{user input placeholder}} with the correct values for your accounts.

```javascript
const AmazonDaxClient = require('amazon-dax-client');
const AWS = require('aws-sdk');
const region = '{{region}}';
const endpoints = [{{daxEndpoint1}}, ...];

const getCredentials = async() => {
  return new Promise((resolve, reject) => {
    const sts = new AWS.STS();
    const roleParams = {
      RoleArn: 'arn:aws:iam::{{accountA}}:role/{{RoleName}}',
      RoleSessionName: 'tryDax',
    };
    sts.assumeRole(roleParams, (err, session) => {
      if(err) {
        reject(err);
      } else {
        resolve({
          accessKeyId: session.Credentials.AccessKeyId,
          secretAccessKey: session.Credentials.SecretAccessKey,
          sessionToken: session.Credentials.SessionToken,
        });
      }
    });
  });
};

const createDaxClient = async() => {
  const credentials = await getCredentials();
  const daxClient = new AmazonDaxClient({endpoints: endpoints, region: region, accessKeyId: credentials.accessKeyId, secretAccessKey: credentials.secretAccessKey, sessionToken: credentials.sessionToken});
  return new AWS.DynamoDB.DocumentClient({service: daxClient});
};

createDaxClient().then((client) => {
  client.get(...);
  ...
}).catch((error) => {
  console.log('Caught an error: ' + error);
});
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cross-account-access.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cross-account-access.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: Java, .NET, Go (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The `{{...}}` values (for example `{{111122223333}}` and `{{accountA}}`) are placeholders of the source page and are kept as written; replace them with your own values.
- Corrected from the official docs (verified against AWS CLI v2 `help` and `--generate-cli-skeleton`): `--cluster-name` to `--cluster-names`, `--vpc` to `--vpc-ids`, `--destination-cidr` to `--destination-cidr-block`, a missing line continuation, a stray space in a `--filters` value, and the Python credentials lookup (`stsresponse['Credentials']`, with `amazondax` imported and `session` defined).
- Omitted: the "Topics" link list (the category README lists the pages) of the source page.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-access-control](./dax-access-control.md)
- [dax-create-cluster-cli](./dax-create-cluster-cli.md)
- [dax-client-create-user-policy](./dax-client-create-user-policy.md)
