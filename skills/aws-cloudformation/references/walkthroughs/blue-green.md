---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/blue-green.html
---

# Perform ECS blue/green deployments through CodeDeploy using CloudFormation

## Signature / Usage

To update an application running on Amazon Elastic Container Service (Amazon ECS), you can use a CodeDeploy blue/green deployment strategy. This strategy helps minimize interruptions caused by changing application versions. 

In a blue/green deployment, you create a new application environment (referred to as *green*) alongside your current, live environment (referred to as *blue*). This allows you to monitor and test the green environment before routing live traffic from the blue environment to the green environment. After the green environment is serving live traffic, you can safely terminate the blue environment.

To perform CodeDeploy blue/green deployments on ECS using CloudFormation, you include the following information in your stack template:

- A `Hooks` section that describes a `AWS::CodeDeploy::BlueGreen` hook.
- A `Transform` section that specifies the `AWS::CodeDeployBlueGreen` transform.

The following topics guide you through setting up a CloudFormation template for a blue/green deployment on ECS.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/about-blue-green-deployments.html

```json
"Transform": [
  "AWS::CodeDeployBlueGreen"
],
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/blue-green.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/blue-green.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the Topics link list (page navigation).
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/about-blue-green-deployments.html (the `Transform` section of a blue/green template); the page itself has no code.

## Related

- [walkthroughs](./README.md)
- [About blue/green deployments](./about-blue-green-deployments.md)
- [`AWS::CodeDeploy::BlueGreen` hook syntax](./blue-green-hook-syntax.md)
