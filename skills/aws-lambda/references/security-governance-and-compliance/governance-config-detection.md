---
source: https://docs.aws.amazon.com/lambda/latest/dg/governance-config-detection.html
---

# Detect non-compliant Lambda deployments and configurations with AWS Config

## Signature / Usage

In addition to [proactive evaluation](https://docs.aws.amazon.com/lambda/latest/dg/governance-config.html), AWS Config can also reactively detect resource deployments and configurations that do not comply with your governance policies. This is important because governance policies evolve as your organization learns and implements new best practices.

Consider a scenario where you set a brand new policy when deploying or updating Lambda functions: All Lambda functions must always use a specific, approved Lambda layer version. You can configure AWS Config to monitor new or updated functions for layer configurations. If AWS Config detects a function that is not using an approved layer version, it flags the function as a non-compliant resource.

You can optionally configure AWS Config to automatically remediate the resource by specifying a remediation action using an AWS Systems Manager automation document. For example, you could write an automation document in Python using the AWS SDK for Python (Boto3), which updates the non-compliant function to point to the approved layer version. Thus, AWS Config serves as both a detective and corrective control, automating compliance management.

Let's break down this process into three important implementation phases:

### Phase 1: Identify access resources

Start by activating AWS Config across your accounts and configuring it to record AWS Lambda functions. This allows AWS Config to observe when Lambda functions are created or updated. You can then configure [custom policy rules](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_develop-rules_cfn-guard.html) to check for specific policy violations, which use AWS CloudFormation Guard syntax. Guard rules take the following general form:

```
rule name when condition { assertion }
```

Below is a sample rule that checks to ensure that a layer is not set to an old layer version:

Adapted (not in the official docs): removed `some` from the assertion so that every layer ARN is checked; with `some`, a function that uses both the old layer and another layer passes.

```
rule desiredlayer when configuration.layers !empty {
    configuration.layers[*].arn != CONFIG_RULE_PARAMETERS.OldLayerArn
}
```

Let's understand the rule syntax and structure:
- **Rule name:** The name of the rule in the provided example is `desiredlayer`.
- **Condition:** This clause specifies the condition under which the rule should be checked. In the provided example, the condition is `configuration.layers !empty`. This means the resource should be evaluated only when the `layers` property in the configuration isn't empty.
- **Assertion:** After the `when` clause, an assertion determines what the rule checks. The assertion `configuration.layers[*].arn != CONFIG_RULE_PARAMETERS.OldLayerArn` checks that none of the Lambda layer ARNs matches the `OldLayerArn` value. If none matches, the assertion is true and the rule passes; otherwise, it fails.

`CONFIG_RULE_PARAMETERS` is a special set of parameters that is configured with the AWS Config rule. In this case, `OldLayerArn` is a parameter inside `CONFIG_RULE_PARAMETERS`. This allows users to provide a specific ARN value that they consider old or deprecated, and then the rule checks if any Lambda functions are using this old ARN.

### Phase 2: Visualize and design

AWS Config gathers configuration data and stores that data in Amazon Simple Storage Service (Amazon S3) buckets. You can use [Amazon Athena](https://aws.amazon.com/athena/) to query this data directly from your S3 buckets. With Athena, you can aggregate this data at the organizational level, generating a holistic view of your resource configurations across all your accounts. To set up aggregation of resource configuration data, see [Visualizing AWS Config data using Athena and AWS Quick](https://aws.amazon.com/blogs/mt/visualizing-aws-config-data-using-amazon-athena-and-amazon-quicksight/) on the AWS Cloud Operations and Management blog.

The following is a sample Athena query to identify all Lambda functions using a particular layer ARN:

```
WITH unnested AS (
    SELECT
      item.awsaccountid AS account_id,
      item.awsregion AS region,
      item.configuration AS lambda_configuration,
      item.resourceid AS resourceid,
      item.resourcename AS resourcename,
      item.configuration AS configuration,
      json_parse(item.configuration) AS lambda_json
    FROM
      default.aws_config_configuration_snapshot,
      UNNEST(configurationitems) as t(item)
    WHERE
      "dt" = 'latest'
      AND item.resourcetype = 'AWS::Lambda::Function'
  )
  
  SELECT DISTINCT
    region as Region,
    resourcename as FunctionName,
    json_extract_scalar(lambda_json, '$.memorySize') AS memory_size,
    json_extract_scalar(lambda_json, '$.timeout') AS timeout,
    json_extract_scalar(lambda_json, '$.version') AS version
  FROM
    unnested
  WHERE
    lambda_configuration LIKE '%arn:aws:lambda:us-east-1:111122223333:layer:AnyGovernanceLayer:24%'
```

Here are results from the query:

With the AWS Config data aggregated across the organization, you can then create a dashboard using [AWS Quick](https://aws.amazon.com/quicksight/). By importing your Athena results into Quick, you can visualize how well your Lambda functions adhere to the layer version rule. This dashboard can highlight compliant and non-compliant resources, which helps you to determine your enforcement policy, as outlined in the [next section](https://docs.aws.amazon.com/lambda/latest/dg/governance-config-detection.html#governance-config-detective-implement). The following image is an example dashboard that reports on the distribution of layer versions applied to functions within the organization.

### Phase 3: Implement and enforce

You can now optionally pair your layer version rule that you created in [phase 1](https://docs.aws.amazon.com/lambda/latest/dg/governance-config-detection.html#governance-config-detective-identify) with a remediation action through a Systems Manager automation document, which you author as a Python script written with AWS SDK for Python (Boto3). The script calls the [UpdateFunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionConfiguration.html) API action for each Lambda function, updating the function configuration with the new layer ARN. Alternatively, you could have the script submit a pull request to the code repository to update the layer ARN. This way future code deployments are also updated with the correct layer ARN.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/governance-config-detection.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/governance-config-detection.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: 3 image(s) (figures and screenshots); sentences that refer to them are kept, and the figures are not reproduced.
- Corrected from the official docs: the source says "`some configuration.layers[*].arn != CONFIG_RULE_PARAMETERS.OldLayerArn` checks if any of the Lambda layer ARNs do not match the `OldLayerArn` value. If they do not match"; https://docs.aws.amazon.com/cfn-guard/latest/ug/query-and-filtering.html (retrieved 2026-12-08) states that "By default, Guard evaluates that all values returned as a result of the query are matched against checks" and that "The `some` keyword tells Guard to ensure that one or more values from the resultant query match the check", so with `some` a function that uses the old layer together with another layer passes. The `some` keyword was removed from the rule (see the Adapted line above it) and the description of the assertion was changed to match.
- Mechanical change (MD051): the in-page fragment links (`#governance-config-detective-implement`, `#governance-config-detective-identify`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/governance-config-detection.html#<fragment>); the wording is unchanged.

## Related

- [security-governance-and-compliance](./README.md)
- [governance-config](./governance-config.md)
- [governance-code-signing](./governance-code-signing.md)
