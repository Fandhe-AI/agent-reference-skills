# AWS DataSync API (datasync)

| Name | Description | Path |
|---|---|---|
| `CancelTaskExecution` | Stops an DataSync task execution that's in progress. | [operations-1.md](operations-1.md#canceltaskexecution) |
| `CreateAgent` | Activates an DataSync agent that you deploy in your storage environment. | [operations-1.md](operations-1.md#createagent) |
| `CreateLocationAzureBlob` | Creates a transfer location for a Microsoft Azure Blob Storage container. | [operations-1.md](operations-1.md#createlocationazureblob) |
| `CreateLocationEfs` | Creates a transfer location for an Amazon EFS file system. | [operations-1.md](operations-1.md#createlocationefs) |
| `CreateLocationFsxLustre` | Creates a transfer location for an Amazon FSx for Lustre file system. | [operations-1.md](operations-1.md#createlocationfsxlustre) |
| `CreateLocationFsxOntap` | Creates a transfer location for an Amazon FSx for NetApp ONTAP file system. | [operations-1.md](operations-1.md#createlocationfsxontap) |
| `CreateLocationFsxOpenZfs` | Creates a transfer location for an Amazon FSx for OpenZFS file system. | [operations-1.md](operations-1.md#createlocationfsxopenzfs) |
| `CreateLocationFsxWindows` | Creates a transfer location for an Amazon FSx for Windows File Server file system. | [operations-1.md](operations-1.md#createlocationfsxwindows) |
| `CreateLocationHdfs` | Creates a transfer location for a Hadoop Distributed File System (HDFS). | [operations-1.md](operations-1.md#createlocationhdfs) |
| `CreateLocationNfs` | Creates a transfer location for a Network File System (NFS) file server. | [operations-1.md](operations-1.md#createlocationnfs) |
| `CreateLocationObjectStorage` | Creates a transfer location for an object storage system. | [operations-1.md](operations-1.md#createlocationobjectstorage) |
| `CreateLocationS3` | Creates a transfer location for an Amazon S3 bucket. | [operations-1.md](operations-1.md#createlocations3) |
| `CreateLocationSmb` | Creates a transfer location for a Server Message Block (SMB) file server. | [operations-1.md](operations-1.md#createlocationsmb) |
| `CreateTask` | Configures a task, which defines where and how DataSync transfers your data. | [operations-1.md](operations-1.md#createtask) |
| `DeleteAgent` | Removes an DataSync agent resource from your Amazon Web Services account. | [operations-1.md](operations-1.md#deleteagent) |
| `DeleteLocation` | Deletes a transfer location resource from DataSync. | [operations-1.md](operations-1.md#deletelocation) |
| `DeleteTask` | Deletes a transfer task resource from DataSync. | [operations-1.md](operations-1.md#deletetask) |
| `DescribeAgent` | Returns information about an DataSync agent, such as its name, service endpoint type, and status. | [operations-1.md](operations-1.md#describeagent) |
| `DescribeLocationAzureBlob` | Provides details about how an DataSync transfer location for Microsoft Azure Blob Storage is configured. | [operations-1.md](operations-1.md#describelocationazureblob) |
| `DescribeLocationEfs` | Provides details about how an DataSync transfer location for an Amazon EFS file system is configured. | [operations-1.md](operations-1.md#describelocationefs) |
| `DescribeLocationFsxLustre` | Provides details about how an DataSync transfer location for an Amazon FSx for Lustre file system is configured. | [operations-1.md](operations-1.md#describelocationfsxlustre) |
| `DescribeLocationFsxOntap` | Provides details about how an DataSync transfer location for an Amazon FSx for NetApp ONTAP file system is configured. | [operations-1.md](operations-1.md#describelocationfsxontap) |
| `DescribeLocationFsxOpenZfs` | Provides details about how an DataSync transfer location for an Amazon FSx for OpenZFS file system is configured. | [operations-1.md](operations-1.md#describelocationfsxopenzfs) |
| `DescribeLocationFsxWindows` | Provides details about how an DataSync transfer location for an Amazon FSx for Windows File Server file system is ... | [operations-1.md](operations-1.md#describelocationfsxwindows) |
| `DescribeLocationHdfs` | Provides details about how an DataSync transfer location for a Hadoop Distributed File System (HDFS) is configured. | [operations-1.md](operations-1.md#describelocationhdfs) |
| `DescribeLocationNfs` | Provides details about how an DataSync transfer location for a Network File System (NFS) file server is configured. | [operations-1.md](operations-1.md#describelocationnfs) |
| `DescribeLocationObjectStorage` | Provides details about how an DataSync transfer location for an object storage system is configured. | [operations-1.md](operations-1.md#describelocationobjectstorage) |
| `DescribeLocationS3` | Provides details about how an DataSync transfer location for an S3 bucket is configured. | [operations-1.md](operations-1.md#describelocations3) |
| `DescribeLocationSmb` | Provides details about how an DataSync transfer location for a Server Message Block (SMB) file server is configured. | [operations-1.md](operations-1.md#describelocationsmb) |
| `DescribeTask` | Provides information about a task, which defines where and how DataSync transfers your data. | [operations-1.md](operations-1.md#describetask) |
| `DescribeTaskExecution` | Provides information about an execution of your DataSync task. | [operations-1.md](operations-1.md#describetaskexecution) |
| `ListAgents` | Returns a list of DataSync agents that belong to an Amazon Web Services account in the Amazon Web Services Region ... | [operations-1.md](operations-1.md#listagents) |
| `ListLocations` | Returns a list of source and destination locations. | [operations-1.md](operations-1.md#listlocations) |
| `ListTagsForResource` | Returns all the tags associated with an Amazon Web Services resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTaskExecutions` | Returns a list of executions for an DataSync transfer task. | [operations-1.md](operations-1.md#listtaskexecutions) |
| `ListTasks` | Returns a list of the DataSync tasks you created. | [operations-1.md](operations-1.md#listtasks) |
| `StartTaskExecution` | Starts an DataSync transfer task. | [operations-1.md](operations-1.md#starttaskexecution) |
| `TagResource` | Applies a tag to an Amazon Web Services resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes tags from an Amazon Web Services resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateAgent` | Updates the name of an DataSync agent. | [operations-1.md](operations-1.md#updateagent) |
| `UpdateLocationAzureBlob` | Modifies the following configurations of the Microsoft Azure Blob Storage transfer location that you're using with ... | [operations-1.md](operations-1.md#updatelocationazureblob) |
| `UpdateLocationEfs` | Modifies the following configuration parameters of the Amazon EFS transfer location that you're using with DataSync. | [operations-1.md](operations-1.md#updatelocationefs) |
| `UpdateLocationFsxLustre` | Modifies the following configuration parameters of the Amazon FSx for Lustre transfer location that you're using with ... | [operations-1.md](operations-1.md#updatelocationfsxlustre) |
| `UpdateLocationFsxOntap` | Modifies the following configuration parameters of the Amazon FSx for NetApp ONTAP transfer location that you're using ... | [operations-1.md](operations-1.md#updatelocationfsxontap) |
| `UpdateLocationFsxOpenZfs` | Modifies the following configuration parameters of the Amazon FSx for OpenZFS transfer location that you're using with ... | [operations-1.md](operations-1.md#updatelocationfsxopenzfs) |
| `UpdateLocationFsxWindows` | Modifies the following configuration parameters of the Amazon FSx for Windows File Server transfer location that you're ... | [operations-1.md](operations-1.md#updatelocationfsxwindows) |
| `UpdateLocationHdfs` | Modifies the following configuration parameters of the Hadoop Distributed File System (HDFS) transfer location that ... | [operations-1.md](operations-1.md#updatelocationhdfs) |
| `UpdateLocationNfs` | Modifies the following configuration parameters of the Network File System (NFS) transfer location that you're using ... | [operations-1.md](operations-1.md#updatelocationnfs) |
| `UpdateLocationObjectStorage` | Modifies the following configuration parameters of the object storage transfer location that you're using with DataSync. | [operations-1.md](operations-1.md#updatelocationobjectstorage) |
| `UpdateLocationS3` | Modifies the following configuration parameters of the Amazon S3 transfer location that you're using with DataSync. | [operations-1.md](operations-1.md#updatelocations3) |
| `UpdateLocationSmb` | Modifies the following configuration parameters of the Server Message Block (SMB) transfer location that you're using ... | [operations-1.md](operations-1.md#updatelocationsmb) |
| `UpdateTask` | Updates the configuration of a task, which defines where and how DataSync transfers your data. | [operations-1.md](operations-1.md#updatetask) |
| `UpdateTaskExecution` | Updates the configuration of a running DataSync task execution. | [operations-2.md](operations-2.md#updatetaskexecution) |
| Data types | Structures, unions, enums and errors referenced by the operations of `datasync`. | [shapes-1.md](shapes-1.md) |
