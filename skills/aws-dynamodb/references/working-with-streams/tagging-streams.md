---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.Streams.html
---

# Tagging DynamoDB Streams

## Signature / Usage

**Tagging on creation not supported**

DynamoDB Streams does not currently support tagging on creation. You can only add tags to existing streams.

You can use the Amazon DynamoDB console, AWS Command Line Interface (AWS CLI), or AWS SDK to manage tags on existing DynamoDB Streams. You can then activate these user-defined tags so that they appear on the AWS Billing and Cost Management console for cost allocation tracking. For more information, see [Using DynamoDB tags to create cost allocation reports](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.html#CostAllocationReports).

### Tagging existing streams (AWS Management Console)

You can use the DynamoDB console to add, edit, or delete tags for existing streams.

**To tag an existing stream (console)**

Open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. In the navigation pane, choose **Tables**.

1. Choose the table whose stream you want to tag.

1. Choose the **Exports and streams** tab.

1. In the **DynamoDB stream details** section, choose **Manage tags**.

1. Add the tags you want and choose **Save**.

   For information about tag structure, see [Tagging restrictions in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.html#TaggingRestrictions).

The following screenshot shows the **Manage tags** page for a DynamoDB stream, where you add key-value tag pairs and then choose **Save changes**.

### Tagging existing streams (AWS CLI)

The following examples show how to use the AWS CLI to tag existing streams and list tags for a stream.

**To tag an existing stream (AWS CLI)**
- The following example adds the `Owner` tag with a value of `blueTeam` to an existing stream on the `Movies` table:

  ```
  aws dynamodb tag-resource \
      --resource-arn arn:aws:dynamodb:us-east-1:111122223333:table/Movies/stream/2024-01-01T00:00:00.000 \
      --tags Key=Owner,Value=blueTeam
  ```

**To list all tags for a stream (AWS CLI)**
- The following example lists all the tags that are associated with a stream on the `Movies` table:

  ```
  aws dynamodb list-tags-of-resource \
      --resource-arn arn:aws:dynamodb:us-east-1:111122223333:table/Movies/stream/2024-01-01T00:00:00.000
  ```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.Streams.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.Streams.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source inconsistency: the streamsmain.md page (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streamsmain.html, retrieved 2026-12-02) says "Adding tags to DynamoDB Streams and using attribute-based access control (ABAC) with DynamoDB Streams aren't supported."; the source of this page, tagging-streams.md of this skill (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.Streams.html, retrieved 2026-12-02) states that "You can use the Amazon DynamoDB console, AWS Command Line Interface (AWS CLI), or AWS SDK to manage tags on existing DynamoDB Streams" and `references/working-with-tables/tagging.md` (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.html, retrieved 2026-12-02) states "Currently, DynamoDB Streams usage cannot be tagged." Read this as: tagging on creation is not supported (Tagging.Streams); whether an existing stream can be tagged differs between the pages, so check the current DynamoDB documentation before relying on either statement.
- Omitted: the images and the videos (image links) of the source page; the text that introduces them is kept.
- Omitted: the "Topics" link list of the source page; the category README lists the pages.

## Related

- [working-with-streams](./README.md)
- [streamsmain](./streamsmain.md)
- [streams](./streams.md)
- [time-to-live-ttl-streams](./time-to-live-ttl-streams.md)
