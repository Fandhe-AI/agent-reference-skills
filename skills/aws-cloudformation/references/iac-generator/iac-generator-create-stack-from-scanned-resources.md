---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/iac-generator-create-stack-from-scanned-resources.html
---

# Create a CloudFormation stack from scanned resources

## Signature / Usage

After you create your template, use the **Canvas** view to preview its resources and their relationships before creating the stack and importing the scanned resources.

**To create the stack and import the scanned resources**

1. Open the [IaC generator page](https://console.aws.amazon.com/cloudformation/home?#iac-generator) of the CloudFormation console.

1. On the navigation bar at the top of the screen, choose the AWS Region for your template.

1. Choose the **Templates** tab, and then choose the name of your template to view more information.

1. On the **Template definition** tab, at the top of the **Template** section, you can switch the template from YAML to JSON syntax based on your preference.

1. Review the details of your template to make sure everything is set up correctly. To make it easier to review and understand the template, you can switch from the default code view to a graphical view of the infrastructure described in the template. To do so, under **Template**, choose **Canvas** instead of **Template**.

    **Canvas actions**
   - To focus on the details of a specific resource within your template, double-click a card to bring up the **Resource properties** panel.
   - To visually arrange and organize cards on the canvas, choose **Arrange** from the upper left of the canvas.
   - To zoom in and out of your canvas, use the zoom controls in the lower right of the canvas.

1. To view a specific resource in the console, choose the **Template resources** tab and then choose the physical ID of the resource you want to look at. This takes you to the console for that specific resource. You can also add, remove, and resync resources in the template definition from the **Template resources** tab.

1. On the **Template definition** tab, IaC generator might issue warnings about resources that contain write-only properties. After reviewing the warnings, you can download the generated template and make any necessary changes. For more information, see [Resolve write-only properties](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/generate-IaC-write-only-properties.html).

1. When you are satisfied with your template definition, on the **Template definition** tab, choose **Import to stack** and then choose **Next**.

1. On the **Specify stack** panel of the **Specify stack details** page, enter the name of your stack, and then choose **Next**.

1. Review and enter the parameters for the stack. Choose **Next**.

1. Review your options on the **Review changes** page and choose **Next**.

1. Review your details on the **Review and import** page and choose **Import resources**.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/iac-generator-create-template-from-scanned-resources.html

```
aws cloudformation create-generated-template --region {{us-east-1}} \
 --generated-template-name {{MyTemplate}} \
  --resources {{file://resources.json}}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/iac-generator-create-stack-from-scanned-resources.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/iac-generator-create-stack-from-scanned-resources.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/iac-generator-create-template-from-scanned-resources.html (retrieved 2026-12-02): the command that generates the template which this page's console procedure imports as a stack. The source page has no code of its own.

## Related

- [iac-generator](./README.md)
- [Create a CloudFormation template from resources scanned with IaC generator](./iac-generator-create-template-from-scanned-resources.md)
- [Resolve write-only properties](./generate-iac-write-only-properties.md)
