---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.CreateNew.html
---

# Creating a new data model

## Signature / Usage

Follow these steps to create a new data model in Amazon DynamoDB using NoSQL Workbench.

**To create a new data model**

1. Open NoSQL Workbench, and on the main screen, choose **Create model manually**.

   A new page opens with an empty configuration for your first table. NoSQL Workbench creates all new data models with a default name (for example, untitled-2) and adds them to the **Drafts** project folder.

1. On **Table configuration screen**, specify the following:
   - **Table name** — Enter a unique name for the table.
   - **Partition key** — Enter a partition key name, and specify its type. Optionally, you can also select a more granular data type format for sample data generation.
   - If you want to add a **Sort key**, specify the sort key name and its type. Optionally, you can select a more granular data type format for sample data generation.

   > [!NOTE]
   > To learn more about primary key design, designing and using partition keys effectively, and using sort keys, see the following:  
   > [Primary key](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.CoreComponents.html#HowItWorks.CoreComponents.PrimaryKey)
   > [Best practices for designing and using partition keys effectively in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-design.html)
   > [Best practices for using sort keys to organize data in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-sort-keys.html)

1. You can add other attributes to more clearly validate your model and access patterns. To add other attributes:
   - Choose **Add an attribute**.
   - Specify the attribute name and its type.
   - Optionally, you can select a more granular data type format for sample data generation.

1. If you want to add a global secondary index, choose **Add global secondary index**. Specify the **Global secondary index name**, **Partition key** attribute, and **Projection type**.

   For more information about working with global secondary indexes in DynamoDB, see [Global secondary indexes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.html).

1. Optionally, **Add a facet**. A facet is a virtual construct in NoSQL Workbench. It is not a functional construct in DynamoDB. Facets in NoSQL Workbench help you visualize an application's different data access patterns for DynamoDB with only a subset of the data in a table.

   > [!NOTE]
   > We recommend you use [Adding and validating access patterns](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.AccessPatterns.html) to visualize how your application will access data in DynamoDB instead of Facets. Access patterns mirror your actual database interactions and help you build the correct data model for your use case, although facets are non-functional visualizations.

   Choose **Add facet**. Specify the following:
   - The **Facet name**.
   - A **Partition key alias** to help distinguish this facet view.
   - A **Sort key alias** if you provided a **Sort key** for the table.
   - Choose the **Attributes** that are part of this facet.

   Repeat this step if you want to add more facets.

1. Finally, choose **Save** to create the table.

1. If you need other **Tables** or **Global Secondary Indexes**, choose the **\+** icon above the table you just created.

### Importing an existing data model

You can use NoSQL Workbench for Amazon DynamoDB to build a data model by importing and modifying an existing model. You can import data models in either NoSQL Workbench model format or in [AWS CloudFormation JSON template format](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dynamodb-table.html).

**To import a data model**

1. Open NoSQL Workbench, and on the main screen, choose **Import model**. You can import either a NoSQL Workbench model format or CloudFormation JSON template.

1. You can add the imported model to an existing project or create a new project. If you don't choose a different project, your model is added to the drafts project folder.

1. Choose **Browse your desktop** and select a model to import from your computer.

1. After your model is imported, you can add access patterns, edit tables or indexes, and modify the data locally.

### Editing an existing data model

**To edit an existing model**

1. To begin making changes to an existing model, open the model in the modeler page.

1. In the resource selector panel, you see the list of **Tables** and **Global Secondary Indexes**.

1. To edit a **Table** or a **Global Secondary Index**, first choose its name in the resource selector panel, and then use the action icons at the top. Available actions are **Delete**, **Duplicate**, and **Edit**.

1. If you want to edit **Model details**, choose the three-dot icon next to the model name.

1. From there, you can choose **Edit model details** and edit the information accordingly.

1. You can also **Duplicate**, **Move**, **Delete**, and **Export** the model from the same menu.

1. To change to another model, you can either go through the main screen again, or use the model selection dropdown.

### Adding sample data to a data model

**To auto-generate sample data**

1. Open NoSQL Workbench, and on the main screen, choose the name of the model that you want to add sample data to.

1. Choose the additional actions (three-dot icon) in the main content toolbar and choose **Add sample data**.

1. Enter the number of items of sample data that you would like to generate, then choose **Confirm**.

1. Auto-generating sample data helps you generate between 1 to 5000 rows of data for immediate use. You can specify a granular sample data type to create realistic data based on your design and testing needs. To use the capability to generate realistic data, you need to specify the sample data type format for your attributes in the Data modeler. See [Creating a new data model](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.CreateNew.html) for specifying sample data type formats.

**To add sample data one item at a time**

1. Open the model you want to edit then choose the table you want to add sample data to. Choose the additional actions (three-dot icon) in the main content toolbar and choose **Edit data**.

1. Now you can add, delete, and edit rows. After you have made necessary changes, choose **Save**.

### Adding and validating access patterns

You can use NoSQL Workbench for Amazon DynamoDB to create, store, and validate *access patterns*.

> [!NOTE]
> See [Identify your data access patterns](https://docs.aws.amazon.com/prescriptive-guidance/latest/dynamodb-data-modeling/step3.html) for more details on identifying the right access patterns.

**To create an access pattern**

1. Open NoSQL Workbench, and on the main screen, choose the name of the model that you want to add access patterns to.

1. On the left side, choose the **Access patterns** tab, and choose the **\+** icon.

1. On the next screen, provide a **Name**, an optional **Description**, the **Type** of the access pattern, and the **Table** or **Global Secondary Index** to test the access pattern against.

   > [!NOTE]
   > NoSQL Workbench currently supports the following operations for access patterns: `Scan`, `Query`, `GetItem`, `PutItem`, `UpdateItem`, `DeleteItem`. Amazon DynamoDB supports a broader list of operations.

1. After you create an access pattern, you can switch to the **Validate** tab to verify that your data model is designed to return expected results for the access pattern. See [Adding sample data to a data model](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.AddData.html) for details on how to auto-generate sample data for your tables. Different types of access patterns support different input parameters.

   > [!NOTE]
   > To validate access patterns, NoSQL Workbench starts a separate DynamoDB local database on port `8001` (by default) with tables and indexes stored in memory.  
   > NoSQL Workbench automatically adds the sample data from your model to the temporary tables.
   > If you edit the sample data or the data model itself, NoSQL Workbench updates the temporary tables.
   > This temporary database is erased when you close the application.

**To edit your access patterns**

1. Open NoSQL Workbench, and on the main screen, choose the name of the model that you want to edit access patterns for.

1. On the left side, choose the **Access patterns** tab.

1. To edit an access pattern, choose it from the list on the left.

1. In the top bar, choose **Edit**.

### Importing sample data from a CSV file

If you have preexisting sample data in a CSV file, you can import it into NoSQL Workbench. This enables you to quickly populate your model with sample data without having to enter it line by line.

The column names in the CSV file must match the attribute names in your data model, but they do not need to be in the same order. For example, if your data model has attributes called `LoginAlias`, `FirstName`, and `LastName`, your CSV columns could be `LastName`, `FirstName`, and `LoginAlias`.

You can import up to 150 rows at a time from a CSV file.

**To import data from a CSV file into NoSQL Workbench**

1. To import CSV data to a **Table**, first choose the table name in the resource panel, and then choose the additional actions (three-dot icon) in the main content toolbar.

1. Choose **Import sample data**.

1. Choose your CSV file and choose **Open**. The CSV data appends to your table.

### Facets

 In NoSQL Workbench, *Facets* give you a way to view a subset of the data in a table, without having to see records that don't meet the constraints of the facet. Facets are considered a visual data modeling tool, and don't exist as a usable construct in DynamoDB, as they are purely an aid to modeling of access patterns.

> [!NOTE]
> We recommend you use [Adding and validating access patterns](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.AccessPatterns.html) to visualize how your application will access data in DynamoDB instead of Facets. Access patterns mirror your actual database interactions and help you build the correct data model for your use case, although facets are non-functional visualizations.

**To create a facet**

1. In the resource selector panel, choose a **Table** you want to edit

1. In the top bar, choose **Edit**.

1. Scroll down to the **Facet filters** section.

1. Choose **Add facet**. Specify the following:
   - The **Facet name**.
   - A **Partition key alias** to help distinguish this facet view.
   - A **Sort key alias** if you provided a **Sort key** for the table.
   - Choose the **Attributes** that are part of this facet.

   Repeat this step if you want to add more facets.

### Viewing all tables in a data model using aggregate view

The aggregate view in NoSQL Workbench for Amazon DynamoDB allows you to visualize all the tables and indexes in a data model. For each table, the following information appears:
- Table column names
- Sample data
- All global secondary indexes that are associated with the table. NoSQL Workbench displays the following information for each index:
  - Index column names
  - Sample data

**To view all table information**

1. Open NoSQL Workbench, and on the main screen, choose the name of the model that you want to open.

1. In the top bar, choose **Aggregate view**. You see the data across all tables and indexes on the same screen.

**To export aggregate view as images**

1. With **Aggregate view** selected, choose the three-dot icon and choose **Export aggregate view**

1. An archive with PNG images of all tables and indexes is available for download.

### Exporting a data model

After you create a data model using NoSQL Workbench for Amazon DynamoDB, you can save and export the model in either NoSQL Workbench model format or [AWS CloudFormation JSON template format](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dynamodb-table.html).

**To export a data model**

1. Open NoSQL Workbench, and on the main screen, choose the name of the model that you want to edit.

1. Choose the three-dot icon next to the data model name and choose **Export model**.

1. Choose whether to export your data model in NoSQL Workbench model format or CloudFormation JSON template format.
   - Choose **NoSQL Workbench model** format if you want to share your model with other team members using NoSQL Workbench or import it into NoSQL Workbench later.
   - Choose **CloudFormation JSON template** format if you want to deploy your model directly to AWS or integrate it into your infrastructure-as-code workflow.

### Committing a data model to DynamoDB

 When you are satisfied with your data model, you can commit the model to Amazon DynamoDB.

> [!NOTE]
> This action creates server-side resources in AWS for the tables and global secondary indexes represented in the data model.
> NoSQL Workbench creates tables and indexes with on-demand capacity by default.

**To commit the data model to DynamoDB**

1. Open NoSQL Workbench, and on the main screen, choose the name of the model that you want to commit.

1. In the top bar, choose **Commit**.

1. Choose an existing connection, or create a new connection by choosing **Add new connection**.
   - To add a new connection, specify the following information:
     - **Account Alias**
     - **AWS Region**
     - **Access key ID**
     - **Secret access key**

     For more information about how to obtain the access keys, see [Getting an AWS access key](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SettingUp.DynamoWebService.html#SettingUp.DynamoWebService.GetCredentials).
   - You can optionally specify the following:
     - [**Session token**](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_use-resources.html)
     - [**IAM role ARN**](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns)

1. If you prefer to use [DynamoDB local](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DynamoDBLocal.html):

   1. Choose the **Local connection** tab.

   1. Choose **Add new connection**.

   1. Specify the **Connection name** and **Port**.

      > [!NOTE]
      > To use DynamoDB local, turn it on by using the **DynamoDB local** toggle at the bottom left of the NoSQL Workbench screen.

1. Choose **Commit**.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/getting-started-step-1.html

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

### Sample data models for NoSQL Workbench

The home page for the modeler displays a number of sample models that ship with the NoSQL Workbench. This section describes these models and their potential uses.

#### Employee data model

This data model is an introductory model. It represents an employee’s basic details such as a unique alias, first name, last name, designation, manager, and skills.

This data model depicts a few techniques such as handling complex attribute such as having more than one skill. This model is also an example of one-to-many relationship through the manager and their reporting employees that has been achieved by the secondary index DirectReports.

The access patterns facilitated by this data model are:
- Retrieval of an employee record using the employee’s login alias, facilitated by a table called `Employee`.
- Search for employees by name, facilitated by the Employee table’s global secondary index called `Name`.
- Retrieval of all direct reports of a manager using the manager’s login alias, facilitated by the Employee table’s global secondary index called `DirectReports`.

#### Discussion forum data model

This data model represents a discussion forums. Using this model customers can engage with the developer community, ask questions, and respond to other customers' posts. Each AWS service has a dedicated forum. Anyone can start a new discussion thread by posting a message in a forum, and each thread receives any number of replies.

The access patterns facilitated by this data model are:
- Retrieval of a forum record using the forum’s name, facilitated by a table called `Forum`.
- Retrieval of a specific thread or all threads for a forum, facilitated by a table called `Thread`.
- Search for replies using the posting user’s email address, facilitated by the Reply table’s global secondary index called `PostedBy-Message-Index`.

#### Music library data model

This data model represents a music library that has a large collection of songs and showcases its most downloaded songs in near-real time.

The access patterns facilitated by this data model are:
- Retrieval of a song record, facilitated by a table called `Songs`.
- Retrieval of a specific download record or all download records for a song, facilitated by a table called `Songs`.
- Retrieval of a specific monthly download count record or all monthly download count records for a song, facilitated by a table called `Song`.
- Retrieval of all records (including song record, download records, and monthly download count records) for a song, facilitated by a table called `Songs`.
- Search for most downloaded songs, facilitated by the Songs table’s global secondary index called `DownloadsByMonth`.

#### Ski resort data model

This data model represents a ski resort that has a large collection of data for each ski lift collected daily.

The access patterns facilitated by this data model are:
- Retrieval of all data for a given ski lift or overall resort, dynamic and static, facilitated by a table called `SkiLifts`.
- Retrieval of all dynamic data (including unique lift riders, snow coverage, avalanche danger, and lift status) for a ski lift or the overall resort on a specific date, facilitated by a table called `SkiLifts`.
- Retrieval of all static data (including if the lift is for experienced riders only, vertical feet the lift rises, and lift riding time) for a specific ski lift, facilitated by a table called `SkiLifts`.
- Retrieval of date of data recorded for a specific ski lift or the overall resort sorted by total unique riders, facilitated by the SkiLifts table's global secondary index called `SkiLiftsByRiders`.

#### Credit card offers data model

This data model is used by a Credit Card Offers Application.

A credit card provider produces offers over time. These offers include balance transfers without fees, increased credit limits, lower interest rates, cash back, and airline miles. After a customer accepts or declines these offers, the respective offer status is updated accordingly.

The access patterns facilitated by this data model are:
- Retrieval of account records using `AccountId`, as facilitated by the main table.
- Retrieval of all the accounts with few projected items, as facilitated by the secondary index `AccountIndex`.
- Retrieval of accounts and all the offer records associated with those accounts by using `AccountId`, as facilitated by the main table.
- Retrieval of accounts and specific offer records associated with those accounts by using `AccountId` and `OfferId`, as facilitated by the main table.
- Retrieval of all `ACCEPTED/DECLINED` offer records of specific `OfferType` associated with accounts using `AccountId`, `OfferType`, and `Status`, as facilitated by the secondary index `GSI1`.
- Retrieval of offers and associated offer item records using `OfferId`, as facilitated by the main table.

#### Bookmarks data model

This data model is used store bookmarks for customers.

A customer can have many bookmarks and a bookmark can belong to many customers. This data model represents a many-to-many relationship.

The access patterns facilitated by this data model are:
- A single query by `customerId` can now return customer data as well as bookmarks.
- A query `ByEmail` index returns customer data by email address. Note that bookmarks are not retrieved by this index.
- A query `ByUrl` index gets bookmarks data by URL. Note that this index has customerId as the sort key because the same URL can be bookmarked by multiple customers.
- A query `ByCustomerFolder` index gets bookmarks by folder for each customer.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.CreateNew.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.CreateNew.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.ImportExisting.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.ImportExisting.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Importing an existing data model" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.Edit.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.Edit.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Editing an existing data model" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.AddData.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.AddData.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Adding sample data to a data model" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.AccessPatterns.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.AccessPatterns.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Adding and validating access patterns" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.ImportCSV.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.ImportCSV.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Importing sample data from a CSV file" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.Facets.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.Facets.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Facets" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.AggregateView.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.AggregateView.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Viewing all tables in a data model using aggregate view" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.ExportModel.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.ExportModel.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Exporting a data model" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.Commit.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.Modeler.Commit.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Committing a data model to DynamoDB" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.SampleModels.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/workbench.SampleModels.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Sample data models for NoSQL Workbench" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/getting-started-step-1.html (retrieved 2026-12-02): the "Committing a data model to DynamoDB" section states that NoSQL Workbench creates tables and indexes with on-demand capacity by default, and the snippet is an `aws dynamodb create-table` command with `--billing-mode PAY_PER_REQUEST` (`getting-started-with-dynamodb/getting-started-step-1.md`). The command creates a table in the AWS account that your credentials point to.
- Omitted: the "Topics" link list of "Sample data models for NoSQL Workbench" (the section headings below replace it).

## Related

- [nosql-workbench](./README.md)
- [workbench-settingup](./workbench-settingup.md)
- [workbench-querybuilder-connect](./workbench-querybuilder-connect.md)
