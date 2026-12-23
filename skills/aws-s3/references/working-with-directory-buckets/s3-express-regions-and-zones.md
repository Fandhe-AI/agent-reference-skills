---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-Regions-and-Zones.html
---

# Regional and Zonal endpoints for directory buckets

## Signature / Usage

To access the Regional and Zonal endpoints for directory buckets from your virtual private cloud (VPC), you can use gateway VPC endpoints. After you create a gateway endpoint, you can add it as a target in your route table for traffic destined from your VPC to your bucket. There is no additional charge for using gateway endpoints. For more information about how to configure gateway VPC endpoints, see [Networking for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-networking.html).

Bucket-level (control plane) API operations are available through a Regional endpoint and are referred to as Regional endpoint API operations. Examples of Regional endpoint API operations are `CreateBucket` and `DeleteBucket`.

You use Zonal (object level, or data plane endpoint API operations) to upload and manage your objects. Zonal endpoint API operations are available through a Zonal endpoint. Examples of Zonal API operations are `PutObject` and `CopyObject`.

For more information about Regional and Zonal endpoints for directory buckets in Availability Zones, see [Regional and Zonal endpoints for directory buckets in an Availability Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html).

For more information about Regional and Zonal endpoints for directory buckets in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html).

| Region name | Region | Availability Zone IDs | Regional endpoint | Zonal endpoint |
| --- | --- | --- | --- | --- |
| US East (N. Virginia) | `us-east-1` | `use1-az4`<br />`use1-az5`<br />`use1-az6` | `s3express-control.us-east-1.amazonaws.com`<br />`s3express-control.dualstack.us-east-1.amazonaws.com ` | `s3express-use1-az4.us-east-1.amazonaws.com`<br />`s3express-use1-az4.dualstack.us-east-1.amazonaws.com`<br />`s3express-use1-az5.us-east-1.amazonaws.com`<br />`s3express-use1-az5.dualstack.us-east-1.amazonaws.com`<br />`s3express-use1-az6.us-east-1.amazonaws.com`<br />`s3express-use1-az6.dualstack.us-east-1.amazonaws.com` |
| US East (Ohio) | `us-east-2` | `use2-az1`<br />`use2-az2` | `s3express-control.us-east-2.amazonaws.com`<br />`s3express-control.dualstack.us-east-2.amazonaws.com` | `s3express-use2-az1.us-east-2.amazonaws.com`<br />`s3express-use2-az1.dualstack.us-east-2.amazonaws.com`<br />`s3express-use2-az2.us-east-2.amazonaws.com`<br />`s3express-use2-az2.dualstack.us-east-2.amazonaws.com` |
| US West (N. California) | `us-west-1` | `usw1-az1` | `s3express-control.us-west-1.amazonaws.com`<br />`s3express-control.dualstack.us-west-1.amazonaws.com` | `s3express-usw1-az1.us-west-1.amazonaws.com`<br />`s3express-usw1-az1.dualstack.us-west-1.amazonaws.com` |
| US West (Oregon) | `us-west-2` | `usw2-az1`<br />`usw2-az3`<br />`usw2-az4` | `s3express-control.us-west-2.amazonaws.com`<br />`s3express-control.dualstack.us-west-2.amazonaws.com` | `s3express-usw2-az1.us-west-2.amazonaws.com`<br />`s3express-usw2-az1.dualstack.us-west-2.amazonaws.com`<br />`s3express-usw2-az3.us-west-2.amazonaws.com`<br />`s3express-usw2-az3.dualstack.us-west-2.amazonaws.com`<br />`s3express-usw2-az4.us-west-2.amazonaws.com`<br />`s3express-usw2-az4.dualstack.us-west-2.amazonaws.com` |
| Asia Pacific (Hong Kong) | `ap-east-1` | `ape1-az1` | `s3express-control.ap-east-1.amazonaws.com`<br />`s3express-control.dualstack.ap-east-1.amazonaws.com` | `s3express-ape1-az1.ap-east-1.amazonaws.com`<br />`s3express-ape1-az1.dualstack.ap-east-1.amazonaws.com` |
| Asia Pacific (Hyderabad) | `ap-south-2` | `aps2-az2` | `s3express-control.ap-south-2.amazonaws.com`<br />`s3express-control.dualstack.ap-south-2.amazonaws.com` | `s3express-aps2-az2.ap-south-2.amazonaws.com`<br />`s3express-aps2-az2.dualstack.ap-south-2.amazonaws.com` |
| Asia Pacific (Jakarta) | `ap-southeast-3` | `apse3-az1` | `s3express-control.ap-southeast-3.amazonaws.com`<br />`s3express-control.dualstack.ap-southeast-3.amazonaws.com` | `s3express-apse3-az1.ap-southeast-3.amazonaws.com`<br />`s3express-apse3-az1.dualstack.ap-southeast-3.amazonaws.com` |
| Asia Pacific (Melbourne) | `ap-southeast-4` | `apse4-az2` | `s3express-control.ap-southeast-4.amazonaws.com`<br />`s3express-control.dualstack.ap-southeast-4.amazonaws.com` | `s3express-apse4-az2.ap-southeast-4.amazonaws.com`<br />`s3express-apse4-az2.dualstack.ap-southeast-4.amazonaws.com` |
| Asia Pacific (Mumbai) | `ap-south-1` | `aps1-az1`<br />`aps1-az3` | `s3express-control.ap-south-1.amazonaws.com`<br />`s3express-control.dualstack.ap-south-1.amazonaws.com` | `s3express-aps1-az1.ap-south-1.amazonaws.com`<br />`s3express-aps1-az1.dualstack.ap-south-1.amazonaws.com`<br />`s3express-aps1-az3.ap-south-1.amazonaws.com`<br />`s3express-aps1-az3.dualstack.ap-south-1.amazonaws.com` |
| Asia Pacific (Osaka) | `ap-northeast-3` | `apne3-az3` | `s3express-control.ap-northeast-3.amazonaws.com`<br />`s3express-control.dualstack.ap-northeast-3.amazonaws.com` | `s3express-apne3-az3.ap-northeast-3.amazonaws.com`<br />`s3express-apne3-az3.dualstack.ap-northeast-3.amazonaws.com` |
| Asia Pacific (Seoul) | `ap-northeast-2` | `apne2-az3` | `s3express-control.ap-northeast-2.amazonaws.com`<br />`s3express-control.dualstack.ap-northeast-2.amazonaws.com` | `s3express-apne2-az3.ap-northeast-2.amazonaws.com`<br />`s3express-apne2-az3.dualstack.ap-northeast-2.amazonaws.com` |
| Asia Pacific (Singapore) | `ap-southeast-1` | `apse1-az1` | `s3express-control.ap-southeast-1.amazonaws.com`<br />`s3express-control.dualstack.ap-southeast-1.amazonaws.com` | `s3express-apse1-az1.ap-southeast-1.amazonaws.com`<br />`s3express-apse1-az1.dualstack.ap-southeast-1.amazonaws.com` |
| Asia Pacific (Sydney) | `ap-southeast-2` | `apse2-az1` | `s3express-control.ap-southeast-2.amazonaws.com`<br />`s3express-control.dualstack.ap-southeast-2.amazonaws.com` | `s3express-apse2-az1.ap-southeast-2.amazonaws.com`<br />`s3express-apse2-az1.dualstack.ap-southeast-2.amazonaws.com` |
| Asia Pacific (Thailand) | `ap-southeast-7` | `apse7-az1` | `s3express-control.ap-southeast-7.amazonaws.com`<br />`s3express-control.dualstack.ap-southeast-7.amazonaws.com` | `s3express-apse7-az1.ap-southeast-7.amazonaws.com`<br />`s3express-apse7-az1.dualstack.ap-southeast-7.amazonaws.com` |
| Asia Pacific (Tokyo) | `ap-northeast-1` | `apne1-az1`<br />`apne1-az4` | `s3express-control.ap-northeast-1.amazonaws.com`<br />`s3express-control.dualstack.ap-northeast-1.amazonaws.com` | `s3express-apne1-az1.ap-northeast-1.amazonaws.com`<br />`s3express-apne1-az1.dualstack.ap-northeast-1.amazonaws.com`<br />`s3express-apne1-az4.ap-northeast-1.amazonaws.com`<br />`s3express-apne1-az4.dualstack.ap-northeast-1.amazonaws.com` |
| Europe (Frankfurt) | `eu-central-1` | `euc1-az1`<br />`euc1-az2` | `s3express-control.eu-central-1.amazonaws.com`<br />`s3express-control.dualstack.eu-central-1.amazonaws.com` | `s3express-euc1-az1.eu-central-1.amazonaws.com`<br />`s3express-euc1-az1.dualstack.eu-central-1.amazonaws.com`<br />`s3express-euc1-az2.eu-central-1.amazonaws.com`<br />`s3express-euc1-az2.dualstack.eu-central-1.amazonaws.com` |
| Europe (Ireland) | `eu-west-1` | `euw1-az1`<br />`euw1-az3` | `s3express-control.eu-west-1.amazonaws.com`<br />`s3express-control.dualstack.eu-west-1.amazonaws.com` | `s3express-euw1-az1.eu-west-1.amazonaws.com`<br />`s3express-euw1-az1.dualstack.eu-west-1.amazonaws.com`<br />`s3express-euw1-az3.eu-west-1.amazonaws.com`<br />`s3express-euw1-az3.dualstack.eu-west-1.amazonaws.com` |
| Europe (London) | `eu-west-2` | `euw2-az1` | `s3express-control.eu-west-2.amazonaws.com`<br />`s3express-control.dualstack.eu-west-2.amazonaws.com` | `s3express-euw2-az1.eu-west-2.amazonaws.com`<br />`s3express-euw2-az1.dualstack.eu-west-2.amazonaws.com` |
| Europe (Milan) | `eu-south-1` | `eus1-az3` | `s3express-control.eu-south-1.amazonaws.com`<br />`s3express-control.dualstack.eu-south-1.amazonaws.com` | `s3express-eus1-az3.eu-south-1.amazonaws.com`<br />`s3express-eus1-az3.dualstack.eu-south-1.amazonaws.com` |
| Europe (Paris) | `eu-west-3` | `euw3-az1` | `s3express-control.eu-west-3.amazonaws.com`<br />`s3express-control.dualstack.eu-west-3.amazonaws.com` | `s3express-euw3-az1.eu-west-3.amazonaws.com`<br />`s3express-euw3-az1.dualstack.eu-west-3.amazonaws.com` |
| Europe (Stockholm) | `eu-north-1` | `eun1-az1`<br />`eun1-az2`<br />`eun1-az3` | `s3express-control.eu-north-1.amazonaws.com`<br />`s3express-control.dualstack.eu-north-1.amazonaws.com` | `s3express-eun1-az1.eu-north-1.amazonaws.com`<br />`s3express-eun1-az1.dualstack.eu-north-1.amazonaws.com`<br />`s3express-eun1-az2.eu-north-1.amazonaws.com`<br />`s3express-eun1-az2.dualstack.eu-north-1.amazonaws.com`<br />`s3express-eun1-az3.eu-north-1.amazonaws.com`<br />`s3express-eun1-az3.dualstack.eu-north-1.amazonaws.com` |
| Israel (Tel Aviv) | `il-central-1` | `ilc1-az1` | `s3express-control.il-central-1.amazonaws.com`<br />`s3express-control.dualstack.il-central-1.amazonaws.com` | `s3express-ilc1-az1.il-central-1.amazonaws.com`<br />`s3express-ilc1-az1.dualstack.il-central-1.amazonaws.com` |
| Canada (Central) | `ca-central-1` | `cac1-az1` | `s3express-control.ca-central-1.amazonaws.com`<br />`s3express-control.dualstack.ca-central-1.amazonaws.com` | `s3express-cac1-az1.ca-central-1.amazonaws.com`<br />`s3express-cac1-az1.dualstack.ca-central-1.amazonaws.com` |
| South America (São Paulo) | `sa-east-1` | `sae1-az1` | `s3express-control.sa-east-1.amazonaws.com`<br />`s3express-control.dualstack.sa-east-1.amazonaws.com` | `s3express-sae1-az1.sa-east-1.amazonaws.com`<br />`s3express-sae1-az1.dualstack.sa-east-1.amazonaws.com` |
| Africa (Cape Town) | `af-south-1` | `afs1-az1` | `s3express-control.af-south-1.amazonaws.com`<br />`s3express-control.dualstack.af-south-1.amazonaws.com` | `s3express-afs1-az1.af-south-1.amazonaws.com`<br />`s3express-afs1-az1.dualstack.af-south-1.amazonaws.com` |

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/metrics-configurations-directory-buckets.html

```bash
aws s3api put-bucket-metrics-configuration --endpoint https://s3express-control.{{region-code}}.amazonaws.com --bucket {{directory-bucket-name}} --id {{metrics-config-id}} --metrics-configuration '{"Id":"{{metrics-config-id}}"}'
```

### Resilience testing in S3 Express One Zone

Amazon S3 Express One Zone storage class supports resilience testing with AWS Fault Injection Service (AWS FIS), a fully managed service for performing fault injection experiments on your AWS workloads. With AWS FIS, you can simulate connectivity disruptions to your directory buckets, causing Zonal (object level, or data plane) endpoint API operations to timeout as would occur during an Availability Zone disruption.

These experiments can help you:
- Verify your monitoring systems can detect S3 Express One Zone access issues
- Test and strengthen recovery processes
- Validate that application failover mechanisms work as expected
- Ensure your application recovery time meets your organization's service level objectives (SLOs) and service level agreements (SLAs)

By testing your application's response to simulated disruptions, you can better prepare for the unlikely event of an actual Availability Zone outage that affects access to your data in S3 Express One Zone.

#### How it works

The test uses the `aws:network:disrupt-connectivity` action with scope set to `S3 Express`. This action disrupts network connectivity to S3 Express One Zone endpoints, causing requests to directory buckets to timeout.

You can target subnets where your applications are running or Gateway VPC endpoints used to access S3 Express One Zone. For more information, see [AZ Availability: Power Interruption](https://docs.aws.amazon.com/fis/latest/userguide/az-availability-power-interruption.html) in the *AWS Fault Injection Service User Guide*.

To test the resilience of applications that store data in S3 Express One Zone, see [Simulate a connectivity event](https://docs.aws.amazon.com/fis/latest/userguide/fis-tutorial-disrupt-connectivity.html) in the *AWS Fault Injection Service User Guide*.

#### Considerations and limitations

Keep in mind the following considerations and limitations for disrupting connectivity in Amazon S3 Express One Zone storage class:

##### Considerations
- **IAM Permissions:** To use AWS FIS with S3 Express One Zone, you must configure an IAM role with appropriate permissions. For more information on AWS FIS roles, see [Create an IAM role for AWS FIS](https://docs.aws.amazon.com/fis/latest/userguide/getting-started-iam-service-role.html) in the *AWS Fault Injection Service User Guide*. We recommend scoping these permissions to only the necessary resources.
- **Target Resolution:** Targets are resolved at the beginning of the experiment. If a target subnet or gateway VPC endpoint is deleted during the experiment, the experiment will fail.
- **Shared Resources Impact:** If multiple applications share the same subnets or gateway VPC endpoints, all traffic to S3 Express One Zone from these applications will be affected during the experiment.
- **Rollback Behavior:** When the AWS FIS action ends, connectivity is automatically restored and requests will resume the expected operation without manual intervention.
- **Stop Conditions:** Configure appropriate CloudWatch alarms as stop conditions to automatically terminate experiments if unexpected impacts occur.

##### Limitations
- **Target Selection:** You can't target specific S3 directory buckets. The action affects all directory buckets accessed through the targeted networking components.
- **Maximum Targets:** There is a maximum number of subnets you can target per AWS FIS action. For more information, see [Service quotas for AWS Fault Injection Service](https://docs.aws.amazon.com/fis/latest/userguide/fis-quotas.html) in the *AWS FIS User Guide*.
- **Access Methods:** The AWS FIS action only affects requests made through the internet or gateway virtual private cloud (VPC) endpoints. Requests from interface VPC endpoints (AWS PrivateLink) aren't supported.
- **Regional Availability:** This feature is available only in [AWS Regions where S3 Express One Zone is supported](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-Endpoints.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-Regions-and-Zones.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-Regions-and-Zones.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-fis.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-fis.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17): merged as "Resilience testing in S3 Express One Zone" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/metrics-configurations-directory-buckets.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed because it uses the Regional endpoint format `https://s3express-control.{{region-code}}.amazonaws.com` listed in the table above.

## Related

- [working-with-directory-buckets](./README.md)
- [S3 Express One Zone Availability Zones and Regions](./s3-express-endpoints.md)
- [Networking for directory buckets](./s3-express-networking.md)
