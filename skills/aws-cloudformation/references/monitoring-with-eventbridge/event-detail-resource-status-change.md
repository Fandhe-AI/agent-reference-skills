---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-resource-status-change.html
---

# Resource Status Change event detail

## Signature / Usage

Below are the detail fields for Resource Status Change events.

The `source` and `detail-type` fields are included because they contain specific values for events.

```json
{
  . . .,
  "detail-type": "CloudFormation Resource Status Change",
  "source": "aws.cloudformation",
  . . .,
  "detail": {
    "stack-id" : "string",
    "logical-resource-id" : "string",
    "physical-resource-id": "string",
    "status-details": {
        "status": "string",
        "status-reason": "string"
    },
     "resource-type": "string",
     "client-request-token": "string"
  }
}
```

`detail-type`
Identifies the type of event.  
For resource status events, this value is `CloudFormation Resource Status Change`.

`source`
Identifies the service that generated the event. For CloudFormation events, this value is `aws.cloudformation`.

`detail`
A JSON object that contains information about the event. The service generating the event determines the content of this field.  
For resource status events, this data includes:    
`stack-id`
The unique stack ID that's associated with the stack.  
`logical-resource-id`
The logical name of the resource as specified in the template.  
`physical-resource-id`
The name or unique identifier that corresponds to a physical instance ID of a resource supported by CloudFormation.  
`status-details`  
`status`
Status of the resource.  
`status-reason`
Status reason of the resource.  
`resource-type`
Type of resource. For example, `AWS::S3::Bucket`.  
`client-request-token`
An access token used to call the API. All events that are initiated by a given stack operation are assigned the same client request token, which you can use to track operations. Stack operations that are initiated from the console use the token format *Console-StackOperation-ID*, which helps you to easily identify the stack operation. For example, if you create a stack using the console, each resulting stack event would be assigned the same token in the following format: `Console-CreateStack-7f59c3cf-00d2-40c7-b2ff-e75db0987002`.

**Example: Resource Status Change event**
The following is an example resource status event. This event details that CloudFormation has successfully created the requested resource, an Amazon S3 bucket, in the specified stack.  

```json
{
    "version":"0",
    "id":"6a7e8feb-b491-4cf7-a9f1-bf3703467718",
    "detail-type":"CloudFormation Resource Status Change",
    "source":"aws.cloudformation",
    "account":"111122223333",
    "time":"2017-12-22T18:43:48Z",
    "region":"us-west-1",
    "resources":[
        "arn:aws:cloudformation:us-west-1:111122223333:stack/teststack"
    ],
    "detail":{
        "stack-id":"arn:aws:cloudformation:us-west-1:111122223333:stack/teststack",
        "logical-resource-id":"my-s3-bucket",
        "physical-resource-id":"arn:aws:s3:::my-s3-bucket-us-east-1",
        "status-details":{
            "status":"CREATE_COMPLETE",
            "status-reason":""
        },
        "resource-type":"AWS::S3::Bucket",
        "client-request-token":""
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-resource-status-change.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-resource-status-change.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [monitoring-with-eventbridge](./README.md)
- [Creating a custom event pattern for an EventBridge rule](./eventbridge-using-events-rules-patterns.md)
- [CloudFormation events detail reference](./events-detail-reference.md)
- [Stack Status Change event detail](./event-detail-stack-status-change.md)
- [Drift Detection Status Change event detail](./event-detail-stack-drift-detection-change.md)
- [StackSet Status Change event detail](./event-detail-stackset-status-change.md)
- [StackSet Stack Instance Status Change event detail](./event-detail-stackset-stack-instance-status-change.md)
- [StackSet Operation Status Change event detail](./event-detail-stackset-operation-status-change.md)
- [Repository Sync Status Change event detail](./event-detail-respository-sync-status-change.md)
- [Resource Sync Status Change event detail](./event-detail-resource-sync-status-change.md)
