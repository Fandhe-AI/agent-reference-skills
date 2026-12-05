---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dynamodb-resources-first-time-users.html
---

# Amazon DynamoDB resources for first-time users

## Signature / Usage

We recommend that first time users begin by reading the following sections, and refer to them as needed.

|  |  | 
| --- |--- |
| **[Service highlights and pricing](https://aws.amazon.com/dynamodb/)**<br />Provides a general product overview of DynamoDB, common use cases, service highlights, and pricing. | **[DynamoDB resources](https://aws.amazon.com/dynamodb/resources/)**<br />Videos, tutorials, and prescriptive guidance that introduces you to the service, concepts of data modeling, and core features and capabilities. | 
| **[Getting started](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GettingStartedDynamoDB.html)**<br />Information on setting up DynamoDB, creating sample tables, and uploading data. | **[DynamoDB basics course](https://explore.skillbuilder.aws/learn/course/external/view/elearning/16104/amazon-dynamodb-basics)**<br />Free digital course that teaches the fundamentals of DynamoDB, including table design, data types, and basic operations. | 
| **[DynamoDB Nuggets](https://www.youtube.com/playlist?list=PLhr1KZpdzukemNOO71Hca0GpjG0QmXwEd)**<br />Short, focused video tutorials that explain key DynamoDB concepts and features. | **[DynamoDB code samples repository](https://github.com/aws-samples/aws-dynamodb-examples)**<br />Practical DynamoDB code examples in various programming languages. | 
| **[Free DynamoDB training](https://skillbuilder.aws/learn/WC3K4Y4S5N/amazon-dynamodb-getting-started/)**<br />AWS provides free digital training courses that cover DynamoDB concepts, features, and best practices. | **[NoSQL Workbench for DynamoDB](https://youtu.be/p5va6ZX9_o0)**<br />Unified visual tool that provides data modeling, data visualization, and query development features. | 
| **[DynamoDB Design Patterns](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/best-practices.html)**<br />Best practices and data modeling examples for different use cases with practical code samples. | **[Hands-on Tutorials](https://aws.amazon.com/tutorials/create-nosql-table/)**<br />Step-by-step tutorials in the AWS Management Console that guide you through common DynamoDB tasks. | 
| **[Migrating to DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/migration-guide.html)**<br />Overview of the process, tools, and strategies for migrating a database into DynamoDB. | **[AWS Well-Architected Lens for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-wal.html)**<br />Architectural best practices for designing and operating reliable, secure, efficient, and cost-effective applications using DynamoDB. | 

### Amazon DynamoDB additional best practices for first-time users

After you complete the preceding sections, read these sections:
- **[DynamoDB throughput capacity](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/capacity-mode.html)** 

  Provides an overview of the two throughput modes available for DynamoDB and considerations in selecting the appropriate capacity mode for your application. On-demand mode is the default and recommended throughput option for most DynamoDB workloads.
- **[Best practices for designing and architecting with DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/best-practices.html)** 

  Identify and address issues to maximize performance and minimize costs when working with DynamoDB.

### AWS CLI resources

If you want to use the AWS Command Line Interface (AWS CLI), you can use these documents to help you get started:
- **[AWS CLI documentation](https://docs.aws.amazon.com/cli/)** 

   This section provides information on downloading the AWS CLI, getting the AWS CLI working on your system, and providing your AWS credentials. 
- **[AWS CLI documentation for DynamoDB](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dynamodb/index.html)** 

   This separate document covers all of the AWS CLI for DynamoDB commands, including syntax and examples. 

### Programming resources

You can write application programs to use the DynamoDB API with a variety of popular programming languages. Here are some resources:
- **[Tools for Amazon Web Services](https://aws.amazon.com/developer/tools/)** 

   AWS provides a number of software development kits (SDKs) with support for DynamoDB. You can code for DynamoDB using Java, .NET, PHP, Ruby, and other languages. These SDKs can greatly simplify your application development by formatting your requests to DynamoDB, parsing responses, and providing retry logic and error handling. 
- **[DynamoDB API Reference](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/Welcome.html)**

   If you don't want to use the AWS SDKs, you can interact with DynamoDB directly using the DynamoDB API. This document covers all of the DynamoDB API operations, including syntax and examples. You can find troubleshooting tips and information on creating and authenticating requests and handling responses in this section. 

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AccessingDynamoDB.html

```
aws dynamodb create-table \
    --table-name Music \
    --attribute-definitions \
        AttributeName=Artist,AttributeType=S \
        AttributeName=SongTitle,AttributeType=S \
    --key-schema AttributeName=Artist,KeyType=HASH AttributeName=SongTitle,KeyType=RANGE \
    --billing-mode PAY_PER_REQUEST \
    --table-class STANDARD
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dynamodb-resources-first-time-users.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dynamodb-resources-first-time-users.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AccessingDynamoDB.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because this page lists the AWS CLI resources for DynamoDB and the borrowed `create-table` command is the first AWS CLI example of the Accessing DynamoDB page.
- The AWS CLI in general is covered by the aws-cli skill and the AWS SDKs by aws-sdk-js, aws-sdk-python and aws-sdk-rust; this skill covers DynamoDB only.
<!-- markdownlint-disable MD037 -->
- Corrected from the official docs: the source says "** [DynamoDB API Reference]"; the space just inside the emphasis marker was removed (MD037); the wording is unchanged.
<!-- markdownlint-enable MD037 -->

## Related

- [getting-started-with-dynamodb](./README.md)
- [accessingdynamodb](./accessingdynamodb.md)
- [settingup-dynamowebservice](./settingup-dynamowebservice.md)
- [extenddb-starting](./extenddb-starting.md)
- [dynamodblocal-downloadingandrunning](./dynamodblocal-downloadingandrunning.md)
- [gettingstarteddynamodb](../overview/gettingstarteddynamodb.md)
