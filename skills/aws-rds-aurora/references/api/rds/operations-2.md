---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service operations (rds) (part 2/9)

## Signature / Usage

Operations of `rds` (sdkId `RDS`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateDBClusterParameterGroup`

- Creates a new DB cluster parameter group.<br>Parameters in a DB cluster parameter group apply to all of the instances in a DB cluster.<br>A DB cluster parameter group is initially created with the default parameters for the database engine used by instances in the DB cluster. To provide custom values for any of the parameters, you must modify the group after creating it using `ModifyDBClusterParameterGroup`. Once you've created a DB cluster parameter group, you need to associate it with your DB cluster using `ModifyDBCluster`.<br>When you associate a new DB cluster parameter group with a running Aurora DB cluster, reboot the DB instances in the DB cluster without failover for the new DB cluster parameter group and associated settings to take effect.<br>When you associate a new DB cluster parameter group with a running Multi-AZ DB cluster, reboot the DB cluster without failover for the new DB cluster parameter group and associated settings to take effect.<br>Important:<br>After you create a DB cluster parameter group, you should wait at least 5 minutes before creating your first DB cluster that uses that DB cluster parameter group as the default parameter group. This allows Amazon RDS to fully complete the create action before the DB cluster parameter group is used as the default for a new DB cluster. This is especially important for parameters that are critical when creating the default database for a DB cluster, such as the character set for the default database defined by the `character_set_database` parameter. You can use the Parameter Groups option of the [Amazon RDS console](https://console.aws.amazon.com/rds/) or the `DescribeDBClusterParameters` operation to verify that your DB cluster parameter group has been created or modified.<br>For more information on Amazon Aurora, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=CreateDBClusterParameterGroup`
- CLI: `aws rds create-db-cluster-parameter-group`
- boto3: `create_db_cluster_parameter_group` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBClusterParameterGroup`

Request (`CreateDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of the DB cluster parameter group.<br>Constraints:<br>- Must not match the name of an existing DB cluster parameter group.<br>Note:<br>This value is stored as a lowercase string. |
| `DBParameterGroupFamily` | string | yes |  | The DB cluster parameter group family name. A DB cluster parameter group can be associated with one and only one DB cluster parameter group family, and can be applied only to a DB cluster running a database engine and engine version compatible with that DB cluster parameter group family.<br>Aurora MySQL<br>Example: `aurora-mysql5.7`, `aurora-mysql8.0`<br>Aurora PostgreSQL<br>Example: `aurora-postgresql14`<br>RDS for MySQL<br>Example: `mysql8.0`<br>RDS for PostgreSQL<br>Example: `postgres13`<br>To list all of the available parameter group families for a DB engine, use the following command:<br>`aws rds describe-db-engine-versions --query "DBEngineVersions[].DBParameterGroupFamily" --engine <engine>`<br>For example, to list all of the available parameter group families for the Aurora PostgreSQL DB engine, use the following command:<br>`aws rds describe-db-engine-versions --query "DBEngineVersions[].DBParameterGroupFamily" --engine aurora-postgresql`<br>Note:<br>The output contains duplicates.<br>The following are the valid DB engine values:<br>- `aurora-mysql`<br>- `aurora-postgresql`<br>- `mysql`<br>- `postgres` |
| `Description` | string | yes |  | The description for the DB cluster parameter group. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the DB cluster parameter group. |

Response (`CreateDBClusterParameterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterParameterGroup` | [DBClusterParameterGroup](shapes-1.md#dbclusterparametergroup) |  |  |

Errors: [`DBParameterGroupAlreadyExistsFault`](shapes-1.md#dbparametergroupalreadyexistsfault), [`DBParameterGroupQuotaExceededFault`](shapes-1.md#dbparametergroupquotaexceededfault)

Example from the model (`smithy.api#examples` of `CreateDBClusterParameterGroup`, lines 5789-5805 of the model file, verbatim): To create a DB cluster parameter group

```json
          {
            "title": "To create a DB cluster parameter group",
            "documentation": "The following example creates a DB cluster parameter group.",
            "input": {
              "DBClusterParameterGroupName": "mydbclusterparametergroup",
              "DBParameterGroupFamily": "aurora5.6",
              "Description": "My new cluster parameter group"
            },
            "output": {
              "DBClusterParameterGroup": {
                "DBClusterParameterGroupName": "mydbclusterparametergroup",
                "DBParameterGroupFamily": "aurora5.6",
                "Description": "My new cluster parameter group",
                "DBClusterParameterGroupArn": "arn:aws:rds:us-east-1:123456789012:cluster-pg:mydbclusterparametergroup"
              }
            }
          }
```

### `CreateDBClusterSnapshot`

- Creates a snapshot of a DB cluster.<br>For more information on Amazon Aurora, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=CreateDBClusterSnapshot`
- CLI: `aws rds create-db-cluster-snapshot`
- boto3: `create_db_cluster_snapshot` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBClusterSnapshot`

Request (`CreateDBClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | yes |  | The identifier of the DB cluster snapshot. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster1-snapshot1` |
| `DBClusterIdentifier` | string | yes |  | The identifier of the DB cluster to create a snapshot for. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match the identifier of an existing DBCluster.<br>Example: `my-cluster1` |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | The tags to be assigned to the DB cluster snapshot. |

Response (`CreateDBClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshot` | [DBClusterSnapshot](shapes-3.md#dbclustersnapshot) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterSnapshotAlreadyExistsFault`](shapes-1.md#dbclustersnapshotalreadyexistsfault), [`InvalidDBClusterSnapshotStateFault`](shapes-2.md#invaliddbclustersnapshotstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`SnapshotQuotaExceededFault`](shapes-2.md#snapshotquotaexceededfault)

Example from the model (`smithy.api#examples` of `CreateDBClusterSnapshot`, lines 5898-5932 of the model file, verbatim): To create a DB cluster snapshot

```json
          {
            "title": "To create a DB cluster snapshot",
            "documentation": "The following example creates a DB cluster snapshot.",
            "input": {
              "DBClusterSnapshotIdentifier": "mydbcluster",
              "DBClusterIdentifier": "mydbclustersnapshot"
            },
            "output": {
              "DBClusterSnapshot": {
                "AvailabilityZones": [
                  "us-east-1a",
                  "us-east-1b",
                  "us-east-1e"
                ],
                "DBClusterSnapshotIdentifier": "mydbclustersnapshot",
                "DBClusterIdentifier": "mydbcluster",
                "SnapshotCreateTime": "2019-06-18T21:21:00.469Z",
                "Engine": "aurora-mysql",
                "AllocatedStorage": 1,
                "Status": "creating",
                "Port": 0,
                "VpcId": "vpc-6594f31c",
                "ClusterCreateTime": "2019-04-15T14:18:42.785Z",
                "MasterUsername": "myadmin",
                "EngineVersion": "5.7.mysql_aurora.2.04.2",
                "LicenseModel": "aurora-mysql",
                "SnapshotType": "manual",
                "PercentProgress": 0,
                "StorageEncrypted": true,
                "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/AKIAIOSFODNN7EXAMPLE",
                "DBClusterSnapshotArn": "arn:aws:rds:us-east-1:123456789012:cluster-snapshot:mydbclustersnapshot",
                "IAMDatabaseAuthenticationEnabled": false
              }
            }
          }
```

### `CreateDBInstance`

- Creates a new DB instance.<br>The new DB instance can be an RDS DB instance, or it can be a DB instance in an Aurora DB cluster. For an Aurora DB cluster, you can call this operation multiple times to add more than one DB instance to the cluster.<br>For more information about creating an RDS DB instance, see [Creating an Amazon RDS DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_CreateDBInstance.html) in the Amazon RDS User Guide.<br>For more information about creating a DB instance in an Aurora DB cluster, see [Creating an Amazon Aurora DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.CreateInstance.html) in the Amazon Aurora User Guide.
- HTTP: `POST /` with `Action=CreateDBInstance`
- CLI: `aws rds create-db-instance`
- boto3: `create_db_instance` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:CreateTenantDatabase`, `iam:PassRole`

Request (`CreateDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBName` | string | no |  | The meaning of this parameter differs according to the database engine you use.<br>Amazon Aurora MySQL<br>The name of the database to create when the primary DB instance of the Aurora MySQL DB cluster is created. If this parameter isn't specified for an Aurora MySQL DB cluster, no database is created in the DB cluster.<br>Constraints:<br>- Must contain 1 to 64 alphanumeric characters.<br>- Must begin with a letter. Subsequent characters can be letters, underscores, or digits (0-9).<br>- Can't be a word reserved by the database engine.<br>Amazon Aurora PostgreSQL<br>The name of the database to create when the primary DB instance of the Aurora PostgreSQL DB cluster is created. A database named `postgres` is always created. If this parameter is specified, an additional database with this name is created.<br>Constraints:<br>- It must contain 1 to 63 alphanumeric characters.<br>- Must begin with a letter. Subsequent characters can be letters, underscores, or digits (0 to 9).<br>- Can't be a word reserved by the database engine.<br>Amazon RDS Custom for Oracle<br>The Oracle System ID (SID) of the created RDS Custom DB instance. If you don't specify a value, the default value is `ORCL` for non-CDBs and `RDSCDB` for CDBs.<br>Default: `ORCL`<br>Constraints:<br>- Must contain 1 to 8 alphanumeric characters.<br>- Must contain a letter.<br>- Can't be a word reserved by the database engine.<br>Amazon RDS Custom for SQL Server<br>Not applicable. Must be null.<br>RDS for Db2<br>The name of the database to create when the DB instance is created. If this parameter isn't specified, no database is created in the DB instance. In some cases, we recommend that you don't add a database name. For more information, see [Additional considerations](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/db2-db-instance-prereqs.html#db2-prereqs-additional-considerations) in the Amazon RDS User Guide.<br>Constraints:<br>- Must contain 1 to 64 letters or numbers.<br>- Must begin with a letter. Subsequent characters can be letters, underscores, or digits (0-9).<br>- Can't be a word reserved by the specified database engine.<br>RDS for MariaDB<br>The name of the database to create when the DB instance is created. If this parameter isn't specified, no database is created in the DB instance.<br>Constraints:<br>- Must contain 1 to 64 letters or numbers.<br>- Must begin with a letter. Subsequent characters can be letters, underscores, or digits (0-9).<br>- Can't be a word reserved by the specified database engine.<br>RDS for MySQL<br>The name of the database to create when the DB instance is created. If this parameter isn't specified, no database is created in the DB instance.<br>Constraints:<br>- Must contain 1 to 64 letters or numbers.<br>- Must begin with a letter. Subsequent characters can be letters, underscores, or digits (0-9).<br>- Can't be a word reserved by the specified database engine.<br>RDS for Oracle<br>The Oracle System ID (SID) of the created DB instance. If you don't specify a value, the default value is `ORCL`. You can't specify the string `null`, or any other reserved word, for `DBName`.<br>Default: `ORCL`<br>Constraints:<br>- Can't be longer than 8 characters.<br>RDS for PostgreSQL<br>The name of the database to create when the DB instance is created. A database named `postgres` is always created. If this parameter is specified, an additional database with this name is created.<br>Constraints:<br>- Must contain 1 to 63 letters, numbers, or underscores.<br>- Must begin with a letter. Subsequent characters can be letters, underscores, or digits (0-9).<br>- Can't be a word reserved by the specified database engine.<br>RDS for SQL Server<br>Not applicable. Must be null. |
| `DBInstanceIdentifier` | string | yes |  | The identifier for this DB instance. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Example: `mydbinstance` |
| `AllocatedStorage` | integer | no |  | The amount of storage in gibibytes (GiB) to allocate for the DB instance.<br>This setting doesn't apply to Amazon Aurora DB instances. Aurora cluster volumes automatically grow as the amount of data in your database increases, though you are only charged for the space that you use in an Aurora cluster volume.<br>Amazon RDS Custom<br>Constraints to the amount of storage for each storage type are the following:<br>- General Purpose (SSD) storage (gp2, gp3): Must be an integer from 40 to 65536 for RDS Custom for Oracle, 16384 for RDS Custom for SQL Server.<br>- Provisioned IOPS storage (io1, io2): Must be an integer from 40 to 65536 for RDS Custom for Oracle, 16384 for RDS Custom for SQL Server.<br>RDS for Db2<br>Constraints to the amount of storage for each storage type are the following:<br>- General Purpose (SSD) storage (gp3): Must be an integer from 20 to 65536.<br>- Provisioned IOPS storage (io1, io2): Must be an integer from 100 to 65536.<br>RDS for MariaDB<br>Constraints to the amount of storage for each storage type are the following:<br>- General Purpose (SSD) storage (gp2, gp3): Must be an integer from 20 to 65536.<br>- Provisioned IOPS storage (io1, io2): Must be an integer from 100 to 65536.<br>- Magnetic storage (standard): Must be an integer from 5 to 3072.<br>RDS for MySQL<br>Constraints to the amount of storage for each storage type are the following:<br>- General Purpose (SSD) storage (gp2, gp3): Must be an integer from 20 to 65536.<br>- Provisioned IOPS storage (io1, io2): Must be an integer from 100 to 65536.<br>- Magnetic storage (standard): Must be an integer from 5 to 3072.<br>RDS for Oracle<br>Constraints to the amount of storage for each storage type are the following:<br>- General Purpose (SSD) storage (gp2, gp3): Must be an integer from 20 to 65536.<br>- Provisioned IOPS storage (io1, io2): Must be an integer from 100 to 65536.<br>- Magnetic storage (standard): Must be an integer from 10 to 3072.<br>RDS for PostgreSQL<br>Constraints to the amount of storage for each storage type are the following:<br>- General Purpose (SSD) storage (gp2, gp3): Must be an integer from 20 to 65536.<br>- Provisioned IOPS storage (io1, io2): Must be an integer from 100 to 65536.<br>- Magnetic storage (standard): Must be an integer from 5 to 3072.<br>RDS for SQL Server<br>Constraints to the amount of storage for each storage type are the following:<br>- General Purpose (SSD) storage (gp2, gp3):<br>- Enterprise and Standard editions: Must be an integer from 20 to 16384.<br>- Web and Express editions: Must be an integer from 20 to 16384.<br>- Provisioned IOPS storage (io1, io2):<br>- Enterprise and Standard editions: Must be an integer from 100 to 16384.<br>- Web and Express editions: Must be an integer from 100 to 16384.<br>- Magnetic storage (standard):<br>- Enterprise and Standard editions: Must be an integer from 20 to 1024.<br>- Web and Express editions: Must be an integer from 20 to 1024. |
| `DBInstanceClass` | string | yes |  | The compute and memory capacity of the DB instance, for example `db.m5.large`. Not all DB instance classes are available in all Amazon Web Services Regions, or for all database engines. For the full list of DB instance classes, and availability for your engine, see [DB instance classes](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html) in the Amazon RDS User Guide or [Aurora DB instance classes](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.DBInstanceClass.html) in the Amazon Aurora User Guide. |
| `Engine` | string | yes |  | The database engine to use for this DB instance.<br>Not every database engine is available in every Amazon Web Services Region.<br>Valid Values:<br>- `aurora-mysql` (for Aurora MySQL DB instances)<br>- `aurora-postgresql` (for Aurora PostgreSQL DB instances)<br>- `custom-oracle-ee` (for RDS Custom for Oracle DB instances)<br>- `custom-oracle-ee-cdb` (for RDS Custom for Oracle DB instances)<br>- `custom-oracle-se2` (for RDS Custom for Oracle DB instances)<br>- `custom-oracle-se2-cdb` (for RDS Custom for Oracle DB instances)<br>- `custom-sqlserver-ee` (for RDS Custom for SQL Server DB instances)<br>- `custom-sqlserver-se` (for RDS Custom for SQL Server DB instances)<br>- `custom-sqlserver-web` (for RDS Custom for SQL Server DB instances)<br>- `custom-sqlserver-dev` (for RDS Custom for SQL Server DB instances)<br>- `db2-ae`<br>- `db2-ce`<br>- `db2-se`<br>- `mariadb`<br>- `mysql`<br>- `oracle-ee`<br>- `oracle-ee-cdb`<br>- `oracle-se2`<br>- `oracle-se2-cdb`<br>- `postgres`<br>- `sqlserver-dev-ee`<br>- `sqlserver-ee`<br>- `sqlserver-se`<br>- `sqlserver-ex`<br>- `sqlserver-web` |
| `MasterUsername` | string | no |  | The name for the master user.<br>This setting doesn't apply to Amazon Aurora DB instances. The name for the master user is managed by the DB cluster.<br>This setting is required for RDS DB instances.<br>Constraints:<br>- Must be 1 to 16 letters, numbers, or underscores.<br>- First character must be a letter.<br>- Can't be a reserved word for the chosen database engine. |
| `MasterUserPassword` | string | no | sensitive | The password for the master user.<br>This setting doesn't apply to Amazon Aurora DB instances. The password for the master user is managed by the DB cluster.<br>Constraints:<br>- Can't be specified if `ManageMasterUserPassword` is turned on.<br>- Can include any printable ASCII character except "/", """, or "@". For RDS for Oracle, can't include the "&" (ampersand) or the "'" (single quotes) character.<br>Length Constraints:<br>- RDS for Db2 - Must contain from 8 to 255 characters.<br>- RDS for MariaDB - Must contain from 8 to 41 characters.<br>- RDS for Microsoft SQL Server - Must contain from 8 to 128 characters.<br>- RDS for MySQL - Must contain from 8 to 41 characters.<br>- RDS for Oracle - Must contain from 8 to 30 characters.<br>- RDS for PostgreSQL - Must contain from 8 to 128 characters. |
| `DBSecurityGroups` | list<string> | no |  | A list of DB security groups to associate with this DB instance.<br>This setting applies to the legacy EC2-Classic platform, which is no longer used to create new DB instances. Use the `VpcSecurityGroupIds` setting instead. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of Amazon EC2 VPC security groups to associate with this DB instance.<br>This setting doesn't apply to Amazon Aurora DB instances. The associated list of EC2 VPC security groups is managed by the DB cluster.<br>Default: The default EC2 VPC security group for the DB subnet group's VPC. |
| `AvailabilityZone` | string | no |  | The Availability Zone (AZ) where the database will be created. For information on Amazon Web Services Regions and Availability Zones, see [Regions and Availability Zones](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.RegionsAndAvailabilityZones.html).<br>For Amazon Aurora, each Aurora DB cluster hosts copies of its storage in three separate Availability Zones. Specify one of these Availability Zones. Aurora automatically chooses an appropriate Availability Zone if you don't specify one.<br>Default: A random, system-chosen Availability Zone in the endpoint's Amazon Web Services Region.<br>Constraints:<br>- The `AvailabilityZone` parameter can't be specified if the DB instance is a Multi-AZ deployment.<br>- The specified Availability Zone must be in the same Amazon Web Services Region as the current endpoint.<br>Example: `us-east-1d` |
| `DBSubnetGroupName` | string | no |  | A DB subnet group to associate with this DB instance.<br>Constraints:<br>- Must match the name of an existing DB subnet group.<br>Example: `mydbsubnetgroup` |
| `PreferredMaintenanceWindow` | string | no |  | The time range each week during which system maintenance can occur. For more information, see [Amazon RDS Maintenance Window](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Maintenance.html#Concepts.DBMaintenance) in the Amazon RDS User Guide.<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region, occurring on a random day of the week.<br>Constraints:<br>- Must be in the format `ddd:hh24:mi-ddd:hh24:mi`.<br>- The day values must be `mon \| tue \| wed \| thu \| fri \| sat \| sun`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred backup window.<br>- Must be at least 30 minutes. |
| `DBParameterGroupName` | string | no |  | The name of the DB parameter group to associate with this DB instance. If you don't specify a value, then Amazon RDS uses the default DB parameter group for the specified DB engine and version.<br>This setting doesn't apply to RDS Custom DB instances.<br>Constraints:<br>- Must be 1 to 255 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups are retained. Setting this parameter to a positive number enables backups. Setting this parameter to `0` disables automated backups.<br>This setting doesn't apply to Amazon Aurora DB instances. The retention period for automated backups is managed by the DB cluster.<br>Default: `1`<br>Constraints:<br>- Must be a value from 0 to 35.<br>- Can't be set to 0 if the DB instance is a source to read replicas.<br>- Can't be set to 0 for an RDS Custom for Oracle DB instance. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, using the `BackupRetentionPeriod` parameter. The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region. For more information, see [Backup window](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html#USER_WorkingWithAutomatedBackups.BackupWindow) in the Amazon RDS User Guide.<br>This setting doesn't apply to Amazon Aurora DB instances. The daily time range for creating automated backups is managed by the DB cluster.<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `Port` | integer | no |  | The port number on which the database accepts connections.<br>This setting doesn't apply to Aurora DB instances. The port number is managed by the cluster.<br>Valid Values: `1150-65535`<br>Default:<br>- RDS for Db2 - `50000`<br>- RDS for MariaDB - `3306`<br>- RDS for Microsoft SQL Server - `1433`<br>- RDS for MySQL - `3306`<br>- RDS for Oracle - `1521`<br>- RDS for PostgreSQL - `5432`<br>Constraints:<br>- For RDS for Microsoft SQL Server, the value can't be `1234`, `1434`, `3260`, `3343`, `3389`, `47001`, or `49152-49156`. |
| `MultiAZ` | boolean | no |  | Specifies whether the DB instance is a Multi-AZ deployment. You can't set the `AvailabilityZone` parameter if the DB instance is a Multi-AZ deployment.<br>This setting doesn't apply to Amazon Aurora because the DB instance Availability Zones (AZs) are managed by the DB cluster. |
| `EngineVersion` | string | no |  | The version number of the database engine to use.<br>This setting doesn't apply to Amazon Aurora DB instances. The version number of the database engine the DB instance uses is managed by the DB cluster.<br>For a list of valid engine versions, use the `DescribeDBEngineVersions` operation.<br>The following are the database engines and links to information about the major and minor versions that are available with Amazon RDS. Not every database engine is available for every Amazon Web Services Region.<br>Amazon RDS Custom for Oracle<br>A custom engine version (CEV) that you have previously created. This setting is required for RDS Custom for Oracle. The CEV name has the following format: 19.customized_string. A valid CEV name is `19.my_cev1`. For more information, see [Creating an RDS Custom for Oracle DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-creating.html#custom-creating.create) in the Amazon RDS User Guide.<br>Amazon RDS Custom for SQL Server<br>See [RDS Custom for SQL Server general requirements](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-reqs-limits-MS.html) in the Amazon RDS User Guide.<br>RDS for Db2<br>For information, see [Db2 on Amazon RDS versions](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Db2.html#Db2.Concepts.VersionMgmt) in the Amazon RDS User Guide.<br>RDS for MariaDB<br>For information, see [MariaDB on Amazon RDS versions](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_MariaDB.html#MariaDB.Concepts.VersionMgmt) in the Amazon RDS User Guide.<br>RDS for Microsoft SQL Server<br>For information, see [Microsoft SQL Server versions on Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_SQLServer.html#SQLServer.Concepts.General.VersionSupport) in the Amazon RDS User Guide.<br>RDS for MySQL<br>For information, see [MySQL on Amazon RDS versions](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_MySQL.html#MySQL.Concepts.VersionMgmt) in the Amazon RDS User Guide.<br>RDS for Oracle<br>For information, see [Oracle Database Engine release notes](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Appendix.Oracle.PatchComposition.html) in the Amazon RDS User Guide.<br>RDS for PostgreSQL<br>For information, see [Amazon RDS for PostgreSQL versions and extensions](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_PostgreSQL.html#PostgreSQL.Concepts) in the Amazon RDS User Guide. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Specifies whether minor engine upgrades are applied automatically to the DB instance during the maintenance window. By default, minor engine upgrades are applied automatically.<br>If you create an RDS Custom DB instance, you must set `AutoMinorVersionUpgrade` to `false`.<br>For more information about automatic minor version upgrades, see [Automatically upgrading the minor engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html#USER_UpgradeDBInstance.Upgrading.AutoMinorVersionUpgrades). |
| `LicenseModel` | string | no |  | The license model information for this DB instance.<br>Note:<br>License models for RDS for Db2 require additional configuration. The bring your own license (BYOL) model requires a custom parameter group and an Amazon Web Services License Manager self-managed license. The Db2 license through Amazon Web Services Marketplace model requires an Amazon Web Services Marketplace subscription. For more information, see [Amazon RDS for Db2 licensing options](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/db2-licensing.html) in the Amazon RDS User Guide.<br>The default for RDS for Db2 is `bring-your-own-license`.<br>This setting doesn't apply to Amazon Aurora or RDS Custom DB instances.<br>Valid Values:<br>- RDS for Db2 - `bring-your-own-license \| marketplace-license`<br>- RDS for MariaDB - `general-public-license`<br>- RDS for Microsoft SQL Server - `license-included \| bring-your-own-media`<br>- RDS for MySQL - `general-public-license`<br>- RDS for Oracle - `bring-your-own-license \| license-included`<br>- RDS for PostgreSQL - `postgresql-license` |
| `Iops` | integer | no |  | The amount of Provisioned IOPS (input/output operations per second) to initially allocate for the DB instance. For information about valid IOPS values, see [Amazon RDS DB instance storage](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Storage.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to Amazon Aurora DB instances. Storage is managed by the DB cluster.<br>Constraints:<br>- For RDS for Db2, MariaDB, MySQL, Oracle, and PostgreSQL - Must be a multiple between .5 and 50 of the storage amount for the DB instance.<br>- For RDS for SQL Server - Must be a multiple between 1 and 50 of the storage amount for the DB instance. |
| `StorageThroughput` | integer | no |  | The storage throughput value, in mebibyte per second (MiBps), for the DB instance.<br>This setting applies only to the `gp3` storage type.<br>This setting doesn't apply to Amazon Aurora or RDS Custom DB instances. |
| `OptionGroupName` | string | no |  | The option group to associate the DB instance with.<br>Permanent options, such as the TDE option for Oracle Advanced Security TDE, can't be removed from an option group. Also, that option group can't be removed from a DB instance after it is associated with a DB instance.<br>This setting doesn't apply to Amazon Aurora or RDS Custom DB instances. |
| `CharacterSetName` | string | no |  | For supported engines, the character set (`CharacterSet`) to associate the DB instance with.<br>This setting doesn't apply to the following DB instances:<br>- Amazon Aurora - The character set is managed by the DB cluster. For more information, see `CreateDBCluster`.<br>- RDS Custom - However, if you need to change the character set, you can change it on the database itself. |
| `NcharCharacterSetName` | string | no |  | The name of the NCHAR character set for the Oracle DB instance.<br>This setting doesn't apply to RDS Custom DB instances. |
| `PubliclyAccessible` | boolean | no |  | Specifies whether the DB instance is publicly accessible.<br>When the DB instance is publicly accessible and you connect from outside of the DB instance's virtual private cloud (VPC), its domain name system (DNS) endpoint resolves to the public IP address. When you connect from within the same VPC as the DB instance, the endpoint resolves to the private IP address. Access to the DB instance is controlled by its security group settings.<br>When the DB instance isn't publicly accessible, it is an internal DB instance with a DNS name that resolves to a private IP address.<br>The default behavior when `PubliclyAccessible` is not specified depends on whether a `DBSubnetGroup` is specified.<br>If `DBSubnetGroup` isn't specified, `PubliclyAccessible` defaults to `false` for Aurora instances and `true` for non-Aurora instances.<br>If `DBSubnetGroup` is specified, `PubliclyAccessible` defaults to `false` unless the value of `DBSubnetGroup` is `default`, in which case `PubliclyAccessible` defaults to `true`.<br>If `PubliclyAccessible` is true and the VPC that the `DBSubnetGroup` is in doesn't have an internet gateway attached to it, Amazon RDS returns an error. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the DB instance. |
| `DBClusterIdentifier` | string | no |  | The identifier of the DB cluster that this DB instance will belong to.<br>This setting doesn't apply to RDS Custom DB instances. |
| `StorageType` | string | no |  | The storage type to associate with the DB instance.<br>If you specify `io1`, `io2`, or `gp3`, you must also include a value for the `Iops` parameter.<br>This setting doesn't apply to Amazon Aurora DB instances. Storage is managed by the DB cluster.<br>Valid Values: `gp2 \| gp3 \| io1 \| io2 \| standard`<br>Default: `io1`, if the `Iops` parameter is specified. Otherwise, `gp3`. |
| `TdeCredentialArn` | string | no |  | The ARN from the key store with which to associate the instance for TDE encryption.<br>This setting doesn't apply to Amazon Aurora or RDS Custom DB instances. |
| `TdeCredentialPassword` | string | no | sensitive | The password for the given ARN from the key store in order to access the device.<br>This setting doesn't apply to RDS Custom DB instances. |
| `StorageEncrypted` | boolean | no |  | Specifes whether the DB instance is encrypted. By default, it isn't encrypted.<br>For RDS Custom DB instances, either enable this setting or leave it unset. Otherwise, Amazon RDS reports an error.<br>This setting doesn't apply to Amazon Aurora DB instances. The encryption for DB instances is managed by the DB cluster. |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier for an encrypted DB instance.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>This setting doesn't apply to Amazon Aurora DB instances. The Amazon Web Services KMS key identifier is managed by the DB cluster. For more information, see `CreateDBCluster`.<br>If `StorageEncrypted` is enabled, and you do not specify a value for the `KmsKeyId` parameter, then Amazon RDS uses your default KMS key. There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region.<br>For Amazon RDS Custom, a KMS key is required for DB instances. For most RDS engines, if you leave this parameter empty while enabling `StorageEncrypted`, the engine uses the default KMS key. However, RDS Custom doesn't use the default key when this parameter is empty. You must explicitly specify a key. |
| `Domain` | string | no |  | The Active Directory directory ID to create the DB instance in. Currently, you can create only Db2, MySQL, Microsoft SQL Server, Oracle, and PostgreSQL DB instances in an Active Directory Domain.<br>For more information, see [Kerberos Authentication](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/kerberos-authentication.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to the following DB instances:<br>- Amazon Aurora (The domain is managed by the DB cluster.)<br>- RDS Custom |
| `DomainFqdn` | string | no |  | The fully qualified domain name (FQDN) of an Active Directory domain.<br>Constraints:<br>- Can't be longer than 64 characters.<br>Example: `mymanagedADtest.mymanagedAD.mydomain` |
| `DomainOu` | string | no |  | The Active Directory organizational unit for your DB instance to join.<br>Constraints:<br>- Must be in the distinguished name format.<br>- Can't be longer than 64 characters.<br>Example: `OU=mymanagedADtestOU,DC=mymanagedADtest,DC=mymanagedAD,DC=mydomain` |
| `DomainAuthSecretArn` | string | no |  | The ARN for the Secrets Manager secret with the credentials for the user joining the domain.<br>Example: `arn:aws:secretsmanager:region:account-number:secret:myselfmanagedADtestsecret-123456` |
| `DomainDnsIps` | list<string> | no |  | The IPv4 DNS IP addresses of your primary and secondary Active Directory domain controllers.<br>Constraints:<br>- Two IP addresses must be provided. If there isn't a secondary domain controller, use the IP address of the primary domain controller for both entries in the list.<br>Example: `123.124.125.126,234.235.236.237` |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy tags from the DB instance to snapshots of the DB instance. By default, tags are not copied.<br>This setting doesn't apply to Amazon Aurora DB instances. Copying tags to snapshots is managed by the DB cluster. Setting this value for an Aurora DB instance has no effect on the DB cluster setting. |
| `MonitoringInterval` | integer | no |  | The interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB instance. To disable collection of Enhanced Monitoring metrics, specify `0`.<br>If `MonitoringRoleArn` is specified, then you must set `MonitoringInterval` to a value other than `0`.<br>This setting doesn't apply to RDS Custom DB instances.<br>Valid Values: `0 \| 1 \| 5 \| 10 \| 15 \| 30 \| 60`<br>Default: `0` |
| `MonitoringRoleArn` | string | no |  | The ARN for the IAM role that permits RDS to send enhanced monitoring metrics to Amazon CloudWatch Logs. For example, `arn:aws:iam:123456789012:role/emaccess`. For information on creating a monitoring role, see [Setting Up and Enabling Enhanced Monitoring](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Monitoring.OS.html#USER_Monitoring.OS.Enabling) in the Amazon RDS User Guide.<br>If `MonitoringInterval` is set to a value other than `0`, then you must supply a `MonitoringRoleArn` value.<br>This setting doesn't apply to RDS Custom DB instances. |
| `DomainIAMRoleName` | string | no |  | The name of the IAM role to use when making API calls to the Directory Service.<br>This setting doesn't apply to the following DB instances:<br>- Amazon Aurora (The domain is managed by the DB cluster.)<br>- RDS Custom |
| `PromotionTier` | integer | no |  | The order of priority in which an Aurora Replica is promoted to the primary instance after a failure of the existing primary instance. For more information, see [Fault Tolerance for an Aurora DB Cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.AuroraHighAvailability.html#Aurora.Managing.FaultTolerance) in the Amazon Aurora User Guide.<br>This setting doesn't apply to RDS Custom DB instances.<br>Default: `1`<br>Valid Values: `0 - 15` |
| `Timezone` | string | no |  | The time zone of the DB instance. The time zone parameter is currently supported only by [RDS for Db2](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/db2-time-zone) and [RDS for SQL Server](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_SQLServer.html#SQLServer.Concepts.General.TimeZone). |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | Specifies whether to enable mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts. By default, mapping isn't enabled.<br>For more information, see [IAM Database Authentication for MySQL and PostgreSQL](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to the following DB instances:<br>- Amazon Aurora (Mapping Amazon Web Services IAM accounts to database accounts is managed by the DB cluster.)<br>- RDS Custom |
| `DatabaseInsightsMode` | [DatabaseInsightsMode](shapes-1.md#databaseinsightsmode) | no |  | The mode of Database Insights to enable for the DB instance.<br>Note:<br>Aurora DB instances inherit this value from the DB cluster, so you can't change this value. |
| `EnablePerformanceInsights` | boolean | no |  | Specifies whether to enable Performance Insights for the DB instance. For more information, see [Using Amazon Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to RDS Custom DB instances. |
| `PerformanceInsightsKMSKeyId` | string | no |  | The Amazon Web Services KMS key identifier for encryption of Performance Insights data.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>If you don't specify a value for `PerformanceInsightsKMSKeyId`, then Amazon RDS uses your default KMS key. There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region.<br>This setting doesn't apply to RDS Custom DB instances. |
| `PerformanceInsightsRetentionPeriod` | integer | no |  | The number of days to retain Performance Insights data.<br>This setting doesn't apply to RDS Custom DB instances.<br>Valid Values:<br>- `7`<br>- month \* 31, where month is a number of months from 1-23. Examples: `93` (3 months \* 31), `341` (11 months \* 31), `589` (19 months \* 31)<br>- `731`<br>Default: `7` days<br>If you specify a retention period that isn't valid, such as `94`, Amazon RDS returns an error. |
| `EnableCloudwatchLogsExports` | list<string> | no |  | The list of log types to enable for exporting to CloudWatch Logs. For more information, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon RDS User Guide.<br>This setting doesn't apply to the following DB instances:<br>- Amazon Aurora (CloudWatch Logs exports are managed by the DB cluster.)<br>- RDS Custom<br>The following values are valid for each DB engine:<br>- RDS for Db2 - `diag.log \| notify.log \| iam-db-auth-error`<br>- RDS for MariaDB - `audit \| error \| general \| slowquery \| iam-db-auth-error`<br>- RDS for Microsoft SQL Server - `agent \| error`<br>- RDS for MySQL - `audit \| error \| general \| slowquery \| iam-db-auth-error`<br>- RDS for Oracle - `alert \| audit \| listener \| trace \| oemagent`<br>- RDS for PostgreSQL - `postgresql \| upgrade \| iam-db-auth-error` |
| `ProcessorFeatures` | list<[ProcessorFeature](shapes-2.md#processorfeature)> | no |  | The number of CPU cores and the number of threads per core for the DB instance class of the DB instance.<br>This setting doesn't apply to Amazon Aurora or RDS Custom DB instances. |
| `DeletionProtection` | boolean | no |  | Specifies whether the DB instance has deletion protection enabled. The database can't be deleted when deletion protection is enabled. By default, deletion protection isn't enabled. For more information, see [Deleting a DB Instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_DeleteInstance.html).<br>This setting doesn't apply to Amazon Aurora DB instances. You can enable or disable deletion protection for the DB cluster. For more information, see `CreateDBCluster`. DB instances in a DB cluster can be deleted even when deletion protection is enabled for the DB cluster. |
| `MaxAllocatedStorage` | integer | no |  | The upper limit in gibibytes (GiB) to which Amazon RDS can automatically scale the storage of the DB instance.<br>For more information about this setting, including limitations that apply to it, see [Managing capacity automatically with Amazon RDS storage autoscaling](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.StorageTypes.html#USER_PIOPS.Autoscaling) in the Amazon RDS User Guide.<br>This setting doesn't apply to the following DB instances:<br>- Amazon Aurora (Storage is managed by the DB cluster.)<br>- RDS Custom |
| `EnableCustomerOwnedIp` | boolean | no |  | Specifies whether to enable a customer-owned IP address (CoIP) for an RDS on Outposts DB instance.<br>A CoIP provides local or external connectivity to resources in your Outpost subnets through your on-premises network. For some use cases, a CoIP can provide lower latency for connections to the DB instance from outside of its virtual private cloud (VPC) on your local network.<br>For more information about RDS on Outposts, see [Working with Amazon RDS on Amazon Web Services Outposts](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-on-outposts.html) in the Amazon RDS User Guide.<br>For more information about CoIPs, see [Customer-owned IP addresses](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html#ip-addressing) in the Amazon Web Services Outposts User Guide. |
| `NetworkType` | string | no |  | The network type of the DB instance.<br>The network type is determined by the `DBSubnetGroup` specified for the DB instance. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon RDS User Guide.<br>Valid Values: `IPV4 \| DUAL` |
| `BackupTarget` | string | no |  | The location for storing automated backups and manual snapshots.<br>Valid Values:<br>- `local` (Dedicated Local Zone)<br>- `outposts` (Amazon Web Services Outposts)<br>- `region` (Amazon Web Services Region)<br>Default: `region`<br>For more information, see [Working with Amazon RDS on Amazon Web Services Outposts](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-on-outposts.html) in the Amazon RDS User Guide. |
| `CustomIamInstanceProfile` | string | no |  | The instance profile associated with the underlying Amazon EC2 instance of an RDS Custom DB instance.<br>This setting is required for RDS Custom.<br>Constraints:<br>- The profile must exist in your account.<br>- The profile must have an IAM role that Amazon EC2 has permissions to assume.<br>- The instance profile name and the associated IAM role name must start with the prefix `AWSRDSCustom`.<br>For the list of permissions required for the IAM role, see [Configure IAM and your VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-setup-orcl.html#custom-setup-orcl.iam-vpc) in the Amazon RDS User Guide. |
| `DBSystemId` | string | no |  | The Oracle system identifier (SID), which is the name of the Oracle database instance that manages your database files. In this context, the term "Oracle database instance" refers exclusively to the system global area (SGA) and Oracle background processes. If you don't specify a SID, the value defaults to `RDSCDB`. The Oracle SID is also the name of your CDB. |
| `CACertificateIdentifier` | string | no |  | The CA certificate identifier to use for the DB instance's server certificate.<br>This setting doesn't apply to RDS Custom DB instances.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide. |
| `ManageMasterUserPassword` | boolean | no |  | Specifies whether to manage the master user password with Amazon Web Services Secrets Manager.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide.<br>Constraints:<br>- Can't manage the master user password with Amazon Web Services Secrets Manager if `MasterUserPassword` is specified. |
| `MasterUserSecretKmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to encrypt a secret that is automatically generated and managed in Amazon Web Services Secrets Manager.<br>This setting is valid only if the master user password is managed by RDS in Amazon Web Services Secrets Manager for the DB instance.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>If you don't specify `MasterUserSecretKmsKeyId`, then the `aws/secretsmanager` KMS key is used to encrypt the secret. If the secret is in a different Amazon Web Services account, then you can't use the `aws/secretsmanager` KMS key to encrypt the secret, and you must use a customer managed KMS key.<br>There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |
| `MultiTenant` | boolean | no |  | Specifies whether to use the multi-tenant configuration or the single-tenant configuration (default). This parameter only applies to RDS for Oracle container database (CDB) engines.<br>Note the following restrictions:<br>- The DB engine that you specify in the request must support the multi-tenant configuration. If you attempt to enable the multi-tenant configuration on a DB engine that doesn't support it, the request fails.<br>- If you specify the multi-tenant configuration when you create your DB instance, you can't later modify this DB instance to use the single-tenant configuration. |
| `DedicatedLogVolume` | boolean | no |  | Indicates whether the DB instance has a dedicated log volume (DLV) enabled. |
| `EngineLifecycleSupport` | string | no |  | The lifecycle type for this DB instance.<br>Note:<br>By default, this value is set to `open-source-rds-extended-support`, which enrolls your DB instance into Amazon RDS Extended Support. At the end of standard support, you can avoid charges for Extended Support by setting the value to `open-source-rds-extended-support-disabled`. In this case, creating the DB instance will fail if the DB major version is past its end of standard support date.<br>This setting applies only to RDS for MySQL and RDS for PostgreSQL. For Amazon Aurora DB instances, the engine lifecycle support is managed by the DB cluster.<br>You can use this setting to enroll your DB instance into Amazon RDS Extended Support. With RDS Extended Support, you can run the selected major engine version on your DB instance past the end of standard support for that engine version. For more information, see [Amazon RDS Extended Support with Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/extended-support.html) in the Amazon RDS User Guide.<br>Valid Values: `open-source-rds-extended-support \| open-source-rds-extended-support-disabled`<br>Default: `open-source-rds-extended-support` |
| `AdditionalStorageVolumes` | list<[AdditionalStorageVolume](shapes-1.md#additionalstoragevolume)> | no |  | A list of additional storage volumes to create for the DB instance. You can create up to three additional storage volumes using the names `rdsdbdata2`, `rdsdbdata3`, and `rdsdbdata4`. Additional storage volumes are supported for RDS for Oracle and RDS for SQL Server DB instances only. |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB instance.<br>Valid Values:<br>- `auto-backup` - The DB instance's automated backup. |
| `DBCapacityReservationIdentifier` | string | no | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The identifier or the name of the DB capacity reservation to associate with this DB instance. You can specify the identifier, which has the prefix `dbcr-`, or the reservation name. When you specify this parameter, the DB instance uses reserved capacity from the specified reservation.<br>If you specify `AvailabilityZone`, Amazon RDS places the DB instance in that Availability Zone, and the reservation must cover it.<br>Constraints:<br>- The reservation must reserve capacity for the DB instance class and the database engine of the DB instance.<br>- If the reservation reserves capacity for a specific license model, the license model of the DB instance must match it.<br>- The reservation must be in the `active` state, and it must not be past its end date.<br>- If you specify `AvailabilityZone`, it must be one of the Availability Zones of the reservation.<br>- For a Multi-AZ DB instance, the reservation must cover two or more Availability Zones. A Multi-AZ DB instance uses one unit of reserved capacity in each of two Availability Zones. If the reservation covers more than two Availability Zones, Amazon RDS chooses the two that the DB instance uses.<br>- The reservation must have available capacity in each Availability Zone that the DB instance uses.<br>- The DB subnet group must be in a VPC with default tenancy.<br>- The DB subnet group must cover each Availability Zone that the DB instance uses. |
| `MasterUserAuthenticationType` | [MasterUserAuthenticationType](shapes-2.md#masteruserauthenticationtype) | no |  | Specifies the authentication type for the master user. With IAM master user authentication, you can configure the master DB user with IAM database authentication when you create a DB instance.<br>You can specify one of the following values:<br>- `password` - Use standard database authentication with a password.<br>- `iam-db-auth` - Use IAM database authentication for the master user.<br>This option is only valid for RDS for PostgreSQL and Aurora PostgreSQL engines. |

Response (`CreateDBInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-3.md#dbinstance) |  |  |

Errors: [`AuthorizationNotFoundFault`](shapes-1.md#authorizationnotfoundfault), [`BackupPolicyNotFoundFault`](shapes-1.md#backuppolicynotfoundfault), [`CertificateNotFoundFault`](shapes-1.md#certificatenotfoundfault), [`DBCapacityReservationNotFoundFault`](shapes-1.md#dbcapacityreservationnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceAlreadyExistsFault`](shapes-1.md#dbinstancealreadyexistsfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBSecurityGroupNotFoundFault`](shapes-1.md#dbsecuritygroupnotfoundfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`DomainNotFoundFault`](shapes-1.md#domainnotfoundfault), [`InstanceQuotaExceededFault`](shapes-2.md#instancequotaexceededfault), [`InsufficientDBInstanceCapacityFault`](shapes-2.md#insufficientdbinstancecapacityfault), [`InvalidDBCapacityReservationStateFault`](shapes-2.md#invaliddbcapacityreservationstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidSubnet`](shapes-2.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupported`](shapes-2.md#networktypenotsupported), [`OptionGroupNotFoundFault`](shapes-2.md#optiongroupnotfoundfault), [`ProvisionedIopsNotAvailableInAZFault`](shapes-2.md#provisionediopsnotavailableinazfault), [`StorageQuotaExceededFault`](shapes-3.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-3.md#storagetypenotsupportedfault), [`TenantDatabaseQuotaExceededFault`](shapes-3.md#tenantdatabasequotaexceededfault), [`VpcEncryptionControlViolationException`](shapes-3.md#vpcencryptioncontrolviolationexception)

### `CreateDBInstanceReadReplica`

- Creates a new DB instance that acts as a read replica for an existing source DB instance or Multi-AZ DB cluster. You can create a read replica for a DB instance running Db2, MariaDB, MySQL, Oracle, PostgreSQL, or SQL Server. You can create a read replica for a Multi-AZ DB cluster running MySQL or PostgreSQL. For more information, see [Working with read replicas](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html) and [Migrating from a Multi-AZ DB cluster to a DB instance using a read replica](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html#multi-az-db-clusters-migrating-to-instance-with-read-replica) in the Amazon RDS User Guide.<br>Amazon Aurora doesn't support this operation. To create a DB instance for an Aurora DB cluster, use the `CreateDBInstance` operation.<br>RDS creates read replicas with backups disabled. All other attributes (including DB security groups and DB parameter groups) are inherited from the source DB instance or cluster, except as specified.<br>Important:<br>Your source DB instance or cluster must have backup retention enabled.
- HTTP: `POST /` with `Action=CreateDBInstanceReadReplica`
- CLI: `aws rds create-db-instance-read-replica`
- boto3: `create_db_instance_read_replica` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBInstanceReadReplica`, `rds:CreateTenantDatabase`, `iam:PassRole`

Request (`CreateDBInstanceReadReplicaMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The DB instance identifier of the read replica. This identifier is the unique key that identifies a DB instance. This parameter is stored as a lowercase string. |
| `SourceDBInstanceIdentifier` | string | no |  | The identifier of the DB instance that will act as the source for the read replica. Each DB instance can have up to 15 read replicas, except for the following engines:<br>- Db2 - Can have up to three replicas.<br>- Oracle - Can have up to five read replicas.<br>- SQL Server - Can have up to five read replicas.<br>Constraints:<br>- Must be the identifier of an existing Db2, MariaDB, MySQL, Oracle, PostgreSQL, or SQL Server DB instance.<br>- Can't be specified if the `SourceDBClusterIdentifier` parameter is also specified.<br>- For the limitations of Oracle read replicas, see [Version and licensing considerations for RDS for Oracle replicas](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/oracle-read-replicas.limitations.html#oracle-read-replicas.limitations.versions-and-licenses) in the Amazon RDS User Guide.<br>- For the limitations of SQL Server read replicas, see [Read replica limitations with SQL Server](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/SQLServer.ReadReplicas.html#SQLServer.ReadReplicas.Limitations) in the Amazon RDS User Guide.<br>- The specified DB instance must have automatic backups enabled, that is, its backup retention period must be greater than 0.<br>- If the source DB instance is in the same Amazon Web Services Region as the read replica, specify a valid DB instance identifier.<br>- If the source DB instance is in a different Amazon Web Services Region from the read replica, specify a valid DB instance ARN. For more information, see [Constructing an ARN for Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.ARN.html#USER_Tagging.ARN.Constructing) in the Amazon RDS User Guide. This doesn't apply to SQL Server or RDS Custom, which don't support cross-Region replicas. |
| `DBInstanceClass` | string | no |  | The compute and memory capacity of the read replica, for example db.m4.large. Not all DB instance classes are available in all Amazon Web Services Regions, or for all database engines. For the full list of DB instance classes, and availability for your engine, see [DB Instance Class](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html) in the Amazon RDS User Guide.<br>Default: Inherits the value from the source DB instance. |
| `AvailabilityZone` | string | no |  | The Availability Zone (AZ) where the read replica will be created.<br>Default: A random, system-chosen Availability Zone in the endpoint's Amazon Web Services Region.<br>Example: `us-east-1d` |
| `Port` | integer | no |  | The port number that the DB instance uses for connections.<br>Valid Values: `1150-65535`<br>Default: Inherits the value from the source DB instance. |
| `MultiAZ` | boolean | no |  | Specifies whether the read replica is in a Multi-AZ deployment.<br>You can create a read replica as a Multi-AZ DB instance. RDS creates a standby of your replica in another Availability Zone for failover support for the replica. Creating your read replica as a Multi-AZ DB instance is independent of whether the source is a Multi-AZ DB instance or a Multi-AZ DB cluster.<br>This setting doesn't apply to RDS Custom DB instances. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Specifies whether to automatically apply minor engine upgrades to the read replica during the maintenance window.<br>This setting doesn't apply to RDS Custom DB instances.<br>Default: Inherits the value from the source DB instance.<br>For more information about automatic minor version upgrades, see [Automatically upgrading the minor engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html#USER_UpgradeDBInstance.Upgrading.AutoMinorVersionUpgrades). |
| `Iops` | integer | no |  | The amount of Provisioned IOPS (input/output operations per second) to initially allocate for the DB instance. |
| `StorageThroughput` | integer | no |  | Specifies the storage throughput value for the read replica.<br>This setting doesn't apply to RDS Custom or Amazon Aurora DB instances. |
| `OptionGroupName` | string | no |  | The option group to associate the DB instance with. If not specified, RDS uses the option group associated with the source DB instance or cluster.<br>Note:<br>For SQL Server, you must use the option group associated with the source.<br>This setting doesn't apply to RDS Custom DB instances. |
| `DBParameterGroupName` | string | no |  | The name of the DB parameter group to associate with this read replica DB instance.<br>For the Db2 DB engine, if your source DB instance uses the bring your own license (BYOL) model, then a custom parameter group must be associated with the replica. For a same Amazon Web Services Region replica, if you don't specify a custom parameter group, Amazon RDS associates the custom parameter group associated with the source DB instance. For a cross-Region replica, you must specify a custom parameter group. This custom parameter group must include your IBM Site ID and IBM Customer ID. For more information, see [IBM IDs for bring your own license (BYOL) for Db2](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/db2-licensing.html#db2-prereqs-ibm-info).<br>For Single-AZ or Multi-AZ DB instance read replica instances, if you don't specify a value for `DBParameterGroupName`, then Amazon RDS uses the `DBParameterGroup` of the source DB instance for a same Region read replica, or the default `DBParameterGroup` for the specified DB engine for a cross-Region read replica.<br>For Multi-AZ DB cluster same Region read replica instances, if you don't specify a value for `DBParameterGroupName`, then Amazon RDS uses the default `DBParameterGroup`.<br>Specifying a parameter group for this operation is only supported for MySQL DB instances for cross-Region read replicas, for Multi-AZ DB cluster read replica instances, for Db2 DB instances, and for Oracle DB instances. It isn't supported for MySQL DB instances for same Region read replicas or for RDS Custom.<br>Constraints:<br>- Must be 1 to 255 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens. |
| `PubliclyAccessible` | boolean | no |  | Specifies whether the DB instance is publicly accessible.<br>When the DB cluster is publicly accessible, its Domain Name System (DNS) endpoint resolves to the private IP address from within the DB cluster's virtual private cloud (VPC). It resolves to the public IP address from outside of the DB cluster's VPC. Access to the DB cluster is ultimately controlled by the security group it uses. That public access isn't permitted if the security group assigned to the DB cluster doesn't permit it.<br>When the DB instance isn't publicly accessible, it is an internal DB instance with a DNS name that resolves to a private IP address.<br>For more information, see CreateDBInstance. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `DBSubnetGroupName` | string | no |  | A DB subnet group for the DB instance. The new DB instance is created in the VPC associated with the DB subnet group. If no DB subnet group is specified, then the new DB instance isn't created in a VPC.<br>Constraints:<br>- If supplied, must match the name of an existing DB subnet group.<br>- The specified DB subnet group must be in the same Amazon Web Services Region in which the operation is running.<br>- All read replicas in one Amazon Web Services Region that are created from the same source DB instance must either:<br>- Specify DB subnet groups from the same VPC. All these read replicas are created in the same VPC.<br>- Not specify a DB subnet group. All these read replicas are created outside of any VPC.<br>Example: `mydbsubnetgroup` |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of Amazon EC2 VPC security groups to associate with the read replica.<br>This setting doesn't apply to RDS Custom DB instances.<br>Default: The default EC2 VPC security group for the DB subnet group's VPC. |
| `StorageType` | string | no |  | The storage type to associate with the read replica.<br>If you specify `io1`, `io2`, or `gp3`, you must also include a value for the `Iops` parameter.<br>Valid Values: `gp2 \| gp3 \| io1 \| io2 \| standard`<br>Default: `io1` if the `Iops` parameter is specified. Otherwise, `gp3`. |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the read replica to snapshots of the read replica. By default, tags aren't copied. |
| `MonitoringInterval` | integer | no |  | The interval, in seconds, between points when Enhanced Monitoring metrics are collected for the read replica. To disable collection of Enhanced Monitoring metrics, specify `0`. The default is `0`.<br>If `MonitoringRoleArn` is specified, then you must set `MonitoringInterval` to a value other than `0`.<br>This setting doesn't apply to RDS Custom DB instances.<br>Valid Values: `0, 1, 5, 10, 15, 30, 60`<br>Default: `0` |
| `MonitoringRoleArn` | string | no |  | The ARN for the IAM role that permits RDS to send enhanced monitoring metrics to Amazon CloudWatch Logs. For example, `arn:aws:iam:123456789012:role/emaccess`. For information on creating a monitoring role, go to [To create an IAM role for Amazon RDS Enhanced Monitoring](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Monitoring.html#USER_Monitoring.OS.IAMRole) in the Amazon RDS User Guide.<br>If `MonitoringInterval` is set to a value other than 0, then you must supply a `MonitoringRoleArn` value.<br>This setting doesn't apply to RDS Custom DB instances. |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier for an encrypted read replica.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>For a read replica in the same Amazon Web Services Region as the source DB instance or Multi-AZ DB cluster, specifying this parameter is optional. If you specify a KMS key identifier, the read replica is encrypted with that KMS key, which can be different from the KMS key of the source.<br>If you don't specify a value for this parameter, the read replica is encrypted with the same KMS key as the source DB instance or Multi-AZ DB cluster.<br>If you create an encrypted read replica in a different Amazon Web Services Region, then you must specify a KMS key identifier for the destination Amazon Web Services Region. KMS keys are specific to the Amazon Web Services Region that they are created in, and you can't use KMS keys from one Amazon Web Services Region in another Amazon Web Services Region.<br>You can't create an encrypted read replica from an unencrypted DB instance or Multi-AZ DB cluster.<br>This setting doesn't apply to RDS Custom, which uses the same KMS key as the primary replica. |
| `PreSignedUrl` | string | no | sensitive | When you are creating a read replica from one Amazon Web Services GovCloud (US) Region to another or from one China Amazon Web Services Region to another, the URL that contains a Signature Version 4 signed request for the `CreateDBInstanceReadReplica` API operation in the source Amazon Web Services Region that contains the source DB instance.<br>This setting applies only to Amazon Web Services GovCloud (US) Regions and China Amazon Web Services Regions. It's ignored in other Amazon Web Services Regions.<br>This setting applies only when replicating from a source DB instance. Source DB clusters aren't supported in Amazon Web Services GovCloud (US) Regions and China Amazon Web Services Regions.<br>You must specify this parameter when you create an encrypted read replica from another Amazon Web Services Region by using the Amazon RDS API. Don't specify `PreSignedUrl` when you are creating an encrypted read replica in the same Amazon Web Services Region.<br>The presigned URL must be a valid request for the `CreateDBInstanceReadReplica` API operation that can run in the source Amazon Web Services Region that contains the encrypted source DB instance. The presigned URL request must contain the following parameter values:<br>- `DestinationRegion` - The Amazon Web Services Region that the encrypted read replica is created in. This Amazon Web Services Region is the same one where the `CreateDBInstanceReadReplica` operation is called that contains this presigned URL.<br>For example, if you create an encrypted DB instance in the us-west-1 Amazon Web Services Region, from a source DB instance in the us-east-2 Amazon Web Services Region, then you call the `CreateDBInstanceReadReplica` operation in the us-east-1 Amazon Web Services Region and provide a presigned URL that contains a call to the `CreateDBInstanceReadReplica` operation in the us-west-2 Amazon Web Services Region. For this example, the `DestinationRegion` in the presigned URL must be set to the us-east-1 Amazon Web Services Region.<br>- `KmsKeyId` - The KMS key identifier for the key to use to encrypt the read replica in the destination Amazon Web Services Region. This is the same identifier for both the `CreateDBInstanceReadReplica` operation that is called in the destination Amazon Web Services Region, and the operation contained in the presigned URL.<br>- `SourceDBInstanceIdentifier` - The DB instance identifier for the encrypted DB instance to be replicated. This identifier must be in the Amazon Resource Name (ARN) format for the source Amazon Web Services Region. For example, if you are creating an encrypted read replica from a DB instance in the us-west-2 Amazon Web Services Region, then your `SourceDBInstanceIdentifier` looks like the following example: `arn:aws:rds:us-west-2:123456789012:instance:mysql-instance1-20161115`.<br>To learn how to generate a Signature Version 4 signed request, see [Authenticating Requests: Using Query Parameters (Amazon Web Services Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/API/sigv4-query-string-auth.html) and [Signature Version 4 Signing Process](https://docs.aws.amazon.com/general/latest/gr/signature-version-4.html).<br>Note:<br>If you are using an Amazon Web Services SDK tool or the CLI, you can specify `SourceRegion` (or `--source-region` for the CLI) instead of specifying `PreSignedUrl` manually. Specifying `SourceRegion` autogenerates a presigned URL that is a valid request for the operation that can run in the source Amazon Web Services Region.<br>This setting doesn't apply to RDS Custom DB instances. |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | Specifies whether to enable mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts. By default, mapping isn't enabled.<br>For more information about IAM database authentication, see [IAM Database Authentication for MySQL and PostgreSQL](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to RDS Custom DB instances. |
| `DatabaseInsightsMode` | [DatabaseInsightsMode](shapes-1.md#databaseinsightsmode) | no |  | The mode of Database Insights to enable for the read replica.<br>Note:<br>This setting isn't supported. |
| `EnablePerformanceInsights` | boolean | no |  | Specifies whether to enable Performance Insights for the read replica.<br>For more information, see [Using Amazon Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to RDS Custom DB instances. |
| `PerformanceInsightsKMSKeyId` | string | no |  | The Amazon Web Services KMS key identifier for encryption of Performance Insights data.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>If you do not specify a value for `PerformanceInsightsKMSKeyId`, then Amazon RDS uses your default KMS key. There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region.<br>This setting doesn't apply to RDS Custom DB instances. |
| `PerformanceInsightsRetentionPeriod` | integer | no |  | The number of days to retain Performance Insights data.<br>This setting doesn't apply to RDS Custom DB instances.<br>Valid Values:<br>- `7`<br>- month \* 31, where month is a number of months from 1-23. Examples: `93` (3 months \* 31), `341` (11 months \* 31), `589` (19 months \* 31)<br>- `731`<br>Default: `7` days<br>If you specify a retention period that isn't valid, such as `94`, Amazon RDS returns an error. |
| `EnableCloudwatchLogsExports` | list<string> | no |  | The list of logs that the new DB instance is to export to CloudWatch Logs. The values in the list depend on the DB engine being used. For more information, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon RDS User Guide.<br>This setting doesn't apply to RDS Custom DB instances. |
| `ProcessorFeatures` | list<[ProcessorFeature](shapes-2.md#processorfeature)> | no |  | The number of CPU cores and the number of threads per core for the DB instance class of the DB instance.<br>This setting doesn't apply to RDS Custom DB instances. |
| `UseDefaultProcessorFeatures` | boolean | no |  | Specifies whether the DB instance class of the DB instance uses its default processor features.<br>This setting doesn't apply to RDS Custom DB instances. |
| `DeletionProtection` | boolean | no |  | Specifies whether to enable deletion protection for the DB instance. The database can't be deleted when deletion protection is enabled. By default, deletion protection isn't enabled. For more information, see [Deleting a DB Instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_DeleteInstance.html). |
| `Domain` | string | no |  | The Active Directory directory ID to create the DB instance in. Currently, only MySQL, Microsoft SQL Server, Oracle, and PostgreSQL DB instances can be created in an Active Directory Domain.<br>For more information, see [Kerberos Authentication](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/kerberos-authentication.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to RDS Custom DB instances. |
| `DomainIAMRoleName` | string | no |  | The name of the IAM role to use when making API calls to the Directory Service.<br>This setting doesn't apply to RDS Custom DB instances. |
| `DomainFqdn` | string | no |  | The fully qualified domain name (FQDN) of an Active Directory domain.<br>Constraints:<br>- Can't be longer than 64 characters.<br>Example: `mymanagedADtest.mymanagedAD.mydomain` |
| `DomainOu` | string | no |  | The Active Directory organizational unit for your DB instance to join.<br>Constraints:<br>- Must be in the distinguished name format.<br>- Can't be longer than 64 characters.<br>Example: `OU=mymanagedADtestOU,DC=mymanagedADtest,DC=mymanagedAD,DC=mydomain` |
| `DomainAuthSecretArn` | string | no |  | The ARN for the Secrets Manager secret with the credentials for the user joining the domain.<br>Example: `arn:aws:secretsmanager:region:account-number:secret:myselfmanagedADtestsecret-123456` |
| `DomainDnsIps` | list<string> | no |  | The IPv4 DNS IP addresses of your primary and secondary Active Directory domain controllers.<br>Constraints:<br>- Two IP addresses must be provided. If there isn't a secondary domain controller, use the IP address of the primary domain controller for both entries in the list.<br>Example: `123.124.125.126,234.235.236.237` |
| `ReplicaMode` | [ReplicaMode](shapes-2.md#replicamode) | no |  | The open mode of the replica database.<br>This parameter is only supported for Db2 DB instances and Oracle DB instances.<br>Db2<br>Standby DB replicas are included in Db2 Advanced Edition (AE), Db2 Community Edition (CE), and Db2 Standard Edition (SE). The main use case for standby replicas is cross-Region disaster recovery. Because it doesn't accept user connections, a standby replica can't serve a read-only workload.<br>You can create a combination of standby and read-only DB replicas for the same primary DB instance. For more information, see [Working with replicas for Amazon RDS for Db2](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/db2-replication.html) in the Amazon RDS User Guide.<br>To create standby DB replicas for RDS for Db2, set this parameter to `mounted`.<br>Oracle<br>Mounted DB replicas are included in Oracle Database Enterprise Edition. The main use case for mounted replicas is cross-Region disaster recovery. The primary database doesn't use Active Data Guard to transmit information to the mounted replica. Because it doesn't accept user connections, a mounted replica can't serve a read-only workload.<br>You can create a combination of mounted and read-only DB replicas for the same primary DB instance. For more information, see [Working with read replicas for Amazon RDS for Oracle](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/oracle-read-replicas.html) in the Amazon RDS User Guide.<br>For RDS Custom, you must specify this parameter and set it to `mounted`. The value won't be set by default. After replica creation, you can manage the open mode manually. |
| `EnableCustomerOwnedIp` | boolean | no |  | Specifies whether to enable a customer-owned IP address (CoIP) for an RDS on Outposts read replica.<br>A CoIP provides local or external connectivity to resources in your Outpost subnets through your on-premises network. For some use cases, a CoIP can provide lower latency for connections to the read replica from outside of its virtual private cloud (VPC) on your local network.<br>For more information about RDS on Outposts, see [Working with Amazon RDS on Amazon Web Services Outposts](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-on-outposts.html) in the Amazon RDS User Guide.<br>For more information about CoIPs, see [Customer-owned IP addresses](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html#ip-addressing) in the Amazon Web Services Outposts User Guide. |
| `NetworkType` | string | no |  | The network type of the DB instance.<br>Valid Values:<br>- `IPV4`<br>- `DUAL`<br>The network type is determined by the `DBSubnetGroup` specified for read replica. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon RDS User Guide. |
| `MaxAllocatedStorage` | integer | no |  | The upper limit in gibibytes (GiB) to which Amazon RDS can automatically scale the storage of the DB instance.<br>For more information about this setting, including limitations that apply to it, see [Managing capacity automatically with Amazon RDS storage autoscaling](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.StorageTypes.html#USER_PIOPS.Autoscaling) in the Amazon RDS User Guide. |
| `BackupTarget` | string | no |  | The location where RDS stores automated backups and manual snapshots.<br>Valid Values:<br>- `local` for Dedicated Local Zones<br>- `region` for Amazon Web Services Region |
| `CustomIamInstanceProfile` | string | no |  | The instance profile associated with the underlying Amazon EC2 instance of an RDS Custom DB instance. The instance profile must meet the following requirements:<br>- The profile must exist in your account.<br>- The profile must have an IAM role that Amazon EC2 has permissions to assume.<br>- The instance profile name and the associated IAM role name must start with the prefix `AWSRDSCustom`.<br>For the list of permissions required for the IAM role, see [Configure IAM and your VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-setup-orcl.html#custom-setup-orcl.iam-vpc) in the Amazon RDS User Guide.<br>This setting is required for RDS Custom DB instances. |
| `AllocatedStorage` | integer | no |  | The amount of storage (in gibibytes) to allocate initially for the read replica. Follow the allocation rules specified in `CreateDBInstance`.<br>This setting isn't valid for RDS for SQL Server.<br>Note:<br>Be sure to allocate enough storage for your read replica so that the create operation can succeed. You can also allocate additional storage for future growth. |
| `SourceDBClusterIdentifier` | string | no |  | The identifier of the Multi-AZ DB cluster that will act as the source for the read replica. Each DB cluster can have up to 15 read replicas.<br>Constraints:<br>- Must be the identifier of an existing Multi-AZ DB cluster.<br>- Can't be specified if the `SourceDBInstanceIdentifier` parameter is also specified.<br>- The specified DB cluster must have automatic backups enabled, that is, its backup retention period must be greater than 0.<br>- The source DB cluster must be in the same Amazon Web Services Region as the read replica. Cross-Region replication isn't supported. |
| `DedicatedLogVolume` | boolean | no |  | Indicates whether the DB instance has a dedicated log volume (DLV) enabled. |
| `UpgradeStorageConfig` | boolean | no |  | Whether to upgrade the storage file system configuration on the read replica. This option migrates the read replica from the old storage file system layout to the preferred layout. |
| `CACertificateIdentifier` | string | no |  | The CA certificate identifier to use for the read replica's server certificate.<br>This setting doesn't apply to RDS Custom DB instances.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide. |
| `AdditionalStorageVolumes` | list<[AdditionalStorageVolume](shapes-1.md#additionalstoragevolume)> | no |  | A list of additional storage volumes to create for the DB instance. You can create up to three additional storage volumes using the names `rdsdbdata2`, `rdsdbdata3`, and `rdsdbdata4`. Additional storage volumes are supported for RDS for Oracle and RDS for SQL Server DB instances only. |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB instance.<br>Valid Values:<br>- `auto-backup` - The DB instance's automated backup. |
| `DBCapacityReservationIdentifier` | string | no | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The identifier or the name of the DB capacity reservation to associate with this read replica. You can specify the identifier, which has the prefix `dbcr-`, or the reservation name. When you specify this parameter, the read replica uses reserved capacity from the specified reservation. A read replica uses one unit of reserved capacity, in the same way as any other DB instance.<br>If you specify `AvailabilityZone`, Amazon RDS places the DB instance in that Availability Zone, and the reservation must cover it.<br>Constraints:<br>- The reservation must reserve capacity for the DB instance class and the database engine of the DB instance.<br>- If the reservation reserves capacity for a specific license model, the license model of the source DB instance must match it. A read replica inherits its license model from the source DB instance.<br>- The reservation must be in the `active` state, and it must not be past its end date.<br>- If you specify `AvailabilityZone`, it must be one of the Availability Zones of the reservation.<br>- For a Multi-AZ DB instance, the reservation must cover two or more Availability Zones. A Multi-AZ DB instance uses one unit of reserved capacity in each of two Availability Zones. If the reservation covers more than two Availability Zones, Amazon RDS chooses the two that the DB instance uses.<br>- The reservation must have available capacity in each Availability Zone that the DB instance uses.<br>- The DB subnet group must be in a VPC with default tenancy.<br>- The DB subnet group must cover each Availability Zone that the DB instance uses. |

Response (`CreateDBInstanceReadReplicaResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-3.md#dbinstance) |  |  |

Errors: [`CertificateNotFoundFault`](shapes-1.md#certificatenotfoundfault), [`DBCapacityReservationNotFoundFault`](shapes-1.md#dbcapacityreservationnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceAlreadyExistsFault`](shapes-1.md#dbinstancealreadyexistsfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBSecurityGroupNotFoundFault`](shapes-1.md#dbsecuritygroupnotfoundfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotAllowedFault`](shapes-1.md#dbsubnetgroupnotallowedfault), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`DomainNotFoundFault`](shapes-1.md#domainnotfoundfault), [`InstanceQuotaExceededFault`](shapes-2.md#instancequotaexceededfault), [`InsufficientDBInstanceCapacityFault`](shapes-2.md#insufficientdbinstancecapacityfault), [`InvalidDBCapacityReservationStateFault`](shapes-2.md#invaliddbcapacityreservationstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`InvalidDBSubnetGroupFault`](shapes-2.md#invaliddbsubnetgroupfault), [`InvalidSubnet`](shapes-2.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupported`](shapes-2.md#networktypenotsupported), [`OptionGroupNotFoundFault`](shapes-2.md#optiongroupnotfoundfault), [`ProvisionedIopsNotAvailableInAZFault`](shapes-2.md#provisionediopsnotavailableinazfault), [`StorageQuotaExceededFault`](shapes-3.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-3.md#storagetypenotsupportedfault), [`TenantDatabaseQuotaExceededFault`](shapes-3.md#tenantdatabasequotaexceededfault), [`VpcEncryptionControlViolationException`](shapes-3.md#vpcencryptioncontrolviolationexception)

Example from the model (`smithy.api#examples` of `CreateDBInstanceReadReplica`, lines 6688-6704 of the model file, verbatim): To create a DB instance read replica

```json
          {
            "title": "To create a DB instance read replica",
            "documentation": "This example creates a read replica of an existing DB instance named test-instance. The read replica is named test-instance-repl.",
            "input": {
              "DBInstanceIdentifier": "test-instance-repl",
              "SourceDBInstanceIdentifier": "test-instance"
            },
            "output": {
              "DBInstance": {
                "IAMDatabaseAuthenticationEnabled": false,
                "MonitoringInterval": 0,
                "DBInstanceArn": "arn:aws:rds:us-east-1:123456789012:db:test-instance-repl",
                "ReadReplicaSourceDBInstanceIdentifier": "test-instance",
                "DBInstanceIdentifier": "test-instance-repl"
              }
            }
          }
```

### `CreateDBParameterGroup`

- Creates a new DB parameter group.<br>A DB parameter group is initially created with the default parameters for the database engine used by the DB instance. To provide custom values for any of the parameters, you must modify the group after creating it using `ModifyDBParameterGroup`. Once you've created a DB parameter group, you need to associate it with your DB instance using `ModifyDBInstance`. When you associate a new DB parameter group with a running DB instance, you need to reboot the DB instance without failover for the new DB parameter group and associated settings to take effect.<br>This command doesn't apply to RDS Custom.
- HTTP: `POST /` with `Action=CreateDBParameterGroup`
- CLI: `aws rds create-db-parameter-group`
- boto3: `create_db_parameter_group` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBParameterGroup`

Request (`CreateDBParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | yes |  | The name of the DB parameter group.<br>Constraints:<br>- Must be 1 to 255 letters, numbers, or hyphens.<br>- First character must be a letter<br>- Can't end with a hyphen or contain two consecutive hyphens<br>Note:<br>This value is stored as a lowercase string. |
| `DBParameterGroupFamily` | string | yes |  | The DB parameter group family name. A DB parameter group can be associated with one and only one DB parameter group family, and can be applied only to a DB instance running a database engine and engine version compatible with that DB parameter group family.<br>To list all of the available parameter group families for a DB engine, use the following command:<br>`aws rds describe-db-engine-versions --query "DBEngineVersions[].DBParameterGroupFamily" --engine <engine>`<br>For example, to list all of the available parameter group families for the MySQL DB engine, use the following command:<br>`aws rds describe-db-engine-versions --query "DBEngineVersions[].DBParameterGroupFamily" --engine mysql`<br>Note:<br>The output contains duplicates.<br>The following are the valid DB engine values:<br>- `aurora-mysql`<br>- `aurora-postgresql`<br>- `db2-ae`<br>- `db2-ce`<br>- `db2-se`<br>- `mysql`<br>- `oracle-ee`<br>- `oracle-ee-cdb`<br>- `oracle-se2`<br>- `oracle-se2-cdb`<br>- `postgres`<br>- `sqlserver-ee`<br>- `sqlserver-se`<br>- `sqlserver-ex`<br>- `sqlserver-web` |
| `Description` | string | yes |  | The description for the DB parameter group. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the DB parameter group. |

Response (`CreateDBParameterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBParameterGroup` | [DBParameterGroup](shapes-1.md#dbparametergroup) |  |  |

Errors: [`DBParameterGroupAlreadyExistsFault`](shapes-1.md#dbparametergroupalreadyexistsfault), [`DBParameterGroupQuotaExceededFault`](shapes-1.md#dbparametergroupquotaexceededfault)

Example from the model (`smithy.api#examples` of `CreateDBParameterGroup`, lines 7057-7073 of the model file, verbatim): To create a DB parameter group

```json
          {
            "title": "To create a DB parameter group",
            "documentation": "The following example creates a DB parameter group.",
            "input": {
              "DBParameterGroupName": "mydbparametergroup",
              "DBParameterGroupFamily": "MySQL8.0",
              "Description": "My new parameter group"
            },
            "output": {
              "DBParameterGroup": {
                "DBParameterGroupName": "mydbparametergroup",
                "DBParameterGroupFamily": "mysql8.0",
                "Description": "My new parameter group",
                "DBParameterGroupArn": "arn:aws:rds:us-east-1:123456789012:pg:mydbparametergroup"
              }
            }
          }
```

### `CreateDBProxy`

- Creates a new DB proxy.
- HTTP: `POST /` with `Action=CreateDBProxy`
- CLI: `aws rds create-db-proxy`
- boto3: `create_db_proxy` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBProxy`, `iam:PassRole`

Request (`CreateDBProxyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyName` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier for the proxy. This name must be unique for all proxies owned by your Amazon Web Services account in the specified Amazon Web Services Region. An identifier must begin with a letter and must contain only ASCII letters, digits, and hyphens; it can't end with a hyphen or contain two consecutive hyphens. |
| `EngineFamily` | [EngineFamily](shapes-1.md#enginefamily) | yes |  | The kinds of databases that the proxy can connect to. This value determines which database network protocol the proxy recognizes when it interprets network traffic to and from the database. For Aurora MySQL, RDS for MariaDB, and RDS for MySQL databases, specify `MYSQL`. For Aurora PostgreSQL and RDS for PostgreSQL databases, specify `POSTGRESQL`. For RDS for Microsoft SQL Server, specify `SQLSERVER`. |
| `DefaultAuthScheme` | [DefaultAuthScheme](shapes-1.md#defaultauthscheme) | no |  | The default authentication scheme that the proxy uses for client connections to the proxy and connections from the proxy to the underlying database. Valid values are `NONE` and `IAM_AUTH`. When set to `IAM_AUTH`, the proxy uses end-to-end IAM authentication to connect to the database. If you don't specify `DefaultAuthScheme` or specify this parameter as `NONE`, you must specify the `Auth` option. |
| `Auth` | list<[UserAuthConfig](shapes-3.md#userauthconfig)> | no | length 0..200 | The authorization mechanism that the proxy uses. |
| `RoleArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM role that the proxy uses to access secrets in Amazon Web Services Secrets Manager. |
| `VpcSubnetIds` | list<string> | yes |  | One or more VPC subnet IDs to associate with the new proxy. |
| `VpcSecurityGroupIds` | list<string> | no |  | One or more VPC security group IDs to associate with the new proxy. |
| `RequireTLS` | boolean | no |  | Specifies whether Transport Layer Security (TLS) encryption is required for connections to the proxy. By enabling this setting, you can enforce encrypted TLS connections to the proxy. |
| `IdleClientTimeout` | integer | no |  | The number of seconds that a connection to the proxy can be inactive before the proxy disconnects it. You can set this value higher or lower than the connection timeout limit for the associated database. |
| `DebugLogging` | boolean | no |  | Specifies whether the proxy logs detailed connection and query information. When you enable `DebugLogging`, the proxy captures connection details and connection pool behavior from your queries. Debug logging increases CloudWatch costs and can impact proxy performance. Enable this option only when you need to troubleshoot connection or performance issues. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | An optional set of key-value pairs to associate arbitrary data of your choosing with the proxy. |
| `EndpointNetworkType` | [EndpointNetworkType](shapes-1.md#endpointnetworktype) | no |  | The network type of the DB proxy endpoint. The network type determines the IP version that the proxy endpoint supports.<br>Valid values:<br>- `IPV4` - The proxy endpoint supports IPv4 only.<br>- `IPV6` - The proxy endpoint supports IPv6 only.<br>- `DUAL` - The proxy endpoint supports both IPv4 and IPv6.<br>Default: `IPV4`<br>Constraints:<br>- If you specify `IPV6` or `DUAL`, the VPC and all subnets must have an IPv6 CIDR block.<br>- If you specify `IPV6` or `DUAL`, the VPC tenancy cannot be `dedicated`. |
| `TargetConnectionNetworkType` | [TargetConnectionNetworkType](shapes-3.md#targetconnectionnetworktype) | no |  | The network type that the proxy uses to connect to the target database. The network type determines the IP version that the proxy uses for connections to the database.<br>Valid values:<br>- `IPV4` - The proxy connects to the database using IPv4 only.<br>- `IPV6` - The proxy connects to the database using IPv6 only.<br>Default: `IPV4`<br>Constraints:<br>- If you specify `IPV6`, the database must support dual-stack mode. RDS doesn't support IPv6-only databases.<br>- All targets registered with the proxy must be compatible with the specified network type. |

Response (`CreateDBProxyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBProxy` | [DBProxy](shapes-3.md#dbproxy) |  | The `DBProxy` structure corresponding to the new proxy. |

Errors: [`DBProxyAlreadyExistsFault`](shapes-1.md#dbproxyalreadyexistsfault), [`DBProxyQuotaExceededFault`](shapes-1.md#dbproxyquotaexceededfault), [`InvalidSubnet`](shapes-2.md#invalidsubnet)

### `CreateDBProxyEndpoint`

- Creates a `DBProxyEndpoint`. Only applies to proxies that are associated with Aurora DB clusters. You can use DB proxy endpoints to specify read/write or read-only access to the DB cluster. You can also use DB proxy endpoints to access a DB proxy through a different VPC than the proxy's default VPC.
- HTTP: `POST /` with `Action=CreateDBProxyEndpoint`
- CLI: `aws rds create-db-proxy-endpoint`
- boto3: `create_db_proxy_endpoint` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBProxyEndpoint`

Request (`CreateDBProxyEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyName` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the DB proxy associated with the DB proxy endpoint that you create. |
| `DBProxyEndpointName` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the DB proxy endpoint to create. |
| `VpcSubnetIds` | list<string> | yes |  | The VPC subnet IDs for the DB proxy endpoint that you create. You can specify a different set of subnet IDs than for the original DB proxy. |
| `VpcSecurityGroupIds` | list<string> | no |  | The VPC security group IDs for the DB proxy endpoint that you create. You can specify a different set of security group IDs than for the original DB proxy. The default is the default security group for the VPC. |
| `TargetRole` | [DBProxyEndpointTargetRole](shapes-1.md#dbproxyendpointtargetrole) | no |  | The role of the DB proxy endpoint. The role determines whether the endpoint can be used for read/write or only read operations. The default is `READ_WRITE`. The only role that proxies for RDS for Microsoft SQL Server support is `READ_WRITE`. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `EndpointNetworkType` | [EndpointNetworkType](shapes-1.md#endpointnetworktype) | no |  | The network type of the DB proxy endpoint. The network type determines the IP version that the proxy endpoint supports.<br>Valid values:<br>- `IPV4` - The proxy endpoint supports IPv4 only.<br>- `IPV6` - The proxy endpoint supports IPv6 only.<br>- `DUAL` - The proxy endpoint supports both IPv4 and IPv6.<br>Default: `IPV4`<br>Constraints:<br>- If you specify `IPV6` or `DUAL`, the VPC and all subnets must have an IPv6 CIDR block.<br>- If you specify `IPV6` or `DUAL`, the VPC tenancy cannot be `dedicated`. |

Response (`CreateDBProxyEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBProxyEndpoint` | [DBProxyEndpoint](shapes-1.md#dbproxyendpoint) |  | The `DBProxyEndpoint` object that is created by the API operation. The DB proxy endpoint that you create might provide capabilities such as read/write or read-only operations, or using a different VPC than the proxy's default VPC. |

Errors: [`DBProxyEndpointAlreadyExistsFault`](shapes-1.md#dbproxyendpointalreadyexistsfault), [`DBProxyEndpointQuotaExceededFault`](shapes-1.md#dbproxyendpointquotaexceededfault), [`DBProxyNotFoundFault`](shapes-1.md#dbproxynotfoundfault), [`InvalidDBProxyStateFault`](shapes-2.md#invaliddbproxystatefault), [`InvalidSubnet`](shapes-2.md#invalidsubnet)

### `CreateDBSecurityGroup`

- Creates a new DB security group. DB security groups control access to a DB instance.<br>A DB security group controls access to EC2-Classic DB instances that are not in a VPC.<br>Note:<br>EC2-Classic was retired on August 15, 2022. If you haven't migrated from EC2-Classic to a VPC, we recommend that you migrate as soon as possible. For more information, see [Migrate from EC2-Classic to a VPC](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/vpc-migrate.html) in the Amazon EC2 User Guide, the blog [EC2-Classic Networking is Retiring – Here’s How to Prepare](http://aws.amazon.com/blogs/aws/ec2-classic-is-retiring-heres-how-to-prepare/), and [Moving a DB instance not in a VPC into a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.Non-VPC2VPC.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=CreateDBSecurityGroup`
- CLI: `aws rds create-db-security-group`
- boto3: `create_db_security_group` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBSecurityGroup`

Request (`CreateDBSecurityGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSecurityGroupName` | string | yes |  | The name for the DB security group. This value is stored as a lowercase string.<br>Constraints:<br>- Must be 1 to 255 letters, numbers, or hyphens.<br>- First character must be a letter<br>- Can't end with a hyphen or contain two consecutive hyphens<br>- Must not be "Default"<br>Example: `mysecuritygroup` |
| `DBSecurityGroupDescription` | string | yes |  | The description for the DB security group. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the DB security group. |

Response (`CreateDBSecurityGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSecurityGroup` | [DBSecurityGroup](shapes-2.md#dbsecuritygroup) |  |  |

Errors: [`DBSecurityGroupAlreadyExistsFault`](shapes-1.md#dbsecuritygroupalreadyexistsfault), [`DBSecurityGroupNotSupportedFault`](shapes-1.md#dbsecuritygroupnotsupportedfault), [`DBSecurityGroupQuotaExceededFault`](shapes-1.md#dbsecuritygroupquotaexceededfault)

Example from the model (`smithy.api#examples` of `CreateDBSecurityGroup`, lines 7376-7386 of the model file, verbatim): To create a DB security group.

```json
          {
            "title": "To create a DB security group.",
            "documentation": "This example creates a DB security group.",
            "input": {
              "DBSecurityGroupName": "mydbsecuritygroup",
              "DBSecurityGroupDescription": "My DB security group"
            },
            "output": {
              "DBSecurityGroup": {}
            }
          }
```

### `CreateDBShardGroup`

- Creates a new DB shard group for Aurora Limitless Database. You must enable Aurora Limitless Database to create a DB shard group.<br>Valid for: Aurora DB clusters only
- HTTP: `POST /` with `Action=CreateDBShardGroup`
- CLI: `aws rds create-db-shard-group`
- boto3: `create_db_shard_group` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBShardGroup`

Request (`CreateDBShardGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBShardGroupIdentifier` | string | yes |  | The name of the DB shard group. |
| `DBClusterIdentifier` | string | yes |  | The name of the primary DB cluster for the DB shard group. |
| `ComputeRedundancy` | integer | no |  | Specifies whether to create standby standby DB data access shard for the DB shard group. Valid values are the following:<br>- 0 - Creates a DB shard group without a standby DB data access shard. This is the default value.<br>- 1 - Creates a DB shard group with a standby DB data access shard in a different Availability Zone (AZ).<br>- 2 - Creates a DB shard group with two standby DB data access shard in two different AZs. |
| `MaxACU` | double | yes |  | The maximum capacity of the DB shard group in Aurora capacity units (ACUs). |
| `MinACU` | double | no |  | The minimum capacity of the DB shard group in Aurora capacity units (ACUs). |
| `PubliclyAccessible` | boolean | no |  | Specifies whether the DB shard group is publicly accessible.<br>When the DB shard group is publicly accessible, its Domain Name System (DNS) endpoint resolves to the private IP address from within the DB shard group's virtual private cloud (VPC). It resolves to the public IP address from outside of the DB shard group's VPC. Access to the DB shard group is ultimately controlled by the security group it uses. That public access is not permitted if the security group assigned to the DB shard group doesn't permit it.<br>When the DB shard group isn't publicly accessible, it is an internal DB shard group with a DNS name that resolves to a private IP address.<br>Default: The default behavior varies depending on whether `DBSubnetGroupName` is specified.<br>If `DBSubnetGroupName` isn't specified, and `PubliclyAccessible` isn't specified, the following applies:<br>- If the default VPC in the target Region doesn’t have an internet gateway attached to it, the DB shard group is private.<br>- If the default VPC in the target Region has an internet gateway attached to it, the DB shard group is public.<br>If `DBSubnetGroupName` is specified, and `PubliclyAccessible` isn't specified, the following applies:<br>- If the subnets are part of a VPC that doesn’t have an internet gateway attached to it, the DB shard group is private.<br>- If the subnets are part of a VPC that has an internet gateway attached to it, the DB shard group is public. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |

Response (`DBShardGroup`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBShardGroupResourceId` | string |  | The Amazon Web Services Region-unique, immutable identifier for the DB shard group. |
| `DBShardGroupIdentifier` | string | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the DB shard group. |
| `DBClusterIdentifier` | string |  | The name of the primary DB cluster for the DB shard group. |
| `MaxACU` | double |  | The maximum capacity of the DB shard group in Aurora capacity units (ACUs). |
| `MinACU` | double |  | The minimum capacity of the DB shard group in Aurora capacity units (ACUs). |
| `ComputeRedundancy` | integer |  | Specifies whether to create standby DB shard groups for the DB shard group. Valid values are the following:<br>- 0 - Creates a DB shard group without a standby DB shard group. This is the default value.<br>- 1 - Creates a DB shard group with a standby DB shard group in a different Availability Zone (AZ).<br>- 2 - Creates a DB shard group with two standby DB shard groups in two different AZs. |
| `Status` | string |  | The status of the DB shard group. |
| `PubliclyAccessible` | boolean |  | Indicates whether the DB shard group is publicly accessible.<br>When the DB shard group is publicly accessible, its Domain Name System (DNS) endpoint resolves to the private IP address from within the DB shard group's virtual private cloud (VPC). It resolves to the public IP address from outside of the DB shard group's VPC. Access to the DB shard group is ultimately controlled by the security group it uses. That public access isn't permitted if the security group assigned to the DB shard group doesn't permit it.<br>When the DB shard group isn't publicly accessible, it is an internal DB shard group with a DNS name that resolves to a private IP address.<br>For more information, see CreateDBShardGroup.<br>This setting is only for Aurora Limitless Database. |
| `Endpoint` | string |  | The connection endpoint for the DB shard group. |
| `DBShardGroupArn` | string |  | The Amazon Resource Name (ARN) for the DB shard group. |
| `TagList` | list<[Tag](shapes-3.md#tag)> |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBShardGroupAlreadyExistsFault`](shapes-1.md#dbshardgroupalreadyexistsfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`MaxDBShardGroupLimitReached`](shapes-2.md#maxdbshardgrouplimitreached), [`NetworkTypeNotSupported`](shapes-2.md#networktypenotsupported), [`UnsupportedDBEngineVersionFault`](shapes-3.md#unsupporteddbengineversionfault)

### `CreateDBSnapshot`

- Creates a snapshot of a DB instance. The source DB instance must be in the `available` or `storage-optimization` state.
- HTTP: `POST /` with `Action=CreateDBSnapshot`
- CLI: `aws rds create-db-snapshot`
- boto3: `create_db_snapshot` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBSnapshot`

Request (`CreateDBSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSnapshotIdentifier` | string | yes |  | The identifier for the DB snapshot.<br>Constraints:<br>- Can't be null, empty, or blank<br>- Must contain from 1 to 255 letters, numbers, or hyphens<br>- First character must be a letter<br>- Can't end with a hyphen or contain two consecutive hyphens<br>Example: `my-snapshot-id` |
| `DBInstanceIdentifier` | string | yes |  | The identifier of the DB instance that you want to create the snapshot of.<br>Constraints:<br>- Must match the identifier of an existing DBInstance. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |

Response (`CreateDBSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSnapshot` | [DBSnapshot](shapes-3.md#dbsnapshot) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSnapshotAlreadyExistsFault`](shapes-1.md#dbsnapshotalreadyexistsfault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`SnapshotQuotaExceededFault`](shapes-2.md#snapshotquotaexceededfault)

Example from the model (`smithy.api#examples` of `CreateDBSnapshot`, lines 7545-7579 of the model file, verbatim): To create a DB snapshot

```json
          {
            "title": "To create a DB snapshot",
            "documentation": "The following example creates a DB snapshot.",
            "input": {
              "DBSnapshotIdentifier": "database-mysql",
              "DBInstanceIdentifier": "mydbsnapshot"
            },
            "output": {
              "DBSnapshot": {
                "DBSnapshotIdentifier": "mydbsnapshot",
                "DBInstanceIdentifier": "database-mysql",
                "Engine": "mysql",
                "AllocatedStorage": 100,
                "Status": "creating",
                "Port": 3306,
                "AvailabilityZone": "us-east-1b",
                "VpcId": "vpc-6594f31c",
                "InstanceCreateTime": "2019-04-30T15:45:53.663Z",
                "MasterUsername": "admin",
                "EngineVersion": "8.0.32",
                "LicenseModel": "general-public-license",
                "SnapshotType": "manual",
                "Iops": 1000,
                "OptionGroupName": "default:mysql-8-0",
                "PercentProgress": 0,
                "StorageType": "io1",
                "Encrypted": true,
                "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/AKIAIOSFODNN7EXAMPLE",
                "DBSnapshotArn": "arn:aws:rds:us-east-1:123456789012:snapshot:mydbsnapshot",
                "IAMDatabaseAuthenticationEnabled": false,
                "ProcessorFeatures": [],
                "DbiResourceId": "db-AKIAIOSFODNN7EXAMPLE"
              }
            }
          }
```

### `CreateDBSubnetGroup`

- Creates a new DB subnet group. DB subnet groups must contain at least one subnet in at least two AZs in the Amazon Web Services Region.
- HTTP: `POST /` with `Action=CreateDBSubnetGroup`
- CLI: `aws rds create-db-subnet-group`
- boto3: `create_db_subnet_group` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBSubnetGroup`

Request (`CreateDBSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | yes |  | The name for the DB subnet group. This value is stored as a lowercase string.<br>Constraints:<br>- Must contain no more than 255 letters, numbers, periods, underscores, spaces, or hyphens.<br>- Must not be default.<br>- First character must be a letter.<br>Example: `mydbsubnetgroup` |
| `DBSubnetGroupDescription` | string | yes |  | The description for the DB subnet group. |
| `SubnetIds` | list<string> | yes |  | The EC2 Subnet IDs for the DB subnet group. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the DB subnet group. |

Response (`CreateDBSubnetGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSubnetGroup` | [DBSubnetGroup](shapes-3.md#dbsubnetgroup) |  |  |

Errors: [`DBSubnetGroupAlreadyExistsFault`](shapes-1.md#dbsubnetgroupalreadyexistsfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupQuotaExceededFault`](shapes-1.md#dbsubnetgroupquotaexceededfault), [`DBSubnetQuotaExceededFault`](shapes-1.md#dbsubnetquotaexceededfault), [`InvalidSubnet`](shapes-2.md#invalidsubnet)

Example from the model (`smithy.api#examples` of `CreateDBSubnetGroup`, lines 7650-7694 of the model file, verbatim): To create a DB subnet group

```json
          {
            "title": "To create a DB subnet group",
            "documentation": "The following example creates a DB subnet group called mysubnetgroup using existing subnets.",
            "input": {
              "DBSubnetGroupName": "mysubnetgroup",
              "DBSubnetGroupDescription": "test DB subnet group",
              "SubnetIds": [
                "subnet-0a1dc4e1a6f123456",
                "subnet-070dd7ecb3aaaaaaa",
                "subnet-00f5b198bc0abcdef"
              ]
            },
            "output": {
              "DBSubnetGroup": {
                "DBSubnetGroupName": "mysubnetgroup",
                "DBSubnetGroupDescription": "test DB subnet group",
                "VpcId": "vpc-0f08e7610a1b2c3d4",
                "SubnetGroupStatus": "Complete",
                "Subnets": [
                  {
                    "SubnetIdentifier": "subnet-070dd7ecb3aaaaaaa",
                    "SubnetAvailabilityZone": {
                      "Name": "us-west-2b"
                    },
                    "SubnetStatus": "Active"
                  },
                  {
                    "SubnetIdentifier": "subnet-00f5b198bc0abcdef",
                    "SubnetAvailabilityZone": {
                      "Name": "us-west-2d"
                    },
                    "SubnetStatus": "Active"
                  },
                  {
                    "SubnetIdentifier": "subnet-0a1dc4e1a6f123456",
                    "SubnetAvailabilityZone": {
                      "Name": "us-west-2b"
                    },
                    "SubnetStatus": "Active"
                  }
                ],
                "DBSubnetGroupArn": "arn:aws:rds:us-west-2:0123456789012:subgrp:mysubnetgroup"
              }
            }
          }
```

### `CreateEventSubscription`

- Creates an RDS event notification subscription. This operation requires a topic Amazon Resource Name (ARN) created by either the RDS console, the SNS console, or the SNS API. To obtain an ARN with SNS, you must create a topic in Amazon SNS and subscribe to the topic. The ARN is displayed in the SNS console.<br>You can specify the type of source (`SourceType`) that you want to be notified of and provide a list of RDS sources (`SourceIds`) that triggers the events. You can also provide a list of event categories (`EventCategories`) for events that you want to be notified of. For example, you can specify `SourceType` = `db-instance`, `SourceIds` = `mydbinstance1`, `mydbinstance2` and `EventCategories` = `Availability`, `Backup`.<br>If you specify both the `SourceType` and `SourceIds`, such as `SourceType` = `db-instance` and `SourceIds` = `myDBInstance1`, you are notified of all the `db-instance` events for the specified source. If you specify a `SourceType` but do not specify `SourceIds`, you receive notice of the events for that source type for all your RDS sources. If you don't specify either the SourceType or the `SourceIds`, you are notified of events generated from all RDS sources belonging to your customer account.<br>For more information about subscribing to an event for RDS DB engines, see [Subscribing to Amazon RDS event notification](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.Subscribing.html) in the Amazon RDS User Guide.<br>For more information about subscribing to an event for Aurora DB engines, see [Subscribing to Amazon RDS event notification](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Events.Subscribing.html) in the Amazon Aurora User Guide.
- HTTP: `POST /` with `Action=CreateEventSubscription`
- CLI: `aws rds create-event-subscription`
- boto3: `create_event_subscription` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateEventSubscription`

Request (`CreateEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the subscription.<br>Constraints: The name must be less than 255 characters. |
| `SnsTopicArn` | string | yes |  | The Amazon Resource Name (ARN) of the SNS topic created for event notification. SNS automatically creates the ARN when you create a topic and subscribe to it.<br>Note:<br>RDS doesn't support FIFO (first in, first out) topics. For more information, see [Message ordering and deduplication (FIFO topics)](https://docs.aws.amazon.com/sns/latest/dg/sns-fifo-topics.html) in the Amazon Simple Notification Service Developer Guide. |
| `SourceType` | string | no |  | The type of source that is generating the events. For example, if you want to be notified of events generated by a DB instance, you set this parameter to `db-instance`. For RDS Proxy events, specify `db-proxy`. If this value isn't specified, all events are returned.<br>Valid Values:`db-instance \| db-cluster \| db-parameter-group \| db-security-group \| db-snapshot \| db-cluster-snapshot \| db-proxy \| zero-etl \| custom-engine-version \| blue-green-deployment` |
| `EventCategories` | list<string> | no |  | A list of event categories for a particular source type (`SourceType`) that you want to subscribe to. You can see a list of the categories for a given source type in the "Amazon RDS event categories and event messages" section of the [Amazon RDS User Guide](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.Messages.html) or the [Amazon Aurora User Guide](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Events.Messages.html). You can also see this list by using the `DescribeEventCategories` operation. |
| `SourceIds` | list<string> | no |  | The list of identifiers of the event sources for which events are returned. If not specified, then all sources are included in the response. An identifier must begin with a letter and must contain only ASCII letters, digits, and hyphens. It can't end with a hyphen or contain two consecutive hyphens.<br>Constraints:<br>- If `SourceIds` are supplied, `SourceType` must also be provided.<br>- If the source type is a DB instance, a `DBInstanceIdentifier` value must be supplied.<br>- If the source type is a DB cluster, a `DBClusterIdentifier` value must be supplied.<br>- If the source type is a DB parameter group, a `DBParameterGroupName` value must be supplied.<br>- If the source type is a DB security group, a `DBSecurityGroupName` value must be supplied.<br>- If the source type is a DB snapshot, a `DBSnapshotIdentifier` value must be supplied.<br>- If the source type is a DB cluster snapshot, a `DBClusterSnapshotIdentifier` value must be supplied.<br>- If the source type is an RDS Proxy, a `DBProxyName` value must be supplied. |
| `Enabled` | boolean | no |  | Specifies whether to activate the subscription. If the event notification subscription isn't activated, the subscription is created but not active. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |

Response (`CreateEventSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`EventSubscriptionQuotaExceededFault`](shapes-1.md#eventsubscriptionquotaexceededfault), [`SNSInvalidTopicFault`](shapes-2.md#snsinvalidtopicfault), [`SNSNoAuthorizationFault`](shapes-2.md#snsnoauthorizationfault), [`SNSTopicArnNotFoundFault`](shapes-2.md#snstopicarnnotfoundfault), [`SourceNotFoundFault`](shapes-2.md#sourcenotfoundfault), [`SubscriptionAlreadyExistFault`](shapes-3.md#subscriptionalreadyexistfault), [`SubscriptionCategoryNotFoundFault`](shapes-3.md#subscriptioncategorynotfoundfault)

Example from the model (`smithy.api#examples` of `CreateEventSubscription`, lines 7782-7810 of the model file, verbatim): To create an event subscription

```json
          {
            "title": "To create an event subscription",
            "documentation": "The following example creates a subscription for backup and recovery events for DB instances in the current AWS account. Notifications are sent to an Amazon Simple Notification Service topic.",
            "input": {
              "SubscriptionName": "my-instance-events",
              "SnsTopicArn": "arn:aws:sns:us-east-1:123456789012:interesting-events",
              "SourceType": "db-instance",
              "EventCategories": [
                "backup",
                "recovery"
              ]
            },
            "output": {
              "EventSubscription": {
                "Status": "creating",
                "CustSubscriptionId": "my-instance-events",
                "SubscriptionCreationTime": "Tue Jul 31 23:22:01 UTC 2018",
                "EventCategoriesList": [
                  "backup",
                  "recovery"
                ],
                "SnsTopicArn": "arn:aws:sns:us-east-1:123456789012:interesting-events",
                "CustomerAwsId": "123456789012",
                "EventSubscriptionArn": "arn:aws:rds:us-east-1:123456789012:es:my-instance-events",
                "SourceType": "db-instance",
                "Enabled": true
              }
            }
          }
```

### `CreateGlobalCluster`

- Creates an Aurora global database spread across multiple Amazon Web Services Regions. The global database contains a single primary cluster with read-write capability, and a read-only secondary cluster that receives data from the primary cluster through high-speed replication performed by the Aurora storage subsystem.<br>You can create a global database that is initially empty, and then create the primary and secondary DB clusters in the global database. Or you can specify an existing Aurora cluster during the create operation, and this cluster becomes the primary cluster of the global database.<br>Note:<br>This operation applies only to Aurora DB clusters.
- HTTP: `POST /` with `Action=CreateGlobalCluster`
- CLI: `aws rds create-global-cluster`
- boto3: `create_global_cluster` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateGlobalCluster`

Request (`CreateGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The cluster identifier for this global database cluster. This parameter is stored as a lowercase string. |
| `SourceDBClusterIdentifier` | string | no |  | The Amazon Resource Name (ARN) to use as the primary cluster of the global database.<br>If you provide a value for this parameter, don't specify values for the following settings because Amazon Aurora uses the values from the specified source DB cluster:<br>- `DatabaseName`<br>- `Engine`<br>- `EngineVersion`<br>- `StorageEncrypted` |
| `Engine` | string | no |  | The database engine to use for this global database cluster.<br>Valid Values: `aurora-mysql \| aurora-postgresql`<br>Constraints:<br>- Can't be specified if `SourceDBClusterIdentifier` is specified. In this case, Amazon Aurora uses the engine of the source DB cluster. |
| `EngineVersion` | string | no |  | The engine version to use for this global database cluster.<br>Constraints:<br>- Can't be specified if `SourceDBClusterIdentifier` is specified. In this case, Amazon Aurora uses the engine version of the source DB cluster. |
| `EngineLifecycleSupport` | string | no |  | The lifecycle type for this global database cluster.<br>Note:<br>By default, this value is set to `open-source-rds-extended-support`, which enrolls your global cluster into Amazon RDS Extended Support. At the end of standard support, you can avoid charges for Extended Support by setting the value to `open-source-rds-extended-support-disabled`. In this case, creating the global cluster will fail if the DB major version is past its end of standard support date.<br>This setting only applies to Aurora PostgreSQL-based global databases.<br>You can use this setting to enroll your global cluster into Amazon RDS Extended Support. With RDS Extended Support, you can run the selected major engine version on your global cluster past the end of standard support for that engine version. For more information, see [Amazon RDS Extended Support with Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/extended-support.html) in the Amazon Aurora User Guide.<br>Valid Values: `open-source-rds-extended-support \| open-source-rds-extended-support-disabled`<br>Default: `open-source-rds-extended-support` |
| `DeletionProtection` | boolean | no |  | Specifies whether to enable deletion protection for the new global database cluster. The global database can't be deleted when deletion protection is enabled. |
| `DatabaseName` | string | no |  | The name for your database of up to 64 alphanumeric characters. If you don't specify a name, Amazon Aurora doesn't create a database in the global database cluster.<br>Constraints:<br>- Can't be specified if `SourceDBClusterIdentifier` is specified. In this case, Amazon Aurora uses the database name from the source DB cluster. |
| `StorageEncrypted` | boolean | no |  | Specifies whether to enable storage encryption for the new global database cluster.<br>Constraints:<br>- Can't be specified if `SourceDBClusterIdentifier` is specified. In this case, Amazon Aurora uses the setting from the source DB cluster. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the global cluster. |

Response (`CreateGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-3.md#globalcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`GlobalClusterAlreadyExistsFault`](shapes-2.md#globalclusteralreadyexistsfault), [`GlobalClusterQuotaExceededFault`](shapes-2.md#globalclusterquotaexceededfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBShardGroupStateFault`](shapes-2.md#invaliddbshardgroupstatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `CreateGlobalCluster`, lines 7908-7928 of the model file, verbatim): To create a global DB cluster

```json
          {
            "title": "To create a global DB cluster",
            "documentation": "The following example creates a new Aurora MySQL-compatible global DB cluster.",
            "input": {
              "GlobalClusterIdentifier": "myglobalcluster",
              "Engine": "aurora-mysql"
            },
            "output": {
              "GlobalCluster": {
                "GlobalClusterIdentifier": "myglobalcluster",
                "GlobalClusterResourceId": "cluster-f0e523bfe07aabb",
                "GlobalClusterArn": "arn:aws:rds::123456789012:global-cluster:myglobalcluster",
                "Status": "available",
                "Engine": "aurora-mysql",
                "EngineVersion": "5.7.mysql_aurora.2.07.2",
                "StorageEncrypted": false,
                "DeletionProtection": false,
                "GlobalClusterMembers": []
              }
            }
          }
```

### `CreateIntegration`

- Creates a zero-ETL integration with Amazon Redshift.
- HTTP: `POST /` with `Action=CreateIntegration`
- CLI: `aws rds create-integration`
- boto3: `create_integration` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateIntegration`

Request (`CreateIntegrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | yes | length 1..255; pattern `^arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:(cluster\|db):[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The Amazon Resource Name (ARN) of the database to use as the source for replication. |
| `TargetArn` | string | yes | length 20..2048 | The ARN of the Redshift data warehouse to use as the target for replication. |
| `IntegrationName` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the integration. |
| `KMSKeyId` | string | no |  | The Amazon Web Services Key Management System (Amazon Web Services KMS) key identifier for the key to use to encrypt the integration. If you don't specify an encryption key, RDS uses a default Amazon Web Services owned key. |
| `AdditionalEncryptionContext` | map<string, string> | no |  | An optional set of non-secret key–value pairs that contains additional contextual information about the data. For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context) in the Amazon Web Services Key Management Service Developer Guide.<br>You can only include this parameter if you specify the `KMSKeyId` parameter. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `DataFilter` | string | no | length 1..25600; pattern `^[a-zA-Z0-9_ "\\\-$,*.:?+\/]*$` | Data filtering options for the integration. For more information, see [Data filtering for Aurora zero-ETL integrations with Amazon Redshift](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/zero-etl.filtering.html) or [Data filtering for Amazon RDS zero-ETL integrations with Amazon Redshift](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/zero-etl.filtering.html). |
| `Description` | string | no | length 0..1000; pattern `.*` | A description of the integration. |
| `DataRules` | string | no | length 1..2097152 | Data rules for the integration, provided as a JSON string. Data rules define how data is processed for the integration. |

Response (`Integration`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SourceArn` | string | length 1..255; pattern `^arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:(cluster\|db):[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The Amazon Resource Name (ARN) of the database used as the source for replication. |
| `TargetArn` | string | length 20..2048 | The ARN of the Redshift data warehouse used as the target for replication. |
| `IntegrationName` | string | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the integration. |
| `IntegrationArn` | string | length 1..255; pattern `^arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:integration:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ARN of the integration. |
| `KMSKeyId` | string |  | The Amazon Web Services Key Management System (Amazon Web Services KMS) key identifier for the key used to to encrypt the integration. |
| `AdditionalEncryptionContext` | map<string, string> |  | The encryption context for the integration. For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context) in the Amazon Web Services Key Management Service Developer Guide. |
| `Status` | [IntegrationStatus](shapes-2.md#integrationstatus) |  | The current status of the integration. |
| `Tags` | list<[Tag](shapes-3.md#tag)> |  |  |
| `ErrorMessage` | string |  | A message describing any error that occurred for the integration. |
| `IntegrationCreateTime` | timestamp |  | The time when the integration was created, in Universal Coordinated Time (UTC). |
| `DataFilter` | string | length 1..25600; pattern `^[a-zA-Z0-9_ "\\\-$,*.:?+\/]*$` | Data filters for the integration. These filters determine which tables from the source database are sent to the target Amazon Redshift data warehouse. |
| `Description` | string | length 0..1000; pattern `.*` | A description of the integration. |
| `DataRules` | string | length 1..2097152 | Data rules for the integration, provided as a JSON string. |
| `CreateTime` | timestamp |  | The time when the integration was created, in Universal Coordinated Time (UTC). |
| `Errors` | list<[IntegrationError](shapes-2.md#integrationerror)> |  | Any errors associated with the integration. |
| `Statistics` | [IntegrationStatistics](shapes-3.md#integrationstatistics) |  | Replication statistics for the integration. The service returns this field only for integrations with an Amazon S3 Tables target, and only when you describe a single integration. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`IntegrationAlreadyExistsFault`](shapes-2.md#integrationalreadyexistsfault), [`IntegrationConflictOperationFault`](shapes-2.md#integrationconflictoperationfault), [`IntegrationQuotaExceededFault`](shapes-2.md#integrationquotaexceededfault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault)

Example from the model (`smithy.api#examples` of `CreateIntegration`, lines 9055-9073 of the model file, verbatim): To create a zero-ETL integration

```json
          {
            "title": "To create a zero-ETL integration",
            "documentation": "The following example creates a zero-ETL integration with Amazon Redshift.",
            "input": {
              "IntegrationName": "my-integration",
              "SourceArn": "arn:aws:rds:us-east-1:123456789012:cluster:my-cluster",
              "TargetArn": "arn:aws:redshift-serverless:us-east-1:123456789012:namespace/62c70612-0302-4db7-8414-b5e3e049f0d8"
            },
            "output": {
              "IntegrationName": "my-integration",
              "IntegrationArn": "arn:aws:rds:us-east-1:123456789012:integration:5b9f3d79-7392-4a3e-896c-58eaa1b53231",
              "SourceArn": "arn:aws:rds:us-east-1:123456789012:cluster:my-cluster",
              "TargetArn": "arn:aws:redshift-serverless:us-east-1:123456789012:namespace/62c70612-0302-4db7-8414-b5e3e049f0d8",
              "Tags": [],
              "CreateTime": "2023-12-28T17:20:20.629Z",
              "KMSKeyId": "arn:aws:kms:us-east-1:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLEaaaaa",
              "Status": "creating"
            }
          }
```

### `CreateOptionGroup`

- Creates a new option group. You can create up to 20 option groups.<br>This command doesn't apply to RDS Custom.
- HTTP: `POST /` with `Action=CreateOptionGroup`
- CLI: `aws rds create-option-group`
- boto3: `create_option_group` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateOptionGroup`

Request (`CreateOptionGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptionGroupName` | string | yes |  | Specifies the name of the option group to be created.<br>Constraints:<br>- Must be 1 to 255 letters, numbers, or hyphens<br>- First character must be a letter<br>- Can't end with a hyphen or contain two consecutive hyphens<br>Example: `myoptiongroup` |
| `EngineName` | string | yes |  | The name of the engine to associate this option group with.<br>Valid Values:<br>- `db2-ae`<br>- `db2-ce`<br>- `db2-se`<br>- `mariadb`<br>- `mysql`<br>- `oracle-ee`<br>- `oracle-ee-cdb`<br>- `oracle-se2`<br>- `oracle-se2-cdb`<br>- `postgres`<br>- `sqlserver-ee`<br>- `sqlserver-se`<br>- `sqlserver-ex`<br>- `sqlserver-web` |
| `MajorEngineVersion` | string | yes |  | Specifies the major version of the engine that this option group should be associated with. |
| `OptionGroupDescription` | string | yes |  | The description of the option group. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the option group. |

Response (`CreateOptionGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OptionGroup` | [OptionGroup](shapes-3.md#optiongroup) |  |  |

Errors: [`OptionGroupAlreadyExistsFault`](shapes-2.md#optiongroupalreadyexistsfault), [`OptionGroupQuotaExceededFault`](shapes-2.md#optiongroupquotaexceededfault)

Example from the model (`smithy.api#examples` of `CreateOptionGroup`, lines 8138-8158 of the model file, verbatim): To Create an Amazon RDS option group

```json
          {
            "title": "To Create an Amazon RDS option group",
            "documentation": "The following example creates a new Amazon RDS option group for Oracle MySQL version 8,0 named MyOptionGroup.",
            "input": {
              "OptionGroupName": "MyOptionGroup",
              "EngineName": "mysql",
              "MajorEngineVersion": "8.0",
              "OptionGroupDescription": "MySQL 8.0 option group"
            },
            "output": {
              "OptionGroup": {
                "OptionGroupName": "myoptiongroup",
                "OptionGroupDescription": "MySQL 8.0 option group",
                "EngineName": "mysql",
                "MajorEngineVersion": "8.0",
                "Options": [],
                "AllowsVpcAndNonVpcInstanceMemberships": true,
                "OptionGroupArn": "arn:aws:rds:us-east-1:123456789012:og:myoptiongroup"
              }
            }
          }
```

### `CreateTenantDatabase`

- Creates a tenant database in a DB instance that uses the multi-tenant configuration. Only RDS for Oracle container database (CDB) instances are supported.
- HTTP: `POST /` with `Action=CreateTenantDatabase`
- CLI: `aws rds create-tenant-database`
- boto3: `create_tenant_database` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateTenantDatabase`

Request (`CreateTenantDatabaseMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The user-supplied DB instance identifier. RDS creates your tenant database in this DB instance. This parameter isn't case-sensitive. |
| `TenantDBName` | string | yes |  | The user-supplied name of the tenant database that you want to create in your DB instance. This parameter has the same constraints as `DBName` in `CreateDBInstance`. |
| `MasterUsername` | string | yes |  | The name for the master user account in your tenant database. RDS creates this user account in the tenant database and grants privileges to the master user. This parameter is case-sensitive.<br>Constraints:<br>- Must be 1 to 16 letters, numbers, or underscores.<br>- First character must be a letter.<br>- Can't be a reserved word for the chosen database engine. |
| `MasterUserPassword` | string | no | sensitive | The password for the master user in your tenant database.<br>Constraints:<br>- Must be 8 to 30 characters.<br>- Can include any printable ASCII character except forward slash (`/`), double quote (`"`), at symbol (`@`), ampersand (`&`), or single quote (`'`).<br>- Can't be specified when `ManageMasterUserPassword` is enabled. |
| `CharacterSetName` | string | no |  | The character set for your tenant database. If you don't specify a value, the character set name defaults to `AL32UTF8`. |
| `NcharCharacterSetName` | string | no |  | The `NCHAR` value for the tenant database. |
| `ManageMasterUserPassword` | boolean | no |  | Specifies whether to manage the master user password with Amazon Web Services Secrets Manager.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide.<br>Constraints:<br>- Can't manage the master user password with Amazon Web Services Secrets Manager if `MasterUserPassword` is specified. |
| `MasterUserSecretKmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to encrypt a secret that is automatically generated and managed in Amazon Web Services Secrets Manager.<br>This setting is valid only if the master user password is managed by RDS in Amazon Web Services Secrets Manager for the DB instance.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>If you don't specify `MasterUserSecretKmsKeyId`, then the `aws/secretsmanager` KMS key is used to encrypt the secret. If the secret is in a different Amazon Web Services account, then you can't use the `aws/secretsmanager` KMS key to encrypt the secret, and you must use a customer managed KMS key.<br>There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |

Response (`CreateTenantDatabaseResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TenantDatabase` | [TenantDatabase](shapes-3.md#tenantdatabase) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`TenantDatabaseAlreadyExistsFault`](shapes-3.md#tenantdatabasealreadyexistsfault), [`TenantDatabaseQuotaExceededFault`](shapes-3.md#tenantdatabasequotaexceededfault)

### `DeleteBlueGreenDeployment`

- Deletes a blue/green deployment.<br>For more information, see [Using Amazon RDS Blue/Green Deployments for database updates](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/blue-green-deployments.html) in the Amazon RDS User Guide and [Using Amazon RDS Blue/Green Deployments for database updates](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/blue-green-deployments.html) in the Amazon Aurora User Guide.
- HTTP: `POST /` with `Action=DeleteBlueGreenDeployment`
- CLI: `aws rds delete-blue-green-deployment`
- boto3: `delete_blue_green_deployment` (client `rds`)
- IAM actions: `rds:DeleteBlueGreenDeployment`, `rds:DeleteDBCluster`, `rds:DeleteDBClusterEndpoint`, `rds:DeleteDBInstance`, `rds:DeleteGlobalCluster`, `rds:PromoteReadReplica`, `rds:PromoteReadReplicaDBCluster`, `rds:RemoveFromGlobalCluster`

Request (`DeleteBlueGreenDeploymentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueGreenDeploymentIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The unique identifier of the blue/green deployment to delete. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match an existing blue/green deployment identifier. |
| `DeleteTarget` | boolean | no |  | Specifies whether to delete the resources in the green environment. You can't specify this option if the blue/green deployment [status](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_BlueGreenDeployment.html) is `SWITCHOVER_COMPLETED`. |

Response (`DeleteBlueGreenDeploymentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BlueGreenDeployment` | [BlueGreenDeployment](shapes-3.md#bluegreendeployment) |  |  |

Errors: [`BlueGreenDeploymentNotFoundFault`](shapes-1.md#bluegreendeploymentnotfoundfault), [`InvalidBlueGreenDeploymentStateFault`](shapes-2.md#invalidbluegreendeploymentstatefault)

Example from the model (`smithy.api#examples` of `DeleteBlueGreenDeployment`, lines 13936-13994 of the model file, verbatim): To delete resources in green environment for an RDS for MySQL DB instance

```json
          {
            "title": "To delete resources in green environment for an RDS for MySQL DB instance",
            "documentation": "The following example deletes the resources in a green environment for an RDS for MySQL DB instance.",
            "input": {
              "BlueGreenDeploymentIdentifier": "bgd-v53303651eexfake",
              "DeleteTarget": true
            },
            "output": {
              "BlueGreenDeployment": {
                "BlueGreenDeploymentIdentifier": "bgd-v53303651eexfake",
                "BlueGreenDeploymentName": "bgd-cli-test-instance",
                "Source": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance",
                "Target": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-green-rkfbpe",
                "SwitchoverDetails": [
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-green-rkfbpe",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-1",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-1-green-j382ha",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-2",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-2-green-ejv4ao",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-3",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-3-green-vlpz3t",
                    "Status": "AVAILABLE"
                  }
                ],
                "Tasks": [
                  {
                    "Name": "CREATING_READ_REPLICA_OF_SOURCE",
                    "Status": "COMPLETED"
                  },
                  {
                    "Name": "DB_ENGINE_VERSION_UPGRADE",
                    "Status": "COMPLETED"
                  },
                  {
                    "Name": "CONFIGURE_BACKUPS",
                    "Status": "COMPLETED"
                  },
                  {
                    "Name": "CREATING_TOPOLOGY_OF_SOURCE",
                    "Status": "COMPLETED"
                  }
                ],
                "Status": "DELETING",
                "CreateTime": "2022-02-25T21:18:51.183Z",
                "DeleteTime": "2022-02-25T22:25:31.331Z"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `DeleteBlueGreenDeployment`, lines 13995-14063 of the model file, verbatim): To delete resources in green environment for an Aurora MySQL DB cluster

```json
          {
            "title": "To delete resources in green environment for an Aurora MySQL DB cluster",
            "documentation": "The following example deletes the resources in a green environment for an Aurora MySQL DB cluster.",
            "input": {
              "BlueGreenDeploymentIdentifier": "bgd-wi89nwzglccsfake",
              "DeleteTarget": true
            },
            "output": {
              "BlueGreenDeployment": {
                "BlueGreenDeploymentIdentifier": "bgd-wi89nwzglccsfake",
                "BlueGreenDeploymentName": "my-blue-green-deployment",
                "Source": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster",
                "Target": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster-green-3rnukl",
                "SwitchoverDetails": [
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster-green-3rnukl",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-1",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-1-green-gpmaxf",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-2",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-2-green-j2oajq",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-3",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-3-green-mkxies",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-excluded-member-endpoint",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-excluded-member-endpoint-green-4sqjrq",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-reader-endpoint",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-reader-endpoint-green-gwwzlg",
                    "Status": "AVAILABLE"
                  }
                ],
                "Tasks": [
                  {
                    "Name": "CREATING_READ_REPLICA_OF_SOURCE",
                    "Status": "COMPLETED"
                  },
                  {
                    "Name": "DB_ENGINE_VERSION_UPGRADE",
                    "Status": "COMPLETED"
                  },
                  {
                    "Name": "CREATE_DB_INSTANCES_FOR_CLUSTER",
                    "Status": "COMPLETED"
                  },
                  {
                    "Name": "CREATE_CUSTOM_ENDPOINTS",
                    "Status": "COMPLETED"
                  }
                ],
                "Status": "DELETING",
                "CreateTime": "2022-02-25T21:12:00.288Z",
                "DeleteTime": "2022-02-25T22:29:11.336Z"
              }
            }
          }
```

### `DeleteCustomDBEngineVersion`

- Deletes a custom engine version. To run this command, make sure you meet the following prerequisites:<br>- The CEV must not be the default for RDS Custom. If it is, change the default before running this command.<br>- The CEV must not be associated with an RDS Custom DB instance, RDS Custom instance snapshot, or automated backup of your RDS Custom instance.<br>Typically, deletion takes a few minutes.<br>Note:<br>The MediaImport service that imports files from Amazon S3 to create CEVs isn't integrated with Amazon Web Services CloudTrail. If you turn on data logging for Amazon RDS in CloudTrail, calls to the `DeleteCustomDbEngineVersion` event aren't logged. However, you might see calls from the API gateway that accesses your Amazon S3 bucket. These calls originate from the MediaImport service for the `DeleteCustomDbEngineVersion` event.<br>For more information, see [Deleting a CEV](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-cev.html#custom-cev.delete) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=DeleteCustomDBEngineVersion`
- CLI: `aws rds delete-custom-db-engine-version`
- boto3: `delete_custom_db_engine_version` (client `rds`)
- IAM actions: `rds:DeleteCustomDBEngineVersion`

Request (`DeleteCustomDBEngineVersionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | yes | length 1..35; pattern `^[A-Za-z0-9-]{1,35}$` | The database engine.<br>RDS Custom for Oracle supports the following values:<br>- `custom-oracle-ee`<br>- `custom-oracle-ee-cdb`<br>- `custom-oracle-se2`<br>- `custom-oracle-se2-cdb`<br>RDS Custom for SQL Server supports the following values:<br>- `custom-sqlserver-ee`<br>- `custom-sqlserver-se`<br>- `custom-sqlserver-web`<br>- `custom-sqlserver-dev`<br>RDS for SQL Server supports the following values:<br>- `sqlserver-ee` (Bring Your Own Media)<br>- `sqlserver-se` (Bring Your Own Media)<br>- `sqlserver-dev-ee` |
| `EngineVersion` | string | yes | length 1..60; pattern `^[a-z0-9_.-]{1,60}$` | The custom engine version (CEV) for your DB instance. This option is required for RDS Custom, but optional for Amazon RDS. The combination of `Engine` and `EngineVersion` is unique per customer per Amazon Web Services Region. |

Response (`DBEngineVersion`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Engine` | string |  | The name of the database engine. |
| `MajorEngineVersion` | string |  | The major engine version of the CEV. |
| `EngineVersion` | string |  | The version number of the database engine. |
| `DatabaseInstallationFilesS3BucketName` | string |  | The name of the Amazon S3 bucket that contains your database installation files. |
| `DatabaseInstallationFilesS3Prefix` | string |  | The Amazon S3 directory that contains the database installation files. If not specified, then no prefix is assumed. |
| `DatabaseInstallationFiles` | list<string> |  | The database installation files (ISO and EXE) that were uploaded to Amazon S3 and used to import the database engine version to Amazon RDS. Returned for RDS for SQL Server engine versions (`sqlserver-ee`, `sqlserver-se`, and `sqlserver-dev-ee`) created from customer-supplied installation media. |
| `CustomDBEngineVersionManifest` | string | length 1..51000; pattern `^[\s\S]*$` | JSON string that lists the installation files and parameters that RDS Custom uses to create a custom engine version (CEV). RDS Custom applies the patches in the order in which they're listed in the manifest. You can set the Oracle home, Oracle base, and UNIX/Linux user and group using the installation parameters. For more information, see [JSON fields in the CEV manifest](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-cev.preparing.html#custom-cev.preparing.manifest.fields) in the Amazon RDS User Guide. |
| `DBParameterGroupFamily` | string |  | The name of the DB parameter group family for the database engine. |
| `DBEngineDescription` | string |  | The description of the database engine. |
| `DBEngineVersionArn` | string |  | The ARN of the custom engine version. |
| `DBEngineVersionDescription` | string |  | The description of the database engine version. |
| `DefaultCharacterSet` | [CharacterSet](shapes-1.md#characterset) |  | The default character set for new instances of this engine version, if the `CharacterSetName` parameter of the CreateDBInstance API isn't specified. |
| `FailureReason` | string |  | The reason that the custom engine version creation failed with an `incompatible-installation-media` status. Applicable to RDS for SQL Server engine versions (`sqlserver-ee`, `sqlserver-se`, and `sqlserver-dev-ee`). |
| `Image` | [CustomDBEngineVersionAMI](shapes-1.md#customdbengineversionami) |  | The EC2 image |
| `DBEngineMediaType` | string |  | The source of the installation media for this engine version. A value of `Customer Provided` indicates that the engine version was created from customer-supplied installation media using `CreateCustomDBEngineVersion`. Applicable to RDS Custom for SQL Server and to RDS for SQL Server engine versions (`sqlserver-ee` and `sqlserver-se` with the `bring-your-own-media` license model, and `sqlserver-dev-ee`). |
| `KMSKeyId` | string |  | The Amazon Web Services KMS key identifier for an encrypted CEV. This parameter is required for RDS Custom, but optional for Amazon RDS. |
| `CreateTime` | timestamp |  | The creation time of the DB engine version. |
| `SupportedCharacterSets` | list<[CharacterSet](shapes-1.md#characterset)> |  | A list of the character sets supported by this engine for the `CharacterSetName` parameter of the `CreateDBInstance` operation. |
| `SupportedNcharCharacterSets` | list<[CharacterSet](shapes-1.md#characterset)> |  | A list of the character sets supported by the Oracle DB engine for the `NcharCharacterSetName` parameter of the `CreateDBInstance` operation. |
| `ValidUpgradeTarget` | list<[UpgradeTarget](shapes-3.md#upgradetarget)> |  | A list of engine versions that this database engine version can be upgraded to. |
| `SupportedTimezones` | list<[Timezone](shapes-3.md#timezone)> |  | A list of the time zones supported by this engine for the `Timezone` parameter of the `CreateDBInstance` action. |
| `ExportableLogTypes` | list<string> |  | The types of logs that the database engine has available for export to CloudWatch Logs. |
| `SupportsLogExportsToCloudwatchLogs` | boolean |  | Indicates whether the engine version supports exporting the log types specified by ExportableLogTypes to CloudWatch Logs. |
| `SupportsReadReplica` | boolean |  | Indicates whether the database engine version supports read replicas. |
| `SupportedEngineModes` | list<string> |  | A list of the supported DB engine modes. |
| `SupportedFeatureNames` | list<string> |  | A list of features supported by the DB engine.<br>The supported features vary by DB engine and DB engine version.<br>To determine the supported features for a specific DB engine and DB engine version using the CLI, use the following command:<br>`aws rds describe-db-engine-versions --engine <engine_name> --engine-version <engine_version>`<br>For example, to determine the supported features for RDS for PostgreSQL version 13.3 using the CLI, use the following command:<br>`aws rds describe-db-engine-versions --engine postgres --engine-version 13.3`<br>The supported features are listed under `SupportedFeatureNames` in the output. |
| `Status` | string |  | The status of the DB engine version, either `available` or `deprecated`. |
| `SupportsParallelQuery` | boolean |  | Indicates whether you can use Aurora parallel query with a specific DB engine version. |
| `SupportsGlobalDatabases` | boolean |  | Indicates whether you can use Aurora global databases with a specific DB engine version. |
| `TagList` | list<[Tag](shapes-3.md#tag)> |  |  |
| `SupportsBabelfish` | boolean |  | Indicates whether the engine version supports Babelfish for Aurora PostgreSQL. |
| `SupportsLimitlessDatabase` | boolean |  | Indicates whether the DB engine version supports Aurora Limitless Database. |
| `SupportsCertificateRotationWithoutRestart` | boolean |  | Indicates whether the engine version supports rotating the server certificate without rebooting the DB instance. |
| `SupportedCACertificateIdentifiers` | list<string> |  | A list of the supported CA certificate identifiers.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide. |
| `SupportsLocalWriteForwarding` | boolean |  | Indicates whether the DB engine version supports forwarding write operations from reader DB instances to the writer DB instance in the DB cluster. By default, write operations aren't allowed on reader DB instances.<br>Valid for: Aurora DB clusters only |
| `SupportsIntegrations` | boolean |  | Indicates whether the DB engine version supports zero-ETL integrations with Amazon Redshift. |
| `ServerlessV2FeaturesSupport` | [ServerlessV2FeaturesSupport](shapes-2.md#serverlessv2featuressupport) |  | Specifies any Aurora Serverless v2 properties or limits that differ between Aurora engine versions. You can test the values of this attribute when deciding which Aurora version to use in a new or upgraded DB cluster. You can also retrieve the version of an existing DB cluster and check whether that version supports certain Aurora Serverless v2 features before you attempt to use those features. |

Errors: [`CustomDBEngineVersionNotFoundFault`](shapes-1.md#customdbengineversionnotfoundfault), [`InvalidCustomDBEngineVersionStateFault`](shapes-2.md#invalidcustomdbengineversionstatefault)

### `DeleteDBCluster`

- The DeleteDBCluster action deletes a previously provisioned DB cluster. When you delete a DB cluster, all automated backups for that DB cluster are deleted and can't be recovered. Manual DB cluster snapshots of the specified DB cluster are not deleted.<br>If you're deleting a Multi-AZ DB cluster with read replicas, all cluster members are terminated and read replicas are promoted to standalone instances.<br>To delete an Amazon Aurora DB cluster and all of its DB instances in a single call, set `DeleteDBInstances` to `true`. Otherwise, delete each DB instance in the DB cluster before you delete the DB cluster.<br>For more information on Amazon Aurora, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=DeleteDBCluster`
- CLI: `aws rds delete-db-cluster`
- boto3: `delete_db_cluster` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBClusterSnapshot`, `rds:DeleteDBCluster`, `rds:DeleteDBInstance`

Request (`DeleteDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier for the DB cluster to be deleted. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match an existing DBClusterIdentifier. |
| `SkipFinalSnapshot` | boolean | no |  | Specifies whether to skip the creation of a final DB cluster snapshot before RDS deletes the DB cluster. If you set this value to `true`, RDS doesn't create a final DB cluster snapshot. If you set this value to `false` or don't specify it, RDS creates a DB cluster snapshot before it deletes the DB cluster. By default, this parameter is disabled, so RDS creates a final DB cluster snapshot.<br>Note:<br>If `SkipFinalSnapshot` is disabled, you must specify a value for the `FinalDBSnapshotIdentifier` parameter. |
| `FinalDBSnapshotIdentifier` | string | no |  | The DB cluster snapshot identifier of the new DB cluster snapshot created when `SkipFinalSnapshot` is disabled.<br>Note:<br>If you specify this parameter and also skip the creation of a final DB cluster snapshot with the `SkipFinalShapshot` parameter, the request results in an error.<br>Constraints:<br>- Must be 1 to 255 letters, numbers, or hyphens.<br>- First character must be a letter<br>- Can't end with a hyphen or contain two consecutive hyphens |
| `DeleteAutomatedBackups` | boolean | no |  | Specifies whether to remove automated backups immediately after the DB cluster is deleted. This parameter isn't case-sensitive. The default is to remove automated backups immediately after the DB cluster is deleted, unless the Amazon Web Services Backup policy specifies a point-in-time restore rule. |
| `DeleteDBInstances` | boolean | no |  | Specifies whether to delete all DB instances in the DB cluster together with the DB cluster. If you set this value to `true`, RDS deletes every DB instance in the DB cluster and then deletes the DB cluster. You don't need to call `DeleteDBInstance` for each DB instance first. If you set this value to `false` or don't specify it, RDS deletes the DB cluster only after you delete each of its DB instances.<br>You must have permission to call `DeleteDBInstance` on every DB instance in the DB cluster. If RDS can't delete a DB instance in the DB cluster, the request fails and RDS doesn't delete the DB cluster or any of its DB instances.<br>Constraints:<br>- You can't specify this parameter for a DB cluster that is a member of an Aurora global database. Remove the DB cluster from the global database first.<br>- You can't specify this parameter for an Aurora Limitless Database DB cluster.<br>- Deletion protection must be turned off for the DB cluster.<br>- No DB instance in the DB cluster can be in the `deleting` state or be switching over, be the blue DB instance of an active blue/green deployment, or have an active zero-ETL integration.<br>- No DB instance in the DB cluster can be the source of an Aurora read replica DB cluster, or have a read replica that is being created or a cross-Region read replica that is being restored.<br>- The DB cluster can't be in the `stopping` state.<br>If the DB cluster doesn't contain any DB instances, RDS deletes the DB cluster the same way as when you don't specify this parameter.<br>Default: `false`<br>Valid for Cluster Type: Aurora MySQL and Aurora PostgreSQL DB clusters only |

Response (`DeleteDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-3.md#dbcluster) |  |  |

Errors: [`DBClusterAutomatedBackupQuotaExceededFault`](shapes-1.md#dbclusterautomatedbackupquotaexceededfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterSnapshotAlreadyExistsFault`](shapes-1.md#dbclustersnapshotalreadyexistsfault), [`InvalidDBClusterSnapshotStateFault`](shapes-2.md#invaliddbclustersnapshotstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidGlobalClusterStateFault`](shapes-2.md#invalidglobalclusterstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`SnapshotQuotaExceededFault`](shapes-2.md#snapshotquotaexceededfault)

Example from the model (`smithy.api#examples` of `DeleteDBCluster`, lines 14181-14204 of the model file, verbatim): To delete a DB cluster

```json
          {
            "title": "To delete a DB cluster",
            "documentation": "The following example deletes the DB cluster named mycluster and takes a final snapshot named mycluster-final-snapshot. The status of the DB cluster is available while the snapshot is being taken. ",
            "input": {
              "DBClusterIdentifier": "mycluster",
              "SkipFinalSnapshot": false,
              "FinalDBSnapshotIdentifier": "mycluster-final-snapshot"
            },
            "output": {
              "DBCluster": {
                "AllocatedStorage": 20,
                "AvailabilityZones": [
                  "eu-central-1b",
                  "eu-central-1c",
                  "eu-central-1a"
                ],
                "BackupRetentionPeriod": 7,
                "DBClusterIdentifier": "mycluster",
                "DBClusterParameterGroup": "default.aurora-postgresql10",
                "DBSubnetGroup": "default-vpc-aa11bb22",
                "Status": "available"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `DeleteDBCluster`, lines 14205-14277 of the model file, verbatim): To delete a DB cluster and all of its DB instances

```json
          {
            "title": "To delete a DB cluster and all of its DB instances",
            "documentation": "The following example deletes the Aurora DB cluster named sample-cluster and all of the DB instances in it in a single call.",
            "input": {
              "DBClusterIdentifier": "sample-cluster",
              "DeleteDBInstances": true,
              "SkipFinalSnapshot": true
            },
            "output": {
              "DBCluster": {
                "AllocatedStorage": 1,
                "AvailabilityZones": [
                  "us-east-1a",
                  "us-east-1d",
                  "us-east-1c"
                ],
                "BackupRetentionPeriod": 7,
                "DBClusterIdentifier": "sample-cluster",
                "DBClusterParameterGroup": "default.aurora-postgresql17",
                "Status": "deleting",
                "EarliestRestorableTime": "2026-10-24T05:19:19.661Z",
                "Endpoint": "sample-cluster.cluster-############.us-east-1.rds.amazonaws.com",
                "ReaderEndpoint": "sample-cluster.cluster-ro-############.us-east-1.rds.amazonaws.com",
                "MultiAZ": false,
                "Engine": "aurora-postgresql",
                "EngineVersion": "17.9",
                "LatestRestorableTime": "2026-10-24T05:19:19.661Z",
                "Port": 5432,
                "MasterUsername": "postgres",
                "PreferredBackupWindow": "05:05-05:35",
                "PreferredMaintenanceWindow": "wed:09:32-wed:10:02",
                "UpgradeRolloutOrder": "second",
                "ReadReplicaIdentifiers": [],
                "DBClusterMembers": [
                  {
                    "DBInstanceIdentifier": "sample-cluster-instance-1",
                    "IsClusterWriter": true,
                    "DBClusterParameterGroupStatus": "in-sync",
                    "PromotionTier": 1
                  }
                ],
                "VpcSecurityGroups": [],
                "HostedZoneId": "Z1RLNU0EXAMPLE",
                "StorageEncrypted": false,
                "StorageEncryptionType": "sse-rds",
                "DbClusterResourceId": "cluster-EXAMPLE123456789",
                "DBClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:sample-cluster",
                "AssociatedRoles": [],
                "IAMDatabaseAuthenticationEnabled": true,
                "ClusterCreateTime": "2026-10-24T05:19:14.105Z",
                "EngineMode": "provisioned",
                "AutoMinorVersionUpgrade": true,
                "DeletionProtection": false,
                "HttpEndpointEnabled": false,
                "CopyTagsToSnapshot": false,
                "CrossAccountClone": false,
                "DomainMemberships": [],
                "TagList": [],
                "ServerlessV2ScalingConfiguration": {
                  "MinCapacity": 0.0,
                  "MaxCapacity": 16.0,
                  "SecondsUntilAutoPause": 300
                },
                "ServerlessV2PlatformVersion": "4",
                "DatabaseInsightsMode": "standard",
                "PerformanceInsightsEnabled": false,
                "LocalWriteForwardingStatus": "disabled",
                "EngineLifecycleSupport": "open-source-rds-extended-support",
                "VPCNetworkingEnabled": false,
                "InternetAccessGatewayEnabled": true
              }
            }
          }
```

### `DeleteDBClusterAutomatedBackup`

- Deletes automated backups using the `DbClusterResourceId` value of the source DB cluster or the Amazon Resource Name (ARN) of the automated backups.
- HTTP: `POST /` with `Action=DeleteDBClusterAutomatedBackup`
- CLI: `aws rds delete-db-cluster-automated-backup`
- boto3: `delete_db_cluster_automated_backup` (client `rds`)
- IAM actions: `rds:DeleteDBClusterAutomatedBackup`

Request (`DeleteDBClusterAutomatedBackupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbClusterResourceId` | string | yes |  | The identifier for the source DB cluster, which can't be changed and which is unique to an Amazon Web Services Region. |

Response (`DeleteDBClusterAutomatedBackupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterAutomatedBackup` | [DBClusterAutomatedBackup](shapes-3.md#dbclusterautomatedbackup) |  |  |

Errors: [`DBClusterAutomatedBackupNotFoundFault`](shapes-1.md#dbclusterautomatedbackupnotfoundfault), [`InvalidDBClusterAutomatedBackupStateFault`](shapes-2.md#invaliddbclusterautomatedbackupstatefault)

### `DeleteDBClusterEndpoint`

- Deletes a custom endpoint and removes it from an Amazon Aurora DB cluster.<br>Note:<br>This action only applies to Aurora DB clusters.
- HTTP: `POST /` with `Action=DeleteDBClusterEndpoint`
- CLI: `aws rds delete-db-cluster-endpoint`
- boto3: `delete_db_cluster_endpoint` (client `rds`)
- IAM actions: `rds:DeleteDBClusterEndpoint`

Request (`DeleteDBClusterEndpointMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterEndpointIdentifier` | string | yes |  | The identifier associated with the custom endpoint. This parameter is stored as a lowercase string. |

Response (`DBClusterEndpoint`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterEndpointIdentifier` | string |  | The identifier associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterIdentifier` | string |  | The DB cluster identifier of the DB cluster associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterEndpointResourceIdentifier` | string |  | A unique system-generated identifier for an endpoint. It remains the same for the whole life of the endpoint. |
| `Endpoint` | string |  | The DNS address of the endpoint. |
| `Status` | string |  | The current status of the endpoint. One of: `creating`, `available`, `deleting`, `inactive`, `modifying`. The `inactive` state applies to an endpoint that can't be used for a certain kind of cluster, such as a `writer` endpoint for a read-only secondary cluster in a global database. |
| `EndpointType` | string |  | The type of the endpoint. One of: `READER`, `WRITER`, `CUSTOM`. |
| `CustomEndpointType` | string |  | The type associated with a custom endpoint. One of: `READER`, `WRITER`, `ANY`. |
| `StaticMembers` | list<string> |  | List of DB instance identifiers that are part of the custom endpoint group. |
| `ExcludedMembers` | list<string> |  | List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are reachable through the custom endpoint. Only relevant if the list of static members is empty. |
| `DBClusterEndpointArn` | string |  | The Amazon Resource Name (ARN) for the endpoint. |

Errors: [`DBClusterEndpointNotFoundFault`](shapes-1.md#dbclusterendpointnotfoundfault), [`InvalidDBClusterEndpointStateFault`](shapes-2.md#invaliddbclusterendpointstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault)

Example from the model (`smithy.api#examples` of `DeleteDBClusterEndpoint`, lines 14350-14372 of the model file, verbatim): To delete a custom DB cluster endpoint

```json
          {
            "title": "To delete a custom DB cluster endpoint",
            "documentation": "The following example deletes the specified custom DB cluster endpoint.",
            "input": {
              "DBClusterEndpointIdentifier": "mycustomendpoint"
            },
            "output": {
              "DBClusterEndpointIdentifier": "mycustomendpoint",
              "DBClusterIdentifier": "mydbcluster",
              "DBClusterEndpointResourceIdentifier": "cluster-endpoint-ANPAJ4AE5446DAEXAMPLE",
              "Endpoint": "mycustomendpoint.cluster-custom-cnpexample.us-east-1.rds.amazonaws.com",
              "Status": "deleting",
              "EndpointType": "CUSTOM",
              "CustomEndpointType": "READER",
              "StaticMembers": [
                "dbinstance1",
                "dbinstance2",
                "dbinstance3"
              ],
              "ExcludedMembers": [],
              "DBClusterEndpointArn": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:mycustomendpoint"
            }
          }
```

### `DeleteDBClusterParameterGroup`

- Deletes a specified DB cluster parameter group. The DB cluster parameter group to be deleted can't be associated with any DB clusters.<br>For more information on Amazon Aurora, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=DeleteDBClusterParameterGroup`
- CLI: `aws rds delete-db-cluster-parameter-group`
- boto3: `delete_db_cluster_parameter_group` (client `rds`)
- IAM actions: `rds:DeleteDBClusterParameterGroup`

Request (`DeleteDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of the DB cluster parameter group.<br>Constraints:<br>- Must be the name of an existing DB cluster parameter group.<br>- You can't delete a default DB cluster parameter group.<br>- Can't be associated with any DB clusters. |

Response: none

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-2.md#invaliddbparametergroupstatefault)

Example from the model (`smithy.api#examples` of `DeleteDBClusterParameterGroup`, lines 14452-14458 of the model file, verbatim): To delete a DB cluster parameter group

```json
          {
            "title": "To delete a DB cluster parameter group",
            "documentation": "The following example deletes the specified DB cluster parameter group.",
            "input": {
              "DBClusterParameterGroupName": "mydbclusterparametergroup"
            }
          }
```

### `DeleteDBClusterSnapshot`

- Deletes a DB cluster snapshot. If the snapshot is being copied, the copy operation is terminated.<br>Note:<br>The DB cluster snapshot must be in the `available` state to be deleted.<br>For more information on Amazon Aurora, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=DeleteDBClusterSnapshot`
- CLI: `aws rds delete-db-cluster-snapshot`
- boto3: `delete_db_cluster_snapshot` (client `rds`)
- IAM actions: `rds:DeleteDBClusterSnapshot`

Request (`DeleteDBClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | yes |  | The identifier of the DB cluster snapshot to delete.<br>Constraints: Must be the name of an existing DB cluster snapshot in the `available` state. |

Response (`DeleteDBClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshot` | [DBClusterSnapshot](shapes-3.md#dbclustersnapshot) |  |  |

Errors: [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`InvalidDBClusterSnapshotStateFault`](shapes-2.md#invaliddbclustersnapshotstatefault)

Example from the model (`smithy.api#examples` of `DeleteDBClusterSnapshot`, lines 14509-14542 of the model file, verbatim): To delete a DB cluster snapshot

```json
          {
            "title": "To delete a DB cluster snapshot",
            "documentation": "",
            "input": {
              "DBClusterSnapshotIdentifier": "mydbclustersnapshot"
            },
            "output": {
              "DBClusterSnapshot": {
                "AvailabilityZones": [
                  "us-east-1a",
                  "us-east-1b",
                  "us-east-1e"
                ],
                "DBClusterSnapshotIdentifier": "mydbclustersnapshot",
                "DBClusterIdentifier": "mydbcluster",
                "SnapshotCreateTime": "2019-06-18T21:21:00.469Z",
                "Engine": "aurora-mysql",
                "AllocatedStorage": 0,
                "Status": "available",
                "Port": 0,
                "VpcId": "vpc-6594f31c",
                "ClusterCreateTime": "2019-04-15T14:18:42.785Z",
                "MasterUsername": "myadmin",
                "EngineVersion": "5.7.mysql_aurora.2.04.2",
                "LicenseModel": "aurora-mysql",
                "SnapshotType": "manual",
                "PercentProgress": 100,
                "StorageEncrypted": true,
                "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/AKIAIOSFODNN7EXAMPLE",
                "DBClusterSnapshotArn": "arn:aws:rds:us-east-1:123456789012:cluster-snapshot:mydbclustersnapshot",
                "IAMDatabaseAuthenticationEnabled": false
              }
            }
          }
```

### `DeleteDBInstance`

- Deletes a previously provisioned DB instance. When you delete a DB instance, all automated backups for that instance are deleted and can't be recovered. However, manual DB snapshots of the DB instance aren't deleted.<br>If you request a final DB snapshot, the status of the Amazon RDS DB instance is `deleting` until the DB snapshot is created. This operation can't be canceled or reverted after it begins. To monitor the status of this operation, use `DescribeDBInstance`.<br>When a DB instance is in a failure state and has a status of `failed`, `incompatible-restore`, or `incompatible-network`, you can only delete it when you skip creation of the final snapshot with the `SkipFinalSnapshot` parameter.<br>If the specified DB instance is part of an Amazon Aurora DB cluster, you can't delete the DB instance if both of the following conditions are true:<br>- The DB cluster is a read replica of another Amazon Aurora DB cluster.<br>- The DB instance is the only instance in the DB cluster.<br>To delete a DB instance in this case, first use the `PromoteReadReplicaDBCluster` operation to promote the DB cluster so that it's no longer a read replica. After the promotion completes, use the `DeleteDBInstance` operation to delete the final instance in the DB cluster.<br>Important:<br>For RDS Custom DB instances, deleting the DB instance permanently deletes the EC2 instance and the associated EBS volumes. Make sure that you don't terminate or delete these resources before you delete the DB instance. Otherwise, deleting the DB instance and creation of the final snapshot might fail.
- HTTP: `POST /` with `Action=DeleteDBInstance`
- CLI: `aws rds delete-db-instance`
- boto3: `delete_db_instance` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBSnapshot`, `rds:DeleteDBInstance`, `rds:DeleteTenantDatabase`

Request (`DeleteDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The DB instance identifier for the DB instance to be deleted. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match the name of an existing DB instance. |
| `SkipFinalSnapshot` | boolean | no |  | Specifies whether to skip the creation of a final DB snapshot before deleting the instance. If you enable this parameter, RDS doesn't create a DB snapshot. If you don't enable this parameter, RDS creates a DB snapshot before the DB instance is deleted. By default, skip isn't enabled, and the DB snapshot is created.<br>Note:<br>If you don't enable this parameter, you must specify the `FinalDBSnapshotIdentifier` parameter.<br>When a DB instance is in a failure state and has a status of `failed`, `incompatible-restore`, or `incompatible-network`, RDS can delete the instance only if you enable this parameter.<br>If you delete a read replica or an RDS Custom instance, you must enable this setting.<br>This setting is required for RDS Custom. |
| `FinalDBSnapshotIdentifier` | string | no |  | The `DBSnapshotIdentifier` of the new `DBSnapshot` created when the `SkipFinalSnapshot` parameter is disabled.<br>Note:<br>If you enable this parameter and also enable SkipFinalShapshot, the command results in an error.<br>This setting doesn't apply to RDS Custom.<br>Constraints:<br>- Must be 1 to 255 letters or numbers.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>- Can't be specified when deleting a read replica. |
| `DeleteAutomatedBackups` | boolean | no |  | Specifies whether to remove automated backups immediately after the DB instance is deleted. This parameter isn't case-sensitive. The default is to remove automated backups immediately after the DB instance is deleted. |

Response (`DeleteDBInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-3.md#dbinstance) |  |  |

Errors: [`DBInstanceAutomatedBackupQuotaExceededFault`](shapes-1.md#dbinstanceautomatedbackupquotaexceededfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSnapshotAlreadyExistsFault`](shapes-1.md#dbsnapshotalreadyexistsfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`SnapshotQuotaExceededFault`](shapes-2.md#snapshotquotaexceededfault)

Example from the model (`smithy.api#examples` of `DeleteDBInstance`, lines 14608-14622 of the model file, verbatim): To delete a DB instance

```json
          {
            "title": "To delete a DB instance",
            "documentation": "The following example deletes the specified DB instance after creating a final DB snapshot named test-instance-final-snap.",
            "input": {
              "DBInstanceIdentifier": "test-instance",
              "SkipFinalSnapshot": false,
              "FinalDBSnapshotIdentifier": "test-instance-final-snap"
            },
            "output": {
              "DBInstance": {
                "DBInstanceIdentifier": "test-instance",
                "DBInstanceStatus": "deleting"
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: output members of the operation `DeleteCustomDBEngineVersion`: the model description of `Status` says "The status of the DB engine version, either available or deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/rds/2014-10-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.
- Interim update: the sections `CreateIntegration` on this page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7; the rest of this page is as described by the Source lines above.

## Related

- [README](README.md)
